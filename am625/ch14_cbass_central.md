## 14.1.4 cbass\_central

## cbass\_central 14.1.4.1 cbass\_central Summaries

## cbass\_central Summaries

Table 14-2646. CBASS\_CENTRAL\_ERR Registers, Base Address=3F01 2000h, Length=1024

| Offset   |   Length | Register Name                                | CBASS_CENTRAL2 Physical Address   |
|----------|----------|----------------------------------------------|-----------------------------------|
| 0h       |       32 | CBASS_CENTRAL_ERR_PID                        | 3F01 2000h                        |
| 4h       |       32 | CBASS_CENTRAL_ERR_DESTINATION_ID             | 3F01 2004h                        |
| 24h      |       32 | CBASS_CENTRAL_ERR_EXCEPTION_LOGGING_HEAD ER0 | 3F01 2024h                        |
| 28h      |       32 | CBASS_CENTRAL_ERR_EXCEPTION_LOGGING_HEAD ER1 | 3F01 2028h                        |
| 2Ch      |       32 | CBASS_CENTRAL_ERR_EXCEPTION_LOGGING_DATA0    | 3F01 202Ch                        |
| 30h      |       32 | CBASS_CENTRAL_ERR_EXCEPTION_LOGGING_DATA1    | 3F01 2030h                        |
| 34h      |       32 | CBASS_CENTRAL_ERR_EXCEPTION_LOGGING_DATA2    | 3F01 2034h                        |
| 38h      |       32 | CBASS_CENTRAL_ERR_EXCEPTION_LOGGING_DATA3    | 3F01 2038h                        |
| 50h      |       32 | CBASS_CENTRAL_ERR_ERR_INTR_RAW_STAT          | 3F01 2050h                        |
| 54h      |       32 | CBASS_CENTRAL_ERR_ERR_INTR_ENABLED_STAT      | 3F01 2054h                        |
| 58h      |       32 | CBASS_CENTRAL_ERR_ERR_INTR_ENABLE_SET        | 3F01 2058h                        |
| 5Ch      |       32 | CBASS_CENTRAL_ERR_ERR_INTR_ENABLE_CLR        | 3F01 205Ch                        |
| 60h      |       32 | CBASS_CENTRAL_ERR_EOI                        | 3F01 2060h                        |

Table 14-2647. CBASS\_CENTRAL\_FW Registers, Base Address=4501 0000h, Length=4096

| Offset   |   Length | Register Name                                                             | CBASS_CENTRAL2 Physical Address   |
|----------|----------|---------------------------------------------------------------------------|-----------------------------------|
| 0h       |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_0_CONTROL         | 4501 0000h                        |
| 4h       |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_0_PERMISSION_0    | 4501 0004h                        |
| 8h       |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_0_PERMISSION_1    | 4501 0008h                        |
| Ch       |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_0_PERMISSION_2    | 4501 000Ch                        |
| 10h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_0_START_ADDRESS_L | 4501 0010h                        |
| 14h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_0_START_ADDRESS_H | 4501 0014h                        |
| 18h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_0_END_ADDRESS_L   | 4501 0018h                        |
| 1Ch      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_0_END_ADDRESS_H   | 4501 001Ch                        |
| 20h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_1_CONTROL         | 4501 0020h                        |
| 24h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_1_PERMISSION_0    | 4501 0024h                        |
| 28h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_1_PERMISSION_1    | 4501 0028h                        |
| 2Ch      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_1_PERMISSION_2    | 4501 002Ch                        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2647. CBASS\_CENTRAL\_FW Registers, Base Address=4501 0000h, Length=4096 (continued)

| Offset   |   Length | Register Name                                                                                        | CBASS_CENTRAL2 Physical Address   |
|----------|----------|------------------------------------------------------------------------------------------------------|-----------------------------------|
| 30h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_1_START_ADDRESS_L                            | 4501 0030h                        |
| 34h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_1_START_ADDRESS_H                            | 4501 0034h                        |
| 38h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_1_END_ADDRESS_L                              | 4501 0038h                        |
| 3Ch      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_1_END_ADDRESS_H                              | 4501 003Ch                        |
| 40h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_2_CONTROL                                    | 4501 0040h                        |
| 44h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_2_PERMISSION_0                               | 4501 0044h                        |
| 48h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_2_PERMISSION_1                               | 4501 0048h                        |
| 4Ch      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_2_PERMISSION_2                               | 4501 004Ch                        |
| 50h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_2_START_ADDRESS_L                            | 4501 0050h                        |
| 54h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_2_START_ADDRESS_H                            | 4501 0054h                        |
| 58h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_2_END_ADDRESS_L                              | 4501 0058h                        |
| 5Ch      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_2_END_ADDRESS_H                              | 4501 005Ch                        |
| 60h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_3_CONTROL                                    | 4501 0060h                        |
| 64h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_3_PERMISSION_0                               | 4501 0064h                        |
| 68h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_3_PERMISSION_1                               | 4501 0068h                        |
| 6Ch      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_3_PERMISSION_2                               | 4501 006Ch                        |
| 70h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_3_START_ADDRESS_L                            | 4501 0070h                        |
| 74h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_3_START_ADDRESS_H                            | 4501 0074h                        |
| 78h      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_3_END_ADDRESS_L                              | 4501 0078h                        |
| 7Ch      |       32 | CBASS_CENTRAL_FW_IPSRAM16KX32E_MAIN_0_RAM _VB_FW_REGION_3_END_ADDRESS_H                              | 4501 007Ch                        |
| 400h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_0_CONTROL      | 4501 0400h                        |
| 404h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_0_PERMISSION_0 | 4501 0404h                        |
| 408h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_0_PERMISSION_1 | 4501 0408h                        |
| 40Ch     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_0_PERMISSION_2 | 4501 040Ch                        |

<!-- image -->

## Table 14-2647. CBASS\_CENTRAL\_FW Registers, Base Address=4501 0000h, Length=4096 (continued)

| Offset   |   Length | Register Name                                                                                           | CBASS_CENTRAL2 Physical Address   |
|----------|----------|---------------------------------------------------------------------------------------------------------|-----------------------------------|
| 410h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_0_START_ADDRESS_L | 4501 0410h                        |
| 414h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_0_START_ADDRESS_H | 4501 0414h                        |
| 418h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_0_END_ADDRESS_L   | 4501 0418h                        |
| 41Ch     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_0_END_ADDRESS_H   | 4501 041Ch                        |
| 420h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_1_CONTROL         | 4501 0420h                        |
| 424h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_1_PERMISSION_0    | 4501 0424h                        |
| 428h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_1_PERMISSION_1    | 4501 0428h                        |
| 42Ch     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_1_PERMISSION_2    | 4501 042Ch                        |
| 430h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_1_START_ADDRESS_L | 4501 0430h                        |
| 434h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_1_START_ADDRESS_H | 4501 0434h                        |
| 438h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_1_END_ADDRESS_L   | 4501 0438h                        |
| 43Ch     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_1_END_ADDRESS_H   | 4501 043Ch                        |
| 440h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_2_CONTROL         | 4501 0440h                        |
| 444h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_2_PERMISSION_0    | 4501 0444h                        |
| 448h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_2_PERMISSION_1    | 4501 0448h                        |
| 44Ch     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_2_PERMISSION_2    | 4501 044Ch                        |
| 450h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_2_START_ADDRESS_L | 4501 0450h                        |
| 454h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_2_START_ADDRESS_H | 4501 0454h                        |
| 458h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_2_END_ADDRESS_L   | 4501 0458h                        |

<!-- image -->

## Table 14-2647. CBASS\_CENTRAL\_FW Registers, Base Address=4501 0000h, Length=4096 (continued)

| Offset   |   Length | Register Name                                                                                           | CBASS_CENTRAL2 Physical Address   |
|----------|----------|---------------------------------------------------------------------------------------------------------|-----------------------------------|
| 45Ch     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_2_END_ADDRESS_H   | 4501 045Ch                        |
| 460h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_3_CONTROL         | 4501 0460h                        |
| 464h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_3_PERMISSION_0    | 4501 0464h                        |
| 468h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_3_PERMISSION_1    | 4501 0468h                        |
| 46Ch     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_3_PERMISSION_2    | 4501 046Ch                        |
| 470h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_3_START_ADDRESS_L | 4501 0470h                        |
| 474h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_3_START_ADDRESS_H | 4501 0474h                        |
| 478h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_3_END_ADDRESS_L   | 4501 0478h                        |
| 47Ch     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_3_END_ADDRESS_H   | 4501 047Ch                        |
| 480h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_4_CONTROL         | 4501 0480h                        |
| 484h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_4_PERMISSION_0    | 4501 0484h                        |
| 488h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_4_PERMISSION_1    | 4501 0488h                        |
| 48Ch     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_4_PERMISSION_2    | 4501 048Ch                        |
| 490h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_4_START_ADDRESS_L | 4501 0490h                        |
| 494h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_4_START_ADDRESS_H | 4501 0494h                        |
| 498h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_4_END_ADDRESS_L   | 4501 0498h                        |
| 49Ch     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_4_END_ADDRESS_H   | 4501 049Ch                        |
| 4A0h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_5_CONTROL         | 4501 04A0h                        |
| 4A4h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_5_PERMISSION_0    | 4501 04A4h                        |

<!-- image -->

## Table 14-2647. CBASS\_CENTRAL\_FW Registers, Base Address=4501 0000h, Length=4096 (continued)

| Offset   |   Length | Register Name                                                                                           | CBASS_CENTRAL2 Physical Address   |
|----------|----------|---------------------------------------------------------------------------------------------------------|-----------------------------------|
| 4A8h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_5_PERMISSION_1    | 4501 04A8h                        |
| 4ACh     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_5_PERMISSION_2    | 4501 04ACh                        |
| 4B0h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_5_START_ADDRESS_L | 4501 04B0h                        |
| 4B4h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_5_START_ADDRESS_H | 4501 04B4h                        |
| 4B8h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_5_END_ADDRESS_L   | 4501 04B8h                        |
| 4BCh     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_5_END_ADDRESS_H   | 4501 04BCh                        |
| 4C0h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_6_CONTROL         | 4501 04C0h                        |
| 4C4h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_6_PERMISSION_0    | 4501 04C4h                        |
| 4C8h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_6_PERMISSION_1    | 4501 04C8h                        |
| 4CCh     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_6_PERMISSION_2    | 4501 04CCh                        |
| 4D0h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_6_START_ADDRESS_L | 4501 04D0h                        |
| 4D4h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_6_START_ADDRESS_H | 4501 04D4h                        |
| 4D8h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_6_END_ADDRESS_L   | 4501 04D8h                        |
| 4DCh     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_6_END_ADDRESS_H   | 4501 04DCh                        |
| 4E0h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_7_CONTROL         | 4501 04E0h                        |
| 4E4h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_7_PERMISSION_0    | 4501 04E4h                        |
| 4E8h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_7_PERMISSION_1    | 4501 04E8h                        |
| 4ECh     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_7_PERMISSION_2    | 4501 04ECh                        |
| 4F0h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_7_START_ADDRESS_L | 4501 04F0h                        |

<!-- image -->

## Table 14-2647. CBASS\_CENTRAL\_FW Registers, Base Address=4501 0000h, Length=4096 (continued)

| Offset   |   Length | Register Name                                                                                           | CBASS_CENTRAL2 Physical Address   |
|----------|----------|---------------------------------------------------------------------------------------------------------|-----------------------------------|
| 4F4h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_7_START_ADDRESS_H | 4501 04F4h                        |
| 4F8h     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_7_END_ADDRESS_L   | 4501 04F8h                        |
| 4FCh     |       32 | CBASS_CENTRAL_FW_EXPORT_AM62_MAIN_CENTRA L_CBASS_TO_AM62_MCU_CBASS_DATA_L0_FW_REGI ON_7_END_ADDRESS_H   | 4501 04FCh                        |
| 800h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_0_CONTROL                          | 4501 0800h                        |
| 804h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_0_PERMISSION_0                     | 4501 0804h                        |
| 808h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_0_PERMISSION_1                     | 4501 0808h                        |
| 80Ch     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_0_PERMISSION_2                     | 4501 080Ch                        |
| 810h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_0_START_ADDRE SS_L                 | 4501 0810h                        |
| 814h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_0_START_ADDRE SS_H                 | 4501 0814h                        |
| 818h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_0_END_ADDRES S_L                   | 4501 0818h                        |
| 81Ch     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_0_END_ADDRES S_H                   | 4501 081Ch                        |
| 820h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_1_CONTROL                          | 4501 0820h                        |
| 824h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_1_PERMISSION_0                     | 4501 0824h                        |
| 828h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_1_PERMISSION_1                     | 4501 0828h                        |
| 82Ch     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_1_PERMISSION_2                     | 4501 082Ch                        |
| 830h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_1_START_ADDRE SS_L                 | 4501 0830h                        |
| 834h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_1_START_ADDRE SS_H                 | 4501 0834h                        |
| 838h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_1_END_ADDRES S_L                   | 4501 0838h                        |
| 83Ch     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_1_END_ADDRES S_H                   | 4501 083Ch                        |
| 840h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_2_CONTROL                          | 4501 0840h                        |
| 844h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_2_PERMISSION_0                     | 4501 0844h                        |
| 848h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_2_PERMISSION_1                     | 4501 0848h                        |

<!-- image -->

## Table 14-2647. CBASS\_CENTRAL\_FW Registers, Base Address=4501 0000h, Length=4096 (continued)

| Offset   |   Length | Register Name                                                                           | CBASS_CENTRAL2 Physical Address   |
|----------|----------|-----------------------------------------------------------------------------------------|-----------------------------------|
| 84Ch     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_2_PERMISSION_2     | 4501 084Ch                        |
| 850h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_2_START_ADDRE SS_L | 4501 0850h                        |
| 854h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_2_START_ADDRE SS_H | 4501 0854h                        |
| 858h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_2_END_ADDRES S_L   | 4501 0858h                        |
| 85Ch     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_2_END_ADDRES S_H   | 4501 085Ch                        |
| 860h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_3_CONTROL          | 4501 0860h                        |
| 864h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_3_PERMISSION_0     | 4501 0864h                        |
| 868h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_3_PERMISSION_1     | 4501 0868h                        |
| 86Ch     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_3_PERMISSION_2     | 4501 086Ch                        |
| 870h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_3_START_ADDRE SS_L | 4501 0870h                        |
| 874h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_3_START_ADDRE SS_H | 4501 0874h                        |
| 878h     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_3_END_ADDRES S_L   | 4501 0878h                        |
| 87Ch     |       32 | CBASS_CENTRAL_FW_BR_SCRP_32B_DMSC_HSM_TO _SCRP_HSM_CLK2_L0_FW_REGION_3_END_ADDRES S_H   | 4501 087Ch                        |

Table 14-2648. CBASS\_CENTRAL\_ISC Registers, Base Address=4580 4000h, Length=2048

| Offset   |   Length | Register Name                                                                 | CBASS_CENTRAL2 Physical Address   |
|----------|----------|-------------------------------------------------------------------------------|-----------------------------------|
| 0h       |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP0_ISC_REGION_0_CONTROL         | 4580 4000h                        |
| 10h      |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP0_ISC_REGION_0_START_ADDRESS_L | 4580 4010h                        |
| 14h      |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP0_ISC_REGION_0_START_ADDRESS_H | 4580 4014h                        |
| 18h      |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP0_ISC_REGION_0_END_ADDRESS_L   | 4580 4018h                        |
| 1Ch      |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP0_ISC_REGION_0_END_ADDRESS_H   | 4580 401Ch                        |
| 20h      |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP0_ISC_REGION_DEF_CONTROL       | 4580 4020h                        |
| 400h     |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP1_ISC_REGION_0_CONTROL         | 4580 4400h                        |
| 410h     |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP1_ISC_REGION_0_START_ADDRESS_L | 4580 4410h                        |

<!-- image -->

## Table 14-2648. CBASS\_CENTRAL\_ISC Registers, Base Address=4580 4000h, Length=2048 (continued)

| Offset   |   Length | Register Name                                                                 | CBASS_CENTRAL2 Physical Address   |
|----------|----------|-------------------------------------------------------------------------------|-----------------------------------|
| 414h     |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP1_ISC_REGION_0_START_ADDRESS_H | 4580 4414h                        |
| 418h     |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP1_ISC_REGION_0_END_ADDRESS_L   | 4580 4418h                        |
| 41Ch     |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP1_ISC_REGION_0_END_ADDRESS_H   | 4580 441Ch                        |
| 420h     |       32 | CBASS_CENTRAL_ISC_IICSS_M_MAIN_0_PR1_MST_V BUSP1_ISC_REGION_DEF_CONTROL       | 4580 4420h                        |

## Table 14-2649. CBASS\_CENTRAL\_GLB Registers, Base Address=45B0 4000h, Length=1024

| Offset   |   Length | Register Name                                | CBASS_CENTRAL2 Physical Address   |
|----------|----------|----------------------------------------------|-----------------------------------|
| 0h       |       32 | CBASS_CENTRAL_GLB_PID                        | 45B0 4000h                        |
| 4h       |       32 | CBASS_CENTRAL_GLB_DESTINATION_ID             | 45B0 4004h                        |
| 20h      |       32 | CBASS_CENTRAL_GLB_EXCEPTION_LOGGING_CONT ROL | 45B0 4020h                        |
| 24h      |       32 | CBASS_CENTRAL_GLB_EXCEPTION_LOGGING_HEAD ER0 | 45B0 4024h                        |
| 28h      |       32 | CBASS_CENTRAL_GLB_EXCEPTION_LOGGING_HEAD ER1 | 45B0 4028h                        |
| 2Ch      |       32 | CBASS_CENTRAL_GLB_EXCEPTION_LOGGING_DATA0    | 45B0 402Ch                        |
| 30h      |       32 | CBASS_CENTRAL_GLB_EXCEPTION_LOGGING_DATA1    | 45B0 4030h                        |
| 34h      |       32 | CBASS_CENTRAL_GLB_EXCEPTION_LOGGING_DATA2    | 45B0 4034h                        |
| 38h      |       32 | CBASS_CENTRAL_GLB_EXCEPTION_LOGGING_DATA3    | 45B0 4038h                        |
| 40h      |       32 | CBASS_CENTRAL_GLB_EXCEPTION_PEND_SET         | 45B0 4040h                        |
| 44h      |       32 | CBASS_CENTRAL_GLB_EXCEPTION_PEND_CLEAR       | 45B0 4044h                        |

## Table 14-2650. CBASS\_CENTRAL\_QOS Registers, Base Address=45D0 4000h, Length=2048

| Offset   |   Length | Register Name                                         | CBASS_CENTRAL2 Physical Address   |
|----------|----------|-------------------------------------------------------|-----------------------------------|
| 100h     |       32 | CBASS_CENTRAL_QOS_IICSS_M_MAIN_0_PR1_MST_V BUSP0_MAP0 | 45D0 4100h                        |
| 500h     |       32 | CBASS_CENTRAL_QOS_IICSS_M_MAIN_0_PR1_MST_V BUSP1_MAP0 | 45D0 4500h                        |

14.1.4.2 cbass\_central Registers

cbass\_central Registers

## 14.1.4.2.1 CBASS\_CENTRAL\_ERR\_PID Register

## 14.1.4.2.1.1 CBASS\_CENTRAL\_ERR\_PID Register (Offset = 0h) [reset = 66000102h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-2651. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2000h         |

## Figure 14-1317. CBASS\_CENTRAL\_ERR\_PID Name Register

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

## Table 14-2652. CBASS\_CENTRAL\_ERR\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n                |
| 27:16 | FUNC    | R      | 600h    | Module ID Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n                                     |
| 15:11 | RTL     | R      | 0h      | RTL revision. Will vary depending on release. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 2h      | Minor revision Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n                                |

<!-- image -->

<!-- image -->

## 14.1.4.2.2 CBASS\_CENTRAL\_ERR\_DESTINATION\_ID Register

## 14.1.4.2.2.1 CBASS\_CENTRAL\_ERR\_DESTINATION\_ID Register (Offset = 4h) [reset = 0h]

The Destination ID Register defines the destination ID value for error messages.

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2004h         |

## Table 14-2653. Instance Table

## Figure 14-1318. CBASS\_CENTRAL\_ERR\_DESTINATION\_ID Name Register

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

## Table 14-2654. CBASS\_CENTRAL\_ERR\_DESTINATION\_ID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                            |
| 7:0   | DEST_ID  | R/W    | 0h      | The destination ID. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |

## 14.1.4.2.3 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register

## 14.1.4.2.3.1 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register (Offset = 24h) [reset = 0h]

The Exception Logging Header 0 Register contains the first word of the header.

Return to Summary Table

Table 14-2655. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2024h         |

## Figure 14-1319. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Name Register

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

## Table 14-2656. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                          |
|-------|---------|--------|---------|----------------------------------------------------------------------|
| 31:24 | TYPE_F  | R      | 0h      | Type. 7 = CBASS. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n     |
| 23:8  | SRC_ID  | R      | 0h      | Source ID. Always 0. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |
| 7:0   | DEST_ID | R      | 0h      | Destination ID. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n      |

<!-- image -->

<!-- image -->

## 14.1.4.2.4 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register

## 14.1.4.2.4.1 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register (Offset = 28h) [reset = 0h]

The Exception Logging Header 1 Register contains the second word of the header.

Return to Summary Table

Table 14-2657. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2028h         |

## Figure 14-1320. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Name Register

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

## Table 14-2658. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                   |
|-------|----------|--------|---------|-------------------------------------------------------------------------------|
| 31:24 | GROUP    | R      | 0h      | Group. Always 0. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n              |
| 23:16 | CODE     | R      | 0h      | Code. 0 = CBASS decode error. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |
| 15:0  | RESERVED | NONE   | 0h      | Reserved                                                                      |

## 14.1.4.2.5 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register

## 14.1.4.2.5.1 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register (Offset = 2Ch) [reset = 0h]

The Exception Logging Data 0 Register contains the first word of the data.

Return to Summary Table

Table 14-2659. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 202Ch         |

Figure 14-1321. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA0 Name Register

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

## Table 14-2660. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                            |
|-------|---------|--------|---------|------------------------------------------------------------------------|
| 31:0  | ADDR_L  | R      | 0h      | Address lower 32 bits. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.4.2.6 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register

## 14.1.4.2.6.1 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register (Offset = 30h) [reset = 0h]

The Exception Logging Data 1 Register contains the second word of the data.

Return to Summary Table

Table 14-2661. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2030h         |

Figure 14-1322. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA1 Name Register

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

## Table 14-2662. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                            |
|-------|----------|--------|---------|------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                               |
| 15:0  | ADDR_H   | R      | 0h      | Address upper 16 bits. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |

## 14.1.4.2.7 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register

## 14.1.4.2.7.1 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register (Offset = 34h) [reset = 0h]

The Exception Logging Data 2 Register contains the third word of the data.

Return to Summary Table

Table 14-2663. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2034h         |

Figure 14-1323. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA2 Name Register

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

## Table 14-2664. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                |
|-------|-----------|--------|---------|------------------------------------------------------------|
| 31:28 | RESERVED  | NONE   | 0h      | Reserved                                                   |
| 27:16 | ROUTEID   | R      | 0h      | Route ID. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n  |
| 15:14 | RESERVED  | NONE   | 0h      | Reserved                                                   |
| 13    | WRITE     | R      | 0h      | Write. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n     |
| 12    | READ      | R      | 0h      | Read. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n      |
| 11    | DEBUG     | R      | 0h      | Debug. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n     |
| 10    | CACHEABLE | R      | 0h      | Cacheable. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |
| 9     | PRIV      | R      | 0h      | Priv. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n      |
| 8     | SECURE    | R      | 0h      | Secure. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n    |

<!-- image -->

<!-- image -->

## Table 14-2664. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                              |
|-------|---------|--------|---------|----------------------------------------------------------|
| 7:0   | PRIV_ID | R      | 0h      | Priv ID. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |

## 14.1.4.2.8 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register

## 14.1.4.2.8.1 CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register (Offset = 38h) [reset = 0h]

The Exception Logging Data 3 Register contains the fourth word of the data.

Return to Summary Table

Table 14-2665. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2038h         |

Figure 14-1324. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA3 Name Register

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

## Table 14-2666. CBASS\_CENTRAL\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------|
| 31:10 | RESERVED | NONE   | 0h      | Reserved                                                    |
| 9:0   | BYTECNT  | R      | 0h      | Byte count. Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.4.2.9 CBASS\_CENTRAL\_ERR\_ERR\_INTR\_RAW\_STAT Register

## 14.1.4.2.9.1 CBASS\_CENTRAL\_ERR\_ERR\_INTR\_RAW\_STAT Register (Offset = 50h) [reset = 0h]

Global Interrupt Raw Status Register

Return to Summary Table

Table 14-2667. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2050h         |

Figure 14-1325. CBASS\_CENTRAL\_ERR\_ERR\_INTR\_RAW\_STAT Name Register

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

## Table 14-2668. CBASS\_CENTRAL\_ERR\_ERR\_INTR\_RAW\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                            |
|-------|----------|--------|---------|------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                               |
| 0     | INTR     | R/W1TS | 0h      | Level Interrupt status Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |

## 14.1.4.2.10 CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLED\_STAT Register

## 14.1.4.2.10.1 CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLED\_STAT Register (Offset = 54h) [reset = 0h]

Global Interrupt Enabled Status Register

Return to Summary Table

## Table 14-2669. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2054h         |

Figure 14-1326. CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLED\_STAT Name Register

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

## Table 14-2670. CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLED\_STAT Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                    |
|-------|--------------|--------|---------|--------------------------------------------------------------------------------|
| 31:1  | RESERVED     | NONE   | 0h      | Reserved                                                                       |
| 0     | ENABLED_INTR | R/W1TC | 0h      | Level Enabled Interrupt status Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.1.4.2.11 CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLE\_SET Register

## 14.1.4.2.11.1 CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLE\_SET Register (Offset = 58h) [reset = 0h]

Interrupt Enable Set Register

Return to Summary Table

## Table 14-2671. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2058h         |

## Figure 14-1327. CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLE\_SET Name Register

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

## Table 14-2672. CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                   |
|-------|-----------------|--------|---------|-------------------------------------------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                                                      |
| 0     | INTR_ENABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |

## 14.1.4.2.12 CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLE\_CLR Register

## 14.1.4.2.12.1 CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLE\_CLR Register (Offset = 5Ch) [reset = 0h]

Interrupt Enable Clear Register

Return to Summary Table

## Table 14-2673. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 205Ch         |

Figure 14-1328. CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLE\_CLR Name Register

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

## Table 14-2674. CBASS\_CENTRAL\_ERR\_ERR\_INTR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                     |
|-------|-----------------|--------|---------|---------------------------------------------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                                                        |
| 0     | INTR_ENABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.13 CBASS\_CENTRAL\_ERR\_EOI Register

## 14.1.4.2.13.1 CBASS\_CENTRAL\_ERR\_EOI Register (Offset = 60h) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-2675. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 3F01 2060h         |

## Figure 14-1329. CBASS\_CENTRAL\_ERR\_EOI Name Register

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

## Table 14-2676. CBASS\_CENTRAL\_ERR\_EOI Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                  |
|-------|----------|--------|---------|--------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                     |
| 15:0  | EOI_WR   | R/W    | 0h      | EOI Register Reset Source: SCRP_32b_dmsc_hsm_rst_mod_g_rst_n |

Table 14-2677. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0000h         |

## Figure 14-1330. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_CONTROL Name Register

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

## Table 14-2678. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

<!-- image -->

14.1.4.2.14 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_CONTROL Register

## 14.1.4.2.14.1 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_CONTROL Register (Offset = 0h) [reset = 0h]

The FW Region 0 Control Register defines the control fields for the target Ipsram16kx32e\_main\_0.ram\_vb region 0 firewall.

Return to Summary Table

<!-- image -->

14.1.4.2.15 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_0 Register

## 14.1.4.2.15.1 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_0 Register

## (Offset = 4h) [reset = 0h]

The FW Region 0 Permission 0 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 0 firewall.

Return to Summary Table

Table 14-2679. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0004h         |

Figure 14-1331. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_0 Name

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

Table 14-2680. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-2680. Field Descriptions (continued)

<!-- image -->

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_0 Register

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

14.1.4.2.16 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_1 Register

## 14.1.4.2.16.1 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_1 Register

(Offset = 8h) [reset = 0h]

The FW Region 0 Permission 1 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 0 firewall.

Return to Summary Table

Table 14-2681. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0008h         |

Figure 14-1332. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_1 Name Register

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

Table 14-2682. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-2682. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_1 Register

## Field Descriptions (continued)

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

14.1.4.2.17 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_2 Register

## 14.1.4.2.17.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_2 Register (Offset = Ch) [reset = 0h]

The FW Region 0 Permission 2 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 0 firewall.

Return to Summary Table

Table 14-2683. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 000Ch         |

Figure 14-1333. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_2 Name Register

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

Table 14-2684. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-2684. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_PERMISSION\_2 Register

## Field Descriptions (continued)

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

14.1.4.2.18 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_START\_ADDRESS\_L Register

14.1.4.2.18.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_START\_ADDRESS\_L Register (Offset = 10h) [reset = 70000000h]

The FW Region 0 Start Address Low Register defines the start address bits 31 to 0 for the target Ipsram16kx32e\_main\_0.ram\_vb region 0 firewall.

Return to Summary Table

Table 14-2685. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0010h         |

Figure 14-1334. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_START\_ADDRESS\_L Name Register

Table 14-2686.

| 31              | 30              | 29                         | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|----------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L            | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                         | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                         | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                         | 17                     | 16              | START_ADDRESS_L | R/W 70000h 14   | 13              |
| 12              | 12              | 12                         | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                         | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                         | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 70000h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                            |                        | 2               | 2               | 2               | 2               |
|                 |                 |                            |                        | 1               | 1               | 1               | 1               |
|                 |                 |                            |                        | 0h              | 0h              | 0h              | 0h              |

CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 70000h  | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

Table 14-2687. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0014h         |

Figure 14-1335.

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_START\_ADDRESS\_H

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

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_START\_ADDRESS\_H

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-2688. Register Field Descriptions

<!-- image -->

14.1.4.2.19 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_START\_ADDRESS\_H Register

## 14.1.4.2.19.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_START\_ADDRESS\_H Register (Offset = 14h) [reset = 0h]

The FW Region 0 Start Address High Register defines the start address bits 47 to 32 for the target Ipsram16kx32e\_main\_0.ram\_vb region 0 firewall.

Return to Summary Table

<!-- image -->

14.1.4.2.20 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_END\_ADDRESS\_L Register

## 14.1.4.2.20.1

CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_END\_ADDRESS\_L Register (Offset = 18h) [reset = 7000FFFFh]

The FW Region 0 End Address Low Register defines the end address bits 31 to 0 to include for the target Ipsram16kx32e\_main\_0.ram\_vb region 0 firewall.

Return to Summary Table

Table 14-2689. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0018h         |

Figure 14-1336. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_END\_ADDRESS\_L Name Register

| 31            | 30            | 29            | 28                     | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|------------------------|---------------|---------------|---------------|---------------|
| END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L          | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L |
| 22            | 22            | 22            | 22                     | 22            | 22            | 22            | 22            |
| 21            | 21            | 21            | 21                     | 21            | 21            | 21            | 21            |
| 23 20 15      | 19            | 18            | 17                     | 16            | END_ADDRESS_L | R/W 7000Fh 14 | 13            |
| 12            | 12            | 12            | 12                     | 12            | 12            | 12            | 12            |
| 11            | 11            | 11            | 11                     | 11            | 11            | 11            | 11            |
| 10            | 10            | 10            | 10                     | 10            | 10            | 10            | 10            |
| 9 R/W 7000Fh  | 8 3           | END_ADDRESS_L | END_ADDRESS_LSB R FFFh | 7             | 6             | 5             | 4 0           |
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-2690. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 7000Fh  | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

Table 14-2691. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 001Ch         |

Figure 14-1337. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_END\_ADDRESS\_H Name

## Register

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

## Table 14-2692.

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

<!-- image -->

14.1.4.2.21 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_END\_ADDRESS\_H Register

## 14.1.4.2.21.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_0\_END\_ADDRESS\_H Register (Offset = 1Ch) [reset = 0h]

The FW Region 0 End Address High Register defines the end address bits 47 to 32 to include for the target Ipsram16kx32e\_main\_0.ram\_vb region 0 firewall.

Return to Summary Table

<!-- image -->

14.1.4.2.22 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_CONTROL Register

## 14.1.4.2.22.1 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_CONTROL Register (Offset = 20h) [reset = 0h]

The FW Region 1 Control Register defines the control fields for the target Ipsram16kx32e\_main\_0.ram\_vb region 1 firewall.

Return to Summary Table

Table 14-2693. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0020h         |

## Figure 14-1338. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_CONTROL Name Register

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

## Table 14-2694. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

Table 14-2695. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0024h         |

Figure 14-1339. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_0 Name Register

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

Table 14-2696. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.4.2.23 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_0 Register

## 14.1.4.2.23.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_0 Register (Offset = 24h) [reset = 0h]

The FW Region 1 Permission 0 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 1 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_0 Register

## Table 14-2696. Field Descriptions (continued)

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

Table 14-2697. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0028h         |

Figure 14-1340. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_1 Name Register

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

Table 14-2698. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.4.2.24 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_1 Register

## 14.1.4.2.24.1

CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_1 Register (Offset = 28h) [reset = 0h]

The FW Region 1 Permission 1 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 1 firewall.

Return to Summary Table

<!-- image -->

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_1 Register

## Table 14-2698. Field Descriptions (continued)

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

Table 14-2699. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 002Ch         |

Figure 14-1341. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_2 Name Register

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

Table 14-2700. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.4.2.25 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_2 Register

## 14.1.4.2.25.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_2 Register (Offset = 2Ch) [reset = 0h]

The FW Region 1 Permission 2 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 1 firewall.

Return to Summary Table

<!-- image -->

## Table 14-2700.

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_PERMISSION\_2 Register Field Descriptions (continued)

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

Table 14-2701. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0030h         |

Figure 14-1342. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_START\_ADDRESS\_L Name

## Register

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

Table 14-2702. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

14.1.4.2.26 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_START\_ADDRESS\_L Register

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_START\_ADDRESS\_L

## 14.1.4.2.26.1 Register (Offset = 30h) [reset = 0h]

The FW Region 1 Start Address Low Register defines the start address bits 31 to 0 for the target Ipsram16kx32e\_main\_0.ram\_vb region 1 firewall.

Return to Summary Table www.ti.com

<!-- image -->

14.1.4.2.27 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_START\_ADDRESS\_H Register

14.1.4.2.27.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_START\_ADDRESS\_H Register (Offset = 34h) [reset = 0h]

The FW Region 1 Start Address High Register defines the start address bits 47 to 32 for the target Ipsram16kx32e\_main\_0.ram\_vb region 1 firewall.

Return to Summary Table

Table 14-2703. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0034h         |

## Figure 14-1343.

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_START\_ADDRESS\_H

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

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_START\_ADDRESS\_H

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

## Table 14-2704. Register Field Descriptions

Table 14-2705. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0038h         |

Figure 14-1344.

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_END\_ADDRESS\_L Name Register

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

Table 14-2706. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

14.1.4.2.28 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_END\_ADDRESS\_L Register

## 14.1.4.2.28.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_END\_ADDRESS\_L Register (Offset = 38h) [reset = FFFh]

The FW Region 1 End Address Low Register defines the end address bits 31 to 0 to include for the target Ipsram16kx32e\_main\_0.ram\_vb region 1 firewall.

Return to Summary Table

<!-- image -->

14.1.4.2.29 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_END\_ADDRESS\_H Register

## 14.1.4.2.29.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_END\_ADDRESS\_H Register (Offset = 3Ch) [reset = 0h]

The FW Region 1 End Address High Register defines the end address bits 47 to 32 to include for the target Ipsram16kx32e\_main\_0.ram\_vb region 1 firewall.

Return to Summary Table

Table 14-2707. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 003Ch         |

Figure 14-1345. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_END\_ADDRESS\_H Name Register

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

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_1\_END\_ADDRESS\_H

Table 14-2708. Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

Table 14-2709. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0040h         |

## Figure 14-1346. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_CONTROL Name Register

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

## Table 14-2710. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

<!-- image -->

14.1.4.2.30 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_CONTROL Register

## 14.1.4.2.30.1 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_CONTROL Register (Offset = 40h) [reset = 0h]

The FW Region 2 Control Register defines the control fields for the target Ipsram16kx32e\_main\_0.ram\_vb region 2 firewall.

Return to Summary Table

<!-- image -->

14.1.4.2.31 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_0 Register

## 14.1.4.2.31.1

CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_0 Register (Offset = 44h) [reset = 0h]

The FW Region 2 Permission 0 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 2 firewall.

Return to Summary Table

Table 14-2711. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0044h         |

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_0 Name

Figure 14-1347. Register

Table 14-2712. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_0 Register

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

## Table 14-2712. Field Descriptions (continued)

<!-- image -->

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_0 Register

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

14.1.4.2.32 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_1 Register

## 14.1.4.2.32.1

CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_1 Register (Offset = 48h) [reset = 0h]

The FW Region 2 Permission 1 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 2 firewall.

Return to Summary Table

Table 14-2713. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0048h         |

Figure 14-1348. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_1 Name Register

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

Table 14-2714. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-2714. Field Descriptions (continued)

<!-- image -->

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_1 Register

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

14.1.4.2.33 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_2 Register

## 14.1.4.2.33.1

CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_2 Register (Offset = 4Ch) [reset = 0h]

The FW Region 2 Permission 2 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 2 firewall.

Return to Summary Table

Table 14-2715. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 004Ch         |

Figure 14-1349. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_2 Name Register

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

Table 14-2716. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-2716.

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_PERMISSION\_2 Register Field Descriptions (continued)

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

14.1.4.2.34 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_START\_ADDRESS\_L Register

14.1.4.2.34.1

CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_START\_ADDRESS\_L Register (Offset = 50h) [reset = 0h]

The FW Region 2 Start Address Low Register defines the start address bits 31 to 0 for the target Ipsram16kx32e\_main\_0.ram\_vb region 2 firewall.

Return to Summary Table

Table 14-2717. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0050h         |

Figure 14-1350. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_START\_ADDRESS\_L Name

Register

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

Table 14-2718. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

Table 14-2719. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0054h         |

Figure 14-1351. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_START\_ADDRESS\_H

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

Table 14-2720. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.4.2.35 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_START\_ADDRESS\_H Register

## 14.1.4.2.35.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_START\_ADDRESS\_H Register (Offset = 54h) [reset = 0h]

The FW Region 2 Start Address High Register defines the start address bits 47 to 32 for the target Ipsram16kx32e\_main\_0.ram\_vb region 2 firewall.

Return to Summary Table

<!-- image -->

14.1.4.2.36 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_END\_ADDRESS\_L Register

## 14.1.4.2.36.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_END\_ADDRESS\_L Register (Offset = 58h) [reset = FFFh]

The FW Region 2 End Address Low Register defines the end address bits 31 to 0 to include for the target Ipsram16kx32e\_main\_0.ram\_vb region 2 firewall.

Return to Summary Table

Table 14-2721. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0058h         |

Figure 14-1352. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_END\_ADDRESS\_L Name Register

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

Table 14-2722. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

Table 14-2723. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 005Ch         |

Figure 14-1353. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_END\_ADDRESS\_H Name Register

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

## Table 14-2724. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

<!-- image -->

14.1.4.2.37 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_END\_ADDRESS\_H Register

## 14.1.4.2.37.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_2\_END\_ADDRESS\_H Register (Offset = 5Ch) [reset = 0h]

The FW Region 2 End Address High Register defines the end address bits 47 to 32 to include for the target Ipsram16kx32e\_main\_0.ram\_vb region 2 firewall.

Return to Summary Table

<!-- image -->

14.1.4.2.38 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_CONTROL Register

## 14.1.4.2.38.1 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_CONTROL Register (Offset = 60h) [reset = 0h]

The FW Region 3 Control Register defines the control fields for the target Ipsram16kx32e\_main\_0.ram\_vb region 3 firewall.

Return to Summary Table

Table 14-2725. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0060h         |

## Figure 14-1354. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_CONTROL Name Register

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

## Table 14-2726. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

Table 14-2727. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0064h         |

Figure 14-1355. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_0 Name Register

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

Table 14-2728. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.4.2.39 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_0 Register

## 14.1.4.2.39.1 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_0 Register

## (Offset = 64h) [reset = 0h]

The FW Region 3 Permission 0 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 3 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2728.

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_0 Register Field Descriptions (continued)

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

Table 14-2729. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0068h         |

Figure 14-1356. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_1 Name Register

Table 14-2730. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_1 Register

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

14.1.4.2.40 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_1 Register

## 14.1.4.2.40.1 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_1 Register

## (Offset = 68h) [reset = 0h]

The FW Region 3 Permission 1 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 3 firewall.

Return to Summary Table

<!-- image -->

## Table 14-2730.

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_1 Register Field Descriptions (continued)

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

Table 14-2731. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 006Ch         |

Figure 14-1357. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_2 Name Register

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

Table 14-2732. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.4.2.41 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_2 Register

## 14.1.4.2.41.1 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_2 Register

## (Offset = 6Ch) [reset = 0h]

The FW Region 3 Permission 2 Register defines the permissions for the target Ipsram16kx32e\_main\_0.ram\_vb region 3 firewall.

Return to Summary Table

<!-- image -->

## Table 14-2732.

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_PERMISSION\_2 Register Field Descriptions (continued)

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

Table 14-2733. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0070h         |

Figure 14-1358. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_START\_ADDRESS\_L Name Register

Table 14-2734.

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

CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

14.1.4.2.42 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_START\_ADDRESS\_L Register

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_START\_ADDRESS\_L

## 14.1.4.2.42.1 Register (Offset = 70h) [reset = 0h]

The FW Region 3 Start Address Low Register defines the start address bits 31 to 0 for the target Ipsram16kx32e\_main\_0.ram\_vb region 3 firewall.

Return to Summary Table www.ti.com

<!-- image -->

14.1.4.2.43 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_START\_ADDRESS\_H Register

## 14.1.4.2.43.1

CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_START\_ADDRESS\_H Register (Offset = 74h) [reset = 0h]

The FW Region 3 Start Address High Register defines the start address bits 47 to 32 for the target Ipsram16kx32e\_main\_0.ram\_vb region 3 firewall.

Return to Summary Table

Table 14-2735. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0074h         |

## Figure 14-1359.

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_START\_ADDRESS\_H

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

## Table 14-2736. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-2737. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0078h         |

Figure 14-1360. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_END\_ADDRESS\_L Name Register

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

Table 14-2738. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

14.1.4.2.44 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_END\_ADDRESS\_L Register

## 14.1.4.2.44.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_END\_ADDRESS\_L Register (Offset = 78h) [reset = FFFh]

The FW Region 3 End Address Low Register defines the end address bits 31 to 0 to include for the target Ipsram16kx32e\_main\_0.ram\_vb region 3 firewall.

Return to Summary Table

<!-- image -->

14.1.4.2.45 CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_END\_ADDRESS\_H Register

## 14.1.4.2.45.1

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_END\_ADDRESS\_H Register (Offset = 7Ch) [reset = 0h]

The FW Region 3 End Address High Register defines the end address bits 47 to 32 to include for the target Ipsram16kx32e\_main\_0.ram\_vb region 3 firewall.

Return to Summary Table

Table 14-2739. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 007Ch         |

## CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_END\_ADDRESS\_H Name

Figure 14-1361. Register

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

## Table 14-2740. CBASS\_CENTRAL\_FW\_IPSRAM16KX32E\_MAIN\_0\_RAM\_VB\_FW\_REGION\_3\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

## 14.1.4.2.46

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_0\_CONTROL Register

## 14.1.4.2.46.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_CONTROL Register (Offset = 400h) [reset = 0h]

The FW Region 0 Control Register defines the control fields for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 0 firewall.

Return to Summary Table

Table 14-2741. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0400h         |

Figure 14-1362. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_CONTROL Name Register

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

## Table 14-2742. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_0\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-2742.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_CONTROL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.47

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_0\_PERMISSION\_0 Register

## 14.1.4.2.47.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_0 Register (Offset = 404h) [reset = 0h]

The FW Region 0 Permission 0 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 0 firewall.

Return to Summary Table

Table 14-2743. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0404h         |

## Figure 14-1363.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_0 Name Register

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

## Table 14-2744.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2744.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.48

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_0\_PERMISSION\_1 Register

## 14.1.4.2.48.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_1 Register (Offset = 408h) [reset = 0h]

The FW Region 0 Permission 1 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 0 firewall.

Return to Summary Table

Table 14-2745. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0408h         |

## Figure 14-1364.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_1 Name Register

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

## Table 14-2746.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2746.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.49

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_0\_PERMISSION\_2 Register

## 14.1.4.2.49.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_2 Register (Offset = 40Ch) [reset = 0h]

The FW Region 0 Permission 2 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 0 firewall.

Return to Summary Table

Table 14-2747. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 040Ch         |

## Figure 14-1365.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_2 Name Register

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

## Table 14-2748.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2748.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

14.1.4.2.50

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_0\_START\_ADDRESS\_L Register

## 14.1.4.2.50.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_START\_ADDRESS\_L Register (Offset = 410h) [reset = 0h]

The FW Region 0 Start Address Low Register defines the start address bits 31 to 0 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 0 firewall.

Return to Summary Table

Table 14-2749. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0410h         |

## Figure 14-1366.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_START\_ADDRESS\_L Name Register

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

## Table 14-2750. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_0\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.51

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_0\_START\_ADDRESS\_H Register

## 14.1.4.2.51.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_START\_ADDRESS\_H Register (Offset = 414h) [reset = 0h]

The FW Region 0 Start Address High Register defines the start address bits 47 to 32 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 0 firewall.

Return to Summary Table

Table 14-2751. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0414h         |

## Figure 14-1367.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_START\_ADDRESS\_H Name Register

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

## Table 14-2752. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_0\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

## 14.1.4.2.52

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_0\_END\_ADDRESS\_L Register

## 14.1.4.2.52.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_END\_ADDRESS\_L Register (Offset = 418h) [reset = FFFh]

The FW Region 0 End Address Low Register defines the end address bits 31 to 0 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 0 firewall.

Return to Summary Table

Table 14-2753. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0418h         |

## Figure 14-1368.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_END\_ADDRESS\_L Name Register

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

## Table 14-2754. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_0\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.53

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_0\_END\_ADDRESS\_H Register

## 14.1.4.2.53.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_END\_ADDRESS\_H Register (Offset = 41Ch) [reset = 0h]

The FW Region 0 End Address High Register defines the end address bits 47 to 32 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 0 firewall.

Return to Summary Table

Table 14-2755. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 041Ch         |

Figure 14-1369.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_0\_END\_ADDRESS\_H Name Register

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

## Table 14-2756. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_0\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.54

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_1\_CONTROL Register

## 14.1.4.2.54.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_CONTROL Register (Offset = 420h) [reset = 0h]

The FW Region 1 Control Register defines the control fields for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 1 firewall.

Return to Summary Table

Table 14-2757. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0420h         |

Figure 14-1370. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_CONTROL Name Register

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

## Table 14-2758. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_1\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-2758.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_CONTROL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.55

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_1\_PERMISSION\_0 Register

## 14.1.4.2.55.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_0 Register (Offset = 424h) [reset = 0h]

The FW Region 1 Permission 0 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 1 firewall.

Return to Summary Table

Table 14-2759. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0424h         |

## Figure 14-1371.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_0 Name Register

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

## Table 14-2760.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2760.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.56

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_1\_PERMISSION\_1 Register

## 14.1.4.2.56.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_1 Register (Offset = 428h) [reset = 0h]

The FW Region 1 Permission 1 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 1 firewall.

Return to Summary Table

Table 14-2761. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0428h         |

## Figure 14-1372.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_1 Name Register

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

## Table 14-2762.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2762.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.57

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_1\_PERMISSION\_2 Register

## 14.1.4.2.57.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_2 Register (Offset = 42Ch) [reset = 0h]

The FW Region 1 Permission 2 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 1 firewall.

Return to Summary Table

Table 14-2763. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 042Ch         |

## Figure 14-1373.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_2 Name Register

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

## Table 14-2764.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2764.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

14.1.4.2.58

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_1\_START\_ADDRESS\_L Register

## 14.1.4.2.58.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_START\_ADDRESS\_L Register (Offset = 430h) [reset = 0h]

The FW Region 1 Start Address Low Register defines the start address bits 31 to 0 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 1 firewall.

Return to Summary Table

Table 14-2765. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0430h         |

## Figure 14-1374.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_START\_ADDRESS\_L Name Register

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

## Table 14-2766. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_1\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.59

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_1\_START\_ADDRESS\_H Register

## 14.1.4.2.59.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_START\_ADDRESS\_H Register (Offset = 434h) [reset = 0h]

The FW Region 1 Start Address High Register defines the start address bits 47 to 32 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 1 firewall.

Return to Summary Table

Table 14-2767. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0434h         |

## Figure 14-1375.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_START\_ADDRESS\_H Name Register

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

## Table 14-2768. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_1\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

## 14.1.4.2.60

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_1\_END\_ADDRESS\_L Register

## 14.1.4.2.60.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_END\_ADDRESS\_L Register (Offset = 438h) [reset = FFFh]

The FW Region 1 End Address Low Register defines the end address bits 31 to 0 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 1 firewall.

Return to Summary Table

Table 14-2769. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0438h         |

## Figure 14-1376. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_END\_ADDRESS\_L Name Register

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

## Table 14-2770. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_1\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.61

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_1\_END\_ADDRESS\_H Register

## 14.1.4.2.61.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_END\_ADDRESS\_H Register (Offset = 43Ch) [reset = 0h]

The FW Region 1 End Address High Register defines the end address bits 47 to 32 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 1 firewall.

Return to Summary Table

Table 14-2771. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 043Ch         |

## Figure 14-1377.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_1\_END\_ADDRESS\_H Name Register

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

## Table 14-2772. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_1\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.62

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_2\_CONTROL Register

## 14.1.4.2.62.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_CONTROL Register (Offset = 440h) [reset = 0h]

The FW Region 2 Control Register defines the control fields for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 2 firewall.

Return to Summary Table

Table 14-2773. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0440h         |

## Figure 14-1378.

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_CONTROL Name Register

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

## Table 14-2774. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_2\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-2774.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_CONTROL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.63

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_2\_PERMISSION\_0 Register

## 14.1.4.2.63.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_0 Register (Offset = 444h) [reset = 0h]

The FW Region 2 Permission 0 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 2 firewall.

Return to Summary Table

Table 14-2775. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0444h         |

## Figure 14-1379.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_0 Name Register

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

## Table 14-2776.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2776.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.64

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_2\_PERMISSION\_1 Register

## 14.1.4.2.64.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_1 Register (Offset = 448h) [reset = 0h]

The FW Region 2 Permission 1 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 2 firewall.

Return to Summary Table

Table 14-2777. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0448h         |

## Figure 14-1380.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_1 Name Register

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

## Table 14-2778.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2778.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.65

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_2\_PERMISSION\_2 Register

## 14.1.4.2.65.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_2 Register (Offset = 44Ch) [reset = 0h]

The FW Region 2 Permission 2 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 2 firewall.

Return to Summary Table

Table 14-2779. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 044Ch         |

## Figure 14-1381.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_2 Name Register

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

## Table 14-2780.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2780.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.66

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_2\_START\_ADDRESS\_L Register

## 14.1.4.2.66.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_START\_ADDRESS\_L Register (Offset = 450h) [reset = 0h]

The FW Region 2 Start Address Low Register defines the start address bits 31 to 0 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 2 firewall.

Return to Summary Table

Table 14-2781. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0450h         |

## Figure 14-1382.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_START\_ADDRESS\_L Name Register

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

## Table 14-2782. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_2\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.67

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_2\_START\_ADDRESS\_H Register

## 14.1.4.2.67.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_START\_ADDRESS\_H Register (Offset = 454h) [reset = 0h]

The FW Region 2 Start Address High Register defines the start address bits 47 to 32 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 2 firewall.

Return to Summary Table

Table 14-2783. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0454h         |

## Figure 14-1383.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_START\_ADDRESS\_H Name Register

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

## Table 14-2784. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_2\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

## 14.1.4.2.68

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_2\_END\_ADDRESS\_L Register

## 14.1.4.2.68.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_END\_ADDRESS\_L Register (Offset = 458h) [reset = FFFh]

The FW Region 2 End Address Low Register defines the end address bits 31 to 0 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 2 firewall.

Return to Summary Table

Table 14-2785. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0458h         |

Figure 14-1384.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_2\_END\_ADDRESS\_L Name Register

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

## Table 14-2786. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_2\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.69

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_2\_END\_ADDRESS\_H Register

## 14.1.4.2.69.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_END\_ADDRESS\_H Register (Offset = 45Ch) [reset = 0h]

The FW Region 2 End Address High Register defines the end address bits 47 to 32 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 2 firewall.

Return to Summary Table

Table 14-2787. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 045Ch         |

## Figure 14-1385.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_2\_END\_ADDRESS\_H Name Register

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

## Table 14-2788. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_2\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.70

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_3\_CONTROL Register

## 14.1.4.2.70.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_CONTROL Register (Offset = 460h) [reset = 0h]

The FW Region 3 Control Register defines the control fields for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 3 firewall.

Return to Summary Table

Table 14-2789. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0460h         |

## Figure 14-1386.

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_CONTROL Name Register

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

## Table 14-2790. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_3\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-2790.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_CONTROL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.71

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_3\_PERMISSION\_0 Register

## 14.1.4.2.71.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_0 Register (Offset = 464h) [reset = 0h]

The FW Region 3 Permission 0 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 3 firewall.

Return to Summary Table

Table 14-2791. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0464h         |

## Figure 14-1387.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_0 Name Register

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

## Table 14-2792.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2792.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.72

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_3\_PERMISSION\_1 Register

## 14.1.4.2.72.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_1 Register (Offset = 468h) [reset = 0h]

The FW Region 3 Permission 1 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 3 firewall.

Return to Summary Table

Table 14-2793. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0468h         |

## Figure 14-1388.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_1 Name Register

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

## Table 14-2794.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2794.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.73

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_3\_PERMISSION\_2 Register

## 14.1.4.2.73.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_2 Register (Offset = 46Ch) [reset = 0h]

The FW Region 3 Permission 2 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 3 firewall.

Return to Summary Table

Table 14-2795. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 046Ch         |

## Figure 14-1389.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_2 Name Register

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

## Table 14-2796.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2796.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.74

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_3\_START\_ADDRESS\_L Register

## 14.1.4.2.74.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_START\_ADDRESS\_L Register (Offset = 470h) [reset = 0h]

The FW Region 3 Start Address Low Register defines the start address bits 31 to 0 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 3 firewall.

Return to Summary Table

Table 14-2797. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0470h         |

## Figure 14-1390.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_START\_ADDRESS\_L Name Register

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

## Table 14-2798. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_3\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.75

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_3\_START\_ADDRESS\_H Register

## 14.1.4.2.75.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_START\_ADDRESS\_H Register (Offset = 474h) [reset = 0h]

The FW Region 3 Start Address High Register defines the start address bits 47 to 32 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 3 firewall.

Return to Summary Table

Table 14-2799. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0474h         |

## Figure 14-1391.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_START\_ADDRESS\_H Name Register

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

## Table 14-2800. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_3\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

## 14.1.4.2.76

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_3\_END\_ADDRESS\_L Register

## 14.1.4.2.76.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_END\_ADDRESS\_L Register (Offset = 478h) [reset = FFFh]

The FW Region 3 End Address Low Register defines the end address bits 31 to 0 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 3 firewall.

Return to Summary Table

Table 14-2801. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0478h         |

## Figure 14-1392.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_END\_ADDRESS\_L Name Register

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

## Table 14-2802. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_3\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.77

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_3\_END\_ADDRESS\_H Register

## 14.1.4.2.77.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_END\_ADDRESS\_H Register (Offset = 47Ch) [reset = 0h]

The FW Region 3 End Address High Register defines the end address bits 47 to 32 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 3 firewall.

Return to Summary Table

Table 14-2803. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 047Ch         |

## Figure 14-1393.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_3\_END\_ADDRESS\_H Name Register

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

## Table 14-2804. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_3\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.78

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_4\_CONTROL Register

## 14.1.4.2.78.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_CONTROL Register (Offset = 480h) [reset = 0h]

The FW Region 4 Control Register defines the control fields for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 4 firewall.

Return to Summary Table

Table 14-2805. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0480h         |

Figure 14-1394. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_CONTROL Name Register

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

## Table 14-2806. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_4\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2806.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_CONTROL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.79

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_4\_PERMISSION\_0 Register

## 14.1.4.2.79.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_0 Register (Offset = 484h) [reset = 0h]

The FW Region 4 Permission 0 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 4 firewall.

Return to Summary Table

Table 14-2807. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0484h         |

## Figure 14-1395.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_0 Name Register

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

## Table 14-2808.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2808.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.80

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_4\_PERMISSION\_1 Register

## 14.1.4.2.80.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_1 Register (Offset = 488h) [reset = 0h]

The FW Region 4 Permission 1 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 4 firewall.

Return to Summary Table

Table 14-2809. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0488h         |

## Figure 14-1396.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_1 Name Register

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

## Table 14-2810.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2810.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.81

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_4\_PERMISSION\_2 Register

## 14.1.4.2.81.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_2 Register (Offset = 48Ch) [reset = 0h]

The FW Region 4 Permission 2 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 4 firewall.

Return to Summary Table

Table 14-2811. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 048Ch         |

## Figure 14-1397.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_2 Name Register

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

## Table 14-2812.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2812.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.82

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_4\_START\_ADDRESS\_L Register

## 14.1.4.2.82.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_START\_ADDRESS\_L Register (Offset = 490h) [reset = 0h]

The FW Region 4 Start Address Low Register defines the start address bits 31 to 0 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 4 firewall.

Return to Summary Table

Table 14-2813. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0490h         |

Figure 14-1398.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_START\_ADDRESS\_L Name Register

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

## Table 14-2814. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_4\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.83

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_4\_START\_ADDRESS\_H Register

## 14.1.4.2.83.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_START\_ADDRESS\_H Register (Offset = 494h) [reset = 0h]

The FW Region 4 Start Address High Register defines the start address bits 47 to 32 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 4 firewall.

Return to Summary Table

Table 14-2815. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0494h         |

## Figure 14-1399.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_START\_ADDRESS\_H Name Register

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

## Table 14-2816. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_4\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

## 14.1.4.2.84

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_4\_END\_ADDRESS\_L Register

## 14.1.4.2.84.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_END\_ADDRESS\_L Register (Offset = 498h) [reset = FFFh]

The FW Region 4 End Address Low Register defines the end address bits 31 to 0 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 4 firewall.

Return to Summary Table

Table 14-2817. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0498h         |

Figure 14-1400.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_END\_ADDRESS\_L Name Register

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

## Table 14-2818. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_4\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.85

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_4\_END\_ADDRESS\_H Register

## 14.1.4.2.85.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_END\_ADDRESS\_H Register (Offset = 49Ch) [reset = 0h]

The FW Region 4 End Address High Register defines the end address bits 47 to 32 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 4 firewall.

Return to Summary Table

Table 14-2819. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 049Ch         |

## Figure 14-1401.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_4\_END\_ADDRESS\_H Name Register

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

## Table 14-2820. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_4\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.86

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_5\_CONTROL Register

## 14.1.4.2.86.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_CONTROL Register (Offset = 4A0h) [reset = 0h]

The FW Region 5 Control Register defines the control fields for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 5 firewall.

Return to Summary Table

Table 14-2821. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04A0h         |

Figure 14-1402. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_CONTROL Name Register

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

## Table 14-2822. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_5\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-2822.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_CONTROL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.87

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_5\_PERMISSION\_0 Register

## 14.1.4.2.87.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_0 Register (Offset = 4A4h) [reset = 0h]

The FW Region 5 Permission 0 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 5 firewall.

Return to Summary Table

Table 14-2823. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04A4h         |

## Figure 14-1403.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_0 Name Register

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

## Table 14-2824.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2824.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.88

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_5\_PERMISSION\_1 Register

## 14.1.4.2.88.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_1 Register (Offset = 4A8h) [reset = 0h]

The FW Region 5 Permission 1 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 5 firewall.

Return to Summary Table

Table 14-2825. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04A8h         |

## Figure 14-1404.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_1 Name Register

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

## Table 14-2826.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2826.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.89

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_5\_PERMISSION\_2 Register

## 14.1.4.2.89.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_2 Register (Offset = 4ACh) [reset = 0h]

The FW Region 5 Permission 2 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 5 firewall.

Return to Summary Table

Table 14-2827. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04ACh         |

## Figure 14-1405.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_2 Name Register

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

## Table 14-2828.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2828.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.90

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_5\_START\_ADDRESS\_L Register

## 14.1.4.2.90.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_START\_ADDRESS\_L Register (Offset = 4B0h) [reset = 0h]

The FW Region 5 Start Address Low Register defines the start address bits 31 to 0 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 5 firewall.

Return to Summary Table

Table 14-2829. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04B0h         |

## Figure 14-1406.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_START\_ADDRESS\_L Name Register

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

## Table 14-2830. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_5\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.91

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_5\_START\_ADDRESS\_H Register

## 14.1.4.2.91.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_START\_ADDRESS\_H Register (Offset = 4B4h) [reset = 0h]

The FW Region 5 Start Address High Register defines the start address bits 47 to 32 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 5 firewall.

Return to Summary Table

Table 14-2831. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04B4h         |

## Figure 14-1407.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_START\_ADDRESS\_H Name Register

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

## Table 14-2832. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_5\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

## 14.1.4.2.92

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_5\_END\_ADDRESS\_L Register

## 14.1.4.2.92.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_END\_ADDRESS\_L Register (Offset = 4B8h) [reset = FFFh]

The FW Region 5 End Address Low Register defines the end address bits 31 to 0 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 5 firewall.

Return to Summary Table

Table 14-2833. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04B8h         |

Figure 14-1408.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_END\_ADDRESS\_L Name Register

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

## Table 14-2834. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_5\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.93

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_5\_END\_ADDRESS\_H Register

## 14.1.4.2.93.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_END\_ADDRESS\_H Register (Offset = 4BCh) [reset = 0h]

The FW Region 5 End Address High Register defines the end address bits 47 to 32 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 5 firewall.

Return to Summary Table

Table 14-2835. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04BCh         |

## Figure 14-1409.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_5\_END\_ADDRESS\_H Name Register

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

## Table 14-2836. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_5\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.94

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_6\_CONTROL Register

## 14.1.4.2.94.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_CONTROL Register (Offset = 4C0h) [reset = 0h]

The FW Region 6 Control Register defines the control fields for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 6 firewall.

Return to Summary Table

Table 14-2837. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04C0h         |

Figure 14-1410. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_CONTROL Name Register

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

## Table 14-2838. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_6\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2838.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_CONTROL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.95

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_6\_PERMISSION\_0 Register

## 14.1.4.2.95.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_0 Register (Offset = 4C4h) [reset = 0h]

The FW Region 6 Permission 0 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 6 firewall.

Return to Summary Table

Table 14-2839. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04C4h         |

## Figure 14-1411.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_0 Name Register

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

## Table 14-2840.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2840.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.96

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_6\_PERMISSION\_1 Register

## 14.1.4.2.96.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_1 Register (Offset = 4C8h) [reset = 0h]

The FW Region 6 Permission 1 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 6 firewall.

Return to Summary Table

Table 14-2841. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04C8h         |

## Figure 14-1412.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_1 Name Register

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

## Table 14-2842.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2842.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.97

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_6\_PERMISSION\_2 Register

## 14.1.4.2.97.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_2 Register (Offset = 4CCh) [reset = 0h]

The FW Region 6 Permission 2 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 6 firewall.

Return to Summary Table

Table 14-2843. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04CCh         |

## Figure 14-1413.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_2 Name Register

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

## Table 14-2844.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2844.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.98

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_6\_START\_ADDRESS\_L Register

## 14.1.4.2.98.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_START\_ADDRESS\_L Register (Offset = 4D0h) [reset = 0h]

The FW Region 6 Start Address Low Register defines the start address bits 31 to 0 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 6 firewall.

Return to Summary Table

Table 14-2845. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04D0h         |

Figure 14-1414. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_6\_START\_ADDRESS\_L Name Register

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

## Table 14-2846. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_6\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.99

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_6\_START\_ADDRESS\_H Register

## 14.1.4.2.99.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_START\_ADDRESS\_H Register (Offset = 4D4h) [reset = 0h]

The FW Region 6 Start Address High Register defines the start address bits 47 to 32 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 6 firewall.

Return to Summary Table

Table 14-2847. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04D4h         |

## Figure 14-1415.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_START\_ADDRESS\_H Name Register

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

## Table 14-2848. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_6\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

14.1.4.2.100

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_6\_END\_ADDRESS\_L Register

## 14.1.4.2.100.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_END\_ADDRESS\_L Register (Offset = 4D8h) [reset = FFFh]

The FW Region 6 End Address Low Register defines the end address bits 31 to 0 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 6 firewall.

Return to Summary Table

Table 14-2849. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04D8h         |

Figure 14-1416.

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_END\_ADDRESS\_L Name Register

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

## Table 14-2850. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_6\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.101

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_6\_END\_ADDRESS\_H Register

## 14.1.4.2.101.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_END\_ADDRESS\_H Register (Offset = 4DCh) [reset = 0h]

The FW Region 6 End Address High Register defines the end address bits 47 to 32 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 6 firewall.

Return to Summary Table

Table 14-2851. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04DCh         |

Figure 14-1417.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_6\_END\_ADDRESS\_H Name Register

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

## Table 14-2852. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_6\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.102

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_7\_CONTROL Register

## 14.1.4.2.102.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_CONTROL Register (Offset = 4E0h) [reset = 0h]

The FW Region 7 Control Register defines the control fields for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 7 firewall.

Return to Summary Table

Table 14-2853. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04E0h         |

Figure 14-1418. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_7\_CONTROL Name Register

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

## Table 14-2854. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_7\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-2854.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_CONTROL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

14.1.4.2.103

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_7\_PERMISSION\_0 Register

## 14.1.4.2.103.1

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_0 Register (Offset = 4E4h) [reset = 0h]

The FW Region 7 Permission 0 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 7 firewall.

Return to Summary Table

Table 14-2855. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04E4h         |

## Figure 14-1419.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_0 Name Register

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

## Table 14-2856.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2856.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.104

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_7\_PERMISSION\_1 Register

## 14.1.4.2.104.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_1 Register (Offset = 4E8h) [reset = 0h]

The FW Region 7 Permission 1 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 7 firewall.

Return to Summary Table

Table 14-2857. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04E8h         |

## Figure 14-1420.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_1 Name Register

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

## Table 14-2858.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2858.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.105

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_7\_PERMISSION\_2 Register

## 14.1.4.2.105.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_2 Register (Offset = 4ECh) [reset = 0h]

The FW Region 7 Permission 2 Register defines the permissions for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 7 firewall.

Return to Summary Table

Table 14-2859. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04ECh         |

## Figure 14-1421.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_2 Name Register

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

## Table 14-2860.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2860.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

14.1.4.2.106

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_7\_START\_ADDRESS\_L Register

## 14.1.4.2.106.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_START\_ADDRESS\_L Register (Offset = 4F0h) [reset = 0h]

The FW Region 7 Start Address Low Register defines the start address bits 31 to 0 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 7 firewall.

Return to Summary Table

Table 14-2861. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04F0h         |

## Figure 14-1422.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_7\_START\_ADDRESS\_L Name Register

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

## Table 14-2862. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_7\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.4.2.107

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_7\_START\_ADDRESS\_H Register

## 14.1.4.2.107.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_START\_ADDRESS\_H Register (Offset = 4F4h) [reset = 0h]

The FW Region 7 Start Address High Register defines the start address bits 47 to 32 for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 7 firewall.

Return to Summary Table

Table 14-2863. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04F4h         |

## Figure 14-1423.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_START\_ADDRESS\_H Name Register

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

## Table 14-2864. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_7\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

14.1.4.2.108

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_7\_END\_ADDRESS\_L Register

## 14.1.4.2.108.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_END\_ADDRESS\_L Register (Offset = 4F8h) [reset = FFFh]

The FW Region 7 End Address Low Register defines the end address bits 31 to 0 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 7 firewall.

Return to Summary Table

Table 14-2865. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04F8h         |

## Figure 14-1424. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_END\_ADDRESS\_L Name Register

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

## Table 14-2866. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_7\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.4.2.109

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_FW\_REGION \_7\_END\_ADDRESS\_H Register

## 14.1.4.2.109.1

CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_END\_ADDRESS\_H Register (Offset = 4FCh) [reset = 0h]

The FW Region 7 End Address High Register defines the end address bits 47 to 32 to include for the target export\_am62\_main\_central\_cbass\_to\_am62\_mcu\_cbass\_data\_l0.slv region 7 firewall.

Return to Summary Table

Table 14-2867. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 04FCh         |

Figure 14-1425.

## CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F W\_REGION\_7\_END\_ADDRESS\_H Name Register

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

## Table 14-2868. CBASS\_CENTRAL\_FW\_EXPORT\_AM62\_MAIN\_CENTRAL\_CBASS\_TO\_AM62\_MCU\_CBASS\_DATA\_L0\_F

## W\_REGION\_7\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.110

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_CONTROL Register

## 14.1.4.2.110.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_CONTR OL Register (Offset = 800h) [reset = 0h]

The FW Region 0 Control Register defines the control fields for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 0 firewall.

Return to Summary Table

Table 14-2869. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0800h         |

## Figure 14-1426. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_CONTR

## OL Name Register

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
| RESERVED | RESERVED | RESERVED | LOCK     | ENABLE   | ENABLE   | ENABLE     | ENABLE     |
| NONE     | NONE     | NONE     | R/W1TS   | R/W      | R/W      | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |

## Table 14-2870.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_CONTR OL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-2870.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_CONTR OL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.111

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMISSION\_0 Register

## 14.1.4.2.111.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_0 Register (Offset = 804h) [reset = 0h]

The FW Region 0 Permission 0 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 0 firewall.

Return to Summary Table

Table 14-2871. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0804h         |

Figure 14-1427. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_0 Name Register

Table 14-2872.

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

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2872.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.112

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMISSION\_1 Register

## 14.1.4.2.112.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_1 Register (Offset = 808h) [reset = 0h]

The FW Region 0 Permission 1 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 0 firewall.

Return to Summary Table

Table 14-2873. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0808h         |

Figure 14-1428. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_1 Name Register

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

## Table 14-2874.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI

## Table 14-2874. SSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.113

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMISSION\_2 Register

## 14.1.4.2.113.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_2 Register (Offset = 80Ch) [reset = 0h]

The FW Region 0 Permission 2 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 0 firewall.

Return to Summary Table

Table 14-2875. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 080Ch         |

Figure 14-1429. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_2 Name Register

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

## Table 14-2876.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2876.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_PERMI SSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.114

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_START\_ADDRESS \_L Register

## 14.1.4.2.114.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_START \_ADDRESS\_L Register (Offset = 810h) [reset = 0h]

The FW Region 0 Start Address Low Register defines the start address bits 31 to 0 for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 0 firewall.

Return to Summary Table

Table 14-2877. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0810h         |

Figure 14-1430. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_START \_ADDRESS\_L Name Register

Table 14-2878. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_START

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

## \_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.115

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_START\_ADDRESS \_H Register

## 14.1.4.2.115.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_START \_ADDRESS\_H Register (Offset = 814h) [reset = 0h]

The FW Region 0 Start Address High Register defines the start address bits 47 to 32 for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 0 firewall.

Return to Summary Table

Table 14-2879. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0814h         |

## Figure 14-1431.

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_START \_ADDRESS\_H Name Register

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

## Table 14-2880.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_START \_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

## 14.1.4.2.116

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_END\_ADDRESS\_L Register

## 14.1.4.2.116.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_END\_A DDRESS\_L Register (Offset = 818h) [reset = FFFh]

The FW Region 0 End Address Low Register defines the end address bits 31 to 0 to include for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 0 firewall.

Return to Summary Table

Table 14-2881. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0818h         |

Figure 14-1432. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_END\_A DDRESS\_L Name Register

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

Table 14-2882. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_END\_A DDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.117

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_END\_ADDRESS\_H Register

## 14.1.4.2.117.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_END\_A DDRESS\_H Register (Offset = 81Ch) [reset = 0h]

The FW Region 0 End Address High Register defines the end address bits 47 to 32 to include for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 0 firewall.

Return to Summary Table

Table 14-2883. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 081Ch         |

Figure 14-1433. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_END\_A DDRESS\_H Name Register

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

## Table 14-2884. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_0\_END\_A DDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.118

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_CONTROL Register

## 14.1.4.2.118.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_CONTR OL Register (Offset = 820h) [reset = 0h]

The FW Region 1 Control Register defines the control fields for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 1 firewall.

Return to Summary Table

Table 14-2885. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0820h         |

## Figure 14-1434. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_CONTR

## OL Name Register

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
| RESERVED | RESERVED | RESERVED | LOCK     | ENABLE   | ENABLE   | ENABLE     | ENABLE     |
| NONE     | NONE     | NONE     | R/W1TS   | R/W      | R/W      | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |

## Table 14-2886.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_CONTR OL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-2886.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_CONTR OL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.119

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMISSION\_0 Register

## 14.1.4.2.119.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_0 Register (Offset = 824h) [reset = 0h]

The FW Region 1 Permission 0 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 1 firewall.

Return to Summary Table

Table 14-2887. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0824h         |

Figure 14-1435. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_0 Name Register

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

## Table 14-2888.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2888.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.120

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMISSION\_1 Register

## 14.1.4.2.120.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_1 Register (Offset = 828h) [reset = 0h]

The FW Region 1 Permission 1 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 1 firewall.

Return to Summary Table

Table 14-2889. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0828h         |

Figure 14-1436. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_1 Name Register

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

## Table 14-2890.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2890.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.121

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMISSION\_2 Register

## 14.1.4.2.121.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_2 Register (Offset = 82Ch) [reset = 0h]

The FW Region 1 Permission 2 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 1 firewall.

Return to Summary Table

Table 14-2891. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 082Ch         |

## Figure 14-1437.

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_2 Name Register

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

## Table 14-2892.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-2892.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_PERMI SSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.122

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_START\_ADDRESS \_L Register

## 14.1.4.2.122.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_START \_ADDRESS\_L Register (Offset = 830h) [reset = 0h]

The FW Region 1 Start Address Low Register defines the start address bits 31 to 0 for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 1 firewall.

Return to Summary Table

Table 14-2893. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0830h         |

Figure 14-1438. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_START \_ADDRESS\_L Name Register

Table 14-2894. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_START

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

## \_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.123

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_START\_ADDRESS \_H Register

## 14.1.4.2.123.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_START \_ADDRESS\_H Register (Offset = 834h) [reset = 0h]

The FW Region 1 Start Address High Register defines the start address bits 47 to 32 for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 1 firewall.

Return to Summary Table

Table 14-2895. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0834h         |

Figure 14-1439. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_START

## \_ADDRESS\_H Name Register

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

## Table 14-2896. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_START

## \_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

## 14.1.4.2.124

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_END\_ADDRESS\_L Register

## 14.1.4.2.124.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_END\_A DDRESS\_L Register (Offset = 838h) [reset = FFFh]

The FW Region 1 End Address Low Register defines the end address bits 31 to 0 to include for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 1 firewall.

Return to Summary Table

Table 14-2897. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0838h         |

Figure 14-1440. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_END\_A DDRESS\_L Name Register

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

Table 14-2898. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_END\_A DDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.125

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_END\_ADDRESS\_H Register

## 14.1.4.2.125.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_END\_A DDRESS\_H Register (Offset = 83Ch) [reset = 0h]

The FW Region 1 End Address High Register defines the end address bits 47 to 32 to include for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 1 firewall.

Return to Summary Table

Table 14-2899. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 083Ch         |

Figure 14-1441. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_END\_A DDRESS\_H Name Register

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

## Table 14-2900. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_1\_END\_A DDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.126

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_CONTROL Register

## 14.1.4.2.126.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_CONTR OL Register (Offset = 840h) [reset = 0h]

The FW Region 2 Control Register defines the control fields for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 2 firewall.

Return to Summary Table

Table 14-2901. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0840h         |

## Figure 14-1442.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_CONTR OL Name Register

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
| RESERVED | RESERVED | RESERVED | LOCK     | ENABLE   | ENABLE   | ENABLE     | ENABLE     |
| NONE     | NONE     | NONE     | R/W1TS   | R/W      | R/W      | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |

## Table 14-2902.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_CONTR OL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-2902.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_CONTR OL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.127

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMISSION\_0 Register

## 14.1.4.2.127.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_0 Register (Offset = 844h) [reset = 0h]

The FW Region 2 Permission 0 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 2 firewall.

Return to Summary Table

Table 14-2903. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0844h         |

Figure 14-1443. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_0 Name Register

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

## Table 14-2904.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2904. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.128

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMISSION\_1 Register

## 14.1.4.2.128.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_1 Register (Offset = 848h) [reset = 0h]

The FW Region 2 Permission 1 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 2 firewall.

Return to Summary Table

Table 14-2905. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0848h         |

Figure 14-1444. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_1 Name Register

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

## Table 14-2906.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2906.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.129

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMISSION\_2 Register

## 14.1.4.2.129.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_2 Register (Offset = 84Ch) [reset = 0h]

The FW Region 2 Permission 2 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 2 firewall.

Return to Summary Table

Table 14-2907. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 084Ch         |

Figure 14-1445. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_2 Name Register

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

## Table 14-2908.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2908.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_PERMI SSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

14.1.4.2.130

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_START\_ADDRESS \_L Register

## 14.1.4.2.130.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_START \_ADDRESS\_L Register (Offset = 850h) [reset = 0h]

The FW Region 2 Start Address Low Register defines the start address bits 31 to 0 for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 2 firewall.

Return to Summary Table

Table 14-2909. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0850h         |

Figure 14-1446. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_START \_ADDRESS\_L Name Register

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

Table 14-2910. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_START \_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.131

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_START\_ADDRESS \_H Register

## 14.1.4.2.131.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_START \_ADDRESS\_H Register (Offset = 854h) [reset = 0h]

The FW Region 2 Start Address High Register defines the start address bits 47 to 32 for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 2 firewall.

Return to Summary Table

## Table 14-2911. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0854h         |

## Figure 14-1447.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_START \_ADDRESS\_H Name Register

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

## Table 14-2912.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_START \_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

## 14.1.4.2.132

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_END\_ADDRESS\_L Register

## 14.1.4.2.132.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_END\_A DDRESS\_L Register (Offset = 858h) [reset = FFFh]

The FW Region 2 End Address Low Register defines the end address bits 31 to 0 to include for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 2 firewall.

Return to Summary Table

Table 14-2913. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0858h         |

Figure 14-1448. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_END\_A DDRESS\_L Name Register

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

Table 14-2914. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_END\_A DDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.133

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_END\_ADDRESS\_H Register

## 14.1.4.2.133.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_END\_A DDRESS\_H Register (Offset = 85Ch) [reset = 0h]

The FW Region 2 End Address High Register defines the end address bits 47 to 32 to include for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 2 firewall.

Return to Summary Table

Table 14-2915. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 085Ch         |

Figure 14-1449. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_END\_A DDRESS\_H Name Register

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

## Table 14-2916. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_2\_END\_A DDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

## 14.1.4.2.134

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_CONTROL Register

## 14.1.4.2.134.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_CONTR OL Register (Offset = 860h) [reset = 0h]

The FW Region 3 Control Register defines the control fields for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 3 firewall.

Return to Summary Table

Table 14-2917. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0860h         |

## Figure 14-1450. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_CONTR OL Name Register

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
| RESERVED | RESERVED | RESERVED | LOCK     | ENABLE   | ENABLE   | ENABLE     | ENABLE     |
| NONE     | NONE     | NONE     | R/W1TS   | R/W      | R/W      | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |

## Table 14-2918.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_CONTR OL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-2918.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_CONTR OL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------|
| 3:0   | ENABLE  | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.135

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMISSION\_0 Register

## 14.1.4.2.135.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_0 Register (Offset = 864h) [reset = 0h]

The FW Region 3 Permission 0 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 3 firewall.

Return to Summary Table

Table 14-2919. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0864h         |

Figure 14-1451. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_0 Name Register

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

## Table 14-2920.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2920.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.136

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMISSION\_1 Register

## 14.1.4.2.136.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_1 Register (Offset = 868h) [reset = 0h]

The FW Region 3 Permission 1 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 3 firewall.

Return to Summary Table

Table 14-2921. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0868h         |

Figure 14-1452. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_1 Name Register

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

## Table 14-2922.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2922.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.137

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMISSION\_2 Register

## 14.1.4.2.137.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_2 Register (Offset = 86Ch) [reset = 0h]

The FW Region 3 Permission 2 Register defines the permissions for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 3 firewall.

Return to Summary Table

Table 14-2923. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 086Ch         |

Figure 14-1453. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_2 Name Register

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

## Table 14-2924.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2924. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_PERMI SSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    13 | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n            |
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

## 14.1.4.2.138

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_START\_ADDRESS \_L Register

## 14.1.4.2.138.1

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_START \_ADDRESS\_L Register (Offset = 870h) [reset = 0h]

The FW Region 3 Start Address Low Register defines the start address bits 31 to 0 for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 3 firewall.

Return to Summary Table

Table 14-2925. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0870h         |

Figure 14-1454. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_START \_ADDRESS\_L Name Register

Table 14-2926. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_START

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

## \_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.139

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_START\_ADDRESS \_H Register

## 14.1.4.2.139.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_START \_ADDRESS\_H Register (Offset = 874h) [reset = 0h]

The FW Region 3 Start Address High Register defines the start address bits 47 to 32 for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 3 firewall.

Return to Summary Table

Table 14-2927. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0874h         |

Figure 14-1455. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_START \_ADDRESS\_H Name Register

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

## Table 14-2928.

## CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_START \_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                  |
|-------|-----------------|--------|---------|------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. |

## 14.1.4.2.140

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_END\_ADDRESS\_L Register

## 14.1.4.2.140.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_END\_A DDRESS\_L Register (Offset = 878h) [reset = FFFh]

The FW Region 3 End Address Low Register defines the end address bits 31 to 0 to include for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 3 firewall.

Return to Summary Table

Table 14-2929. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 0878h         |

Figure 14-1456. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_END\_A DDRESS\_L Name Register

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

Table 14-2930. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_END\_A DDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.141

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_END\_ADDRESS\_H Register

## 14.1.4.2.141.1

CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_END\_A DDRESS\_H Register (Offset = 87Ch) [reset = 0h]

The FW Region 3 End Address High Register defines the end address bits 47 to 32 to include for the target br\_SCRP\_32b\_dmsc\_hsm\_to\_scrp\_hsm\_clk2\_l0 region 3 firewall.

Return to Summary Table

Table 14-2931. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4501 087Ch         |

Figure 14-1457. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_END\_A DDRESS\_H Name Register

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

## Table 14-2932. CBASS\_CENTRAL\_FW\_BR\_SCRP\_32B\_DMSC\_HSM\_TO\_SCRP\_HSM\_CLK2\_L0\_FW\_REGION\_3\_END\_A

## DDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |

Table 14-2933. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 4000h         |

Figure 14-1458. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_CONTROL Name Register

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
| 8Ah      | 8Ah      | 8Ah      | 8Ah      | 8Ah     | 8Ah     | 8Ah     | 8Ah     |
| 7        | 6        | 5        | 4        | 3       | 2       | 1       | 0       |
| RESERVED | DEF      | CH_MODE  | LOCK     | ENABLE  | ENABLE  | ENABLE  | ENABLE  |
| NONE     | R        | R/W      | R/W1TS   | R/W     | R/W     | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h      | 0h      | 0h      |

Table 14-2934. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_CONTROL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------|
| 31:28 | RESERVED | NONE   | 0h      | Reserved                                                                                                                            |
| 27:26 | NOPRIV   | R/W    | 0h      | Clear output priv attribute. If each bit is set then the outgoing priv bit is cleared. Reset Source: domain_default_rst_mod_g_rst_n |
| 25:24 | PRIV     | R/W    | 0h      | Set outgoing priv attribute. If each bit is set then the outgoing priv bit is set. Reset Source: domain_default_rst_mod_g_rst_n     |
| 23:22 | RESERVED | NONE   | 0h      | Reserved                                                                                                                            |
| 21    | PASS     | R/W    | 0h      | No privID replacement, pass through value. Reset Source: domain_default_rst_mod_g_rst_n                                             |
| 20    | NONSEC   | R/W    | 0h      | Make outgoing non-secure. Reset Source: domain_default_rst_mod_g_rst_n                                                              |

<!-- image -->

14.1.4.2.142 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_CONTROL Register

## 14.1.4.2.142.1 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_CONTROL Register (Offset = 0h) [reset = 8A00h]

The ISC Region 0 Control Register defines the control fields for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp0 region 0 ISC.

Return to Summary Table

<!-- image -->

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_CONTROL Register Field

## Table 14-2934. Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 19:16 | SEC      | R/W    | 0h      | Make outgoing secure. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                          |
| 15:8  | PRIV_ID  | R/W    | 8Ah     | Priv ID. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                               |
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                            |
| 6     | DEF      | R      | 0h      | Default region indication. The default region is used when all other regions do not match. Reset Source: domain_default_rst_mod_g_rst_n                             |
| 5     | CH_MODE  | R/W    | 0h      | Enable channel mode to match region to a chanid value. Otherwise use address mode to match region to an address range. Reset Source: domain_default_rst_mod_g_rst_n |
| 4     | LOCK     | R/W1TS | 0h      | Lock region. Once set the region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                            |
| 3:0   | ENABLE   | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                 |

Table 14-2935. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 4010h         |

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_START\_ADDRESS\_L

Figure 14-1459. Name Register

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

Table 14-2936. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                                                                   |
|-------|-------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 11:0  | START_ADDRESS_LSB | R/W    | 0h      | Start address bits 11 to 0 must be 0 as address must be 4KB aligned in address mode. Can also be channel number in channel mode. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.4.2.143 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_START\_ADDRESS\_L Register

## 14.1.4.2.143.1

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_START\_ADDRESS\_L Register (Offset = 10h) [reset = 0h]

The ISC Region 0 Start Address Low Register defines the start address bits 31 to 0 for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp0 region 0 ISC.

Return to Summary Table

<!-- image -->

14.1.4.2.144 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_START\_ADDRESS\_H Register

## 14.1.4.2.144.1

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_START\_ADDRESS\_H Register (Offset = 14h) [reset = 0h]

The ISC Region 0 Start Address High Register defines the start address bits 47 to 32 for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp0 region 0 ISC.

Return to Summary Table

Table 14-2937. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 4014h         |

## Figure 14-1460. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_START\_ADDRESS\_H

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

## Table 14-2938. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-2939. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 4018h         |

Figure 14-1461. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_END\_ADDRESS\_L Name Register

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

Table 14-2940. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                            |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Reset Source: domain_default_rst_mod_g_rst_n                        |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to Fs as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.4.2.145 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_END\_ADDRESS\_L Register

## 14.1.4.2.145.1

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_END\_ADDRESS\_L Register (Offset = 18h) [reset = FFFh]

The ISC Region 0 End Address Low Register defines the end included address bits 31 to 0 for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp0 region 0 ISC.

Return to Summary Table www.ti.com

<!-- image -->

14.1.4.2.146 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_END\_ADDRESS\_H Register

## 14.1.4.2.146.1

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_END\_ADDRESS\_H Register (Offset = 1Ch) [reset = 0h]

The ISC Region 0 End Address High Register defines the end address bits 47 to 32 for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp0 region 0 ISC.

Return to Summary Table

Table 14-2941. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 401Ch         |

## Figure 14-1462. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_END\_ADDRESS\_H Name Register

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

Table 14-2942. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_0\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                  |
|-------|---------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                     |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32.                   |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-2943. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 4020h         |

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_DEF\_CONTROL Name

Figure 14-1463. Register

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
| 8Ah      | 8Ah      | 8Ah      | 8Ah      | 8Ah     | 8Ah     | 8Ah     | 8Ah     |
| 7        | 6        | 5        | 4        | 3       | 2       | 1       | 0       |
| RESERVED | DEF      | CH_MODE  | LOCK     | ENABLE  | ENABLE  | ENABLE  | ENABLE  |
| NONE     | R        | R        | R/W1TS   | R       | R       | R       | R       |
| 0h       | 1h       | 0h       | 0h       | Ah      | Ah      | Ah      | Ah      |

## Table 14-2944. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_DEF\_CONTROL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                      |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:28 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                         |
| 27:26 | NOPRIV   | R/W    | 0h      | Clear output priv attribute. If each bit is set then the outgoing priv bit is cleared, else the bit is unchanged. Do not set both priv and nopriv for the same bit. Reset Source: domain_default_rst_mod_g_rst_n |
| 25:24 | PRIV     | R/W    | 0h      | Set outgoing priv attribute. If each bit is set then the outgoing priv bit is set, else the bit is unchanged. Do not set both priv and nopriv for the same bit. Reset Source: domain_default_rst_mod_g_rst_n     |
| 23:22 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                         |
| 21    | PASS     | R/W    | 0h      | No privID replacement. A value of 1 will pass through privid value. A value of 0 will replace privid with priv_id field value. Reset Source: domain_default_rst_mod_g_rst_n                                      |

<!-- image -->

14.1.4.2.147 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_DEF\_CONTROL Register

## 14.1.4.2.147.1

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_DEF\_CONTROL Register (Offset = 20h) [reset = 8A4Ah]

The ISC Default Region Control Register defines the control fields for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp0 region 1 ISC.

Return to Summary Table

<!-- image -->

## Table 14-2944.

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_ISC\_REGION\_DEF\_CONTROL Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 20    | NONSEC   | R/W    | 0h      | Make outgoing non-secure. A value of 1 forces secure clear, others do nothing. Do not set both sec and nonsec. Reset Source: domain_default_rst_mod_g_rst_n         |
| 19:16 | SEC      | R/W    | 0h      | Make outgoing secure. A value of 0xA forces secure set, others do nothing. Do not set both sec and nonsec. Reset Source: domain_default_rst_mod_g_rst_n             |
| 15:8  | PRIV_ID  | R/W    | 8Ah     | Priv ID value to use if pass is 0. Reset Source: domain_default_rst_mod_g_rst_n                                                                                     |
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                            |
| 6     | DEF      | R      | 1h      | Default region indication. The default region is used when all other regions do not match. Reset Source: domain_default_rst_mod_g_rst_n                             |
| 5     | CH_MODE  | R      | 0h      | Enable channel mode to match region to a chanid value. Otherwise use address mode to match region to an address range. Reset Source: domain_default_rst_mod_g_rst_n |
| 4     | LOCK     | R/W1TS | 0h      | Lock region. Once set, the region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 3:0   | ENABLE   | R      | Ah      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                 |

Table 14-2945. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 4400h         |

Figure 14-1464. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_CONTROL Name Register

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
| 8Ah      | 8Ah      | 8Ah      | 8Ah      | 8Ah     | 8Ah     | 8Ah     | 8Ah     |
| 7        | 6        | 5        | 4        | 3       | 2       | 1       | 0       |
| RESERVED | DEF      | CH_MODE  | LOCK     | ENABLE  | ENABLE  | ENABLE  | ENABLE  |
| NONE     | R        | R/W      | R/W1TS   | R/W     | R/W     | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h      | 0h      | 0h      |

Table 14-2946. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_CONTROL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------|
| 31:28 | RESERVED | NONE   | 0h      | Reserved                                                                                                                            |
| 27:26 | NOPRIV   | R/W    | 0h      | Clear output priv attribute. If each bit is set then the outgoing priv bit is cleared. Reset Source: domain_default_rst_mod_g_rst_n |
| 25:24 | PRIV     | R/W    | 0h      | Set outgoing priv attribute. If each bit is set then the outgoing priv bit is set. Reset Source: domain_default_rst_mod_g_rst_n     |
| 23:22 | RESERVED | NONE   | 0h      | Reserved                                                                                                                            |
| 21    | PASS     | R/W    | 0h      | No privID replacement, pass through value. Reset Source: domain_default_rst_mod_g_rst_n                                             |
| 20    | NONSEC   | R/W    | 0h      | Make outgoing non-secure. Reset Source: domain_default_rst_mod_g_rst_n                                                              |

<!-- image -->

14.1.4.2.148 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_CONTROL Register

## 14.1.4.2.148.1 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_CONTROL Register (Offset = 400h) [reset = 8A00h]

The ISC Region 0 Control Register defines the control fields for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp1 region 0 ISC.

Return to Summary Table

<!-- image -->

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_CONTROL Register Field

## Table 14-2946. Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 19:16 | SEC      | R/W    | 0h      | Make outgoing secure. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                          |
| 15:8  | PRIV_ID  | R/W    | 8Ah     | Priv ID. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                               |
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                            |
| 6     | DEF      | R      | 0h      | Default region indication. The default region is used when all other regions do not match. Reset Source: domain_default_rst_mod_g_rst_n                             |
| 5     | CH_MODE  | R/W    | 0h      | Enable channel mode to match region to a chanid value. Otherwise use address mode to match region to an address range. Reset Source: domain_default_rst_mod_g_rst_n |
| 4     | LOCK     | R/W1TS | 0h      | Lock region. Once set the region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                            |
| 3:0   | ENABLE   | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                 |

Table 14-2947. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 4410h         |

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_START\_ADDRESS\_L

Figure 14-1465. Name Register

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

Table 14-2948. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                                                                   |
|-------|-------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 11:0  | START_ADDRESS_LSB | R/W    | 0h      | Start address bits 11 to 0 must be 0 as address must be 4KB aligned in address mode. Can also be channel number in channel mode. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.4.2.149 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_START\_ADDRESS\_L Register

## 14.1.4.2.149.1

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_START\_ADDRESS\_L Register (Offset = 410h) [reset = 0h]

The ISC Region 0 Start Address Low Register defines the start address bits 31 to 0 for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp1 region 0 ISC.

Return to Summary Table

<!-- image -->

14.1.4.2.150 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_START\_ADDRESS\_H Register

## 14.1.4.2.150.1

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_START\_ADDRESS\_H Register (Offset = 414h) [reset = 0h]

The ISC Region 0 Start Address High Register defines the start address bits 47 to 32 for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp1 region 0 ISC.

Return to Summary Table

Table 14-2949. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 4414h         |

## Figure 14-1466.

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_START\_ADDRESS\_H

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

## Table 14-2950. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-2951. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 4418h         |

Figure 14-1467. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_END\_ADDRESS\_L Name Register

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

Table 14-2952. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                            |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Reset Source: domain_default_rst_mod_g_rst_n                        |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to Fs as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.4.2.151 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_END\_ADDRESS\_L Register

## 14.1.4.2.151.1

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_END\_ADDRESS\_L Register (Offset = 418h) [reset = FFFh]

The ISC Region 0 End Address Low Register defines the end included address bits 31 to 0 for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp1 region 0 ISC.

Return to Summary Table www.ti.com

<!-- image -->

14.1.4.2.152 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_END\_ADDRESS\_H Register

## 14.1.4.2.152.1

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_END\_ADDRESS\_H Register (Offset = 41Ch) [reset = 0h]

The ISC Region 0 End Address High Register defines the end address bits 47 to 32 for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp1 region 0 ISC.

Return to Summary Table

Table 14-2953. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 441Ch         |

## Figure 14-1468.

CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_END\_ADDRESS\_H Name

Register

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

## Table 14-2954. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_0\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                  |
|-------|---------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                     |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32.                   |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-2955. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 4580 4420h         |

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_DEF\_CONTROL Name

Figure 14-1469. Register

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
| 8Ah      | 8Ah      | 8Ah      | 8Ah      | 8Ah     | 8Ah     | 8Ah     | 8Ah     |
| 7        | 6        | 5        | 4        | 3       | 2       | 1       | 0       |
| RESERVED | DEF      | CH_MODE  | LOCK     | ENABLE  | ENABLE  | ENABLE  | ENABLE  |
| NONE     | R        | R        | R/W1TS   | R       | R       | R       | R       |
| 0h       | 1h       | 0h       | 0h       | Ah      | Ah      | Ah      | Ah      |

## Table 14-2956. CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_DEF\_CONTROL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                      |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:28 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                         |
| 27:26 | NOPRIV   | R/W    | 0h      | Clear output priv attribute. If each bit is set then the outgoing priv bit is cleared, else the bit is unchanged. Do not set both priv and nopriv for the same bit. Reset Source: domain_default_rst_mod_g_rst_n |
| 25:24 | PRIV     | R/W    | 0h      | Set outgoing priv attribute. If each bit is set then the outgoing priv bit is set, else the bit is unchanged. Do not set both priv and nopriv for the same bit. Reset Source: domain_default_rst_mod_g_rst_n     |
| 23:22 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                         |
| 21    | PASS     | R/W    | 0h      | No privID replacement. A value of 1 will pass through privid value. A value of 0 will replace privid with priv_id field value. Reset Source: domain_default_rst_mod_g_rst_n                                      |

<!-- image -->

14.1.4.2.153 CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_DEF\_CONTROL Register

## 14.1.4.2.153.1

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_DEF\_CONTROL Register (Offset = 420h) [reset = 8A4Ah]

The ISC Default Region Control Register defines the control fields for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp1 region 1 ISC.

Return to Summary Table

<!-- image -->

## Table 14-2956.

## CBASS\_CENTRAL\_ISC\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_ISC\_REGION\_DEF\_CONTROL Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 20    | NONSEC   | R/W    | 0h      | Make outgoing non-secure. A value of 1 forces secure clear, others do nothing. Do not set both sec and nonsec. Reset Source: domain_default_rst_mod_g_rst_n         |
| 19:16 | SEC      | R/W    | 0h      | Make outgoing secure. A value of 0xA forces secure set, others do nothing. Do not set both sec and nonsec. Reset Source: domain_default_rst_mod_g_rst_n             |
| 15:8  | PRIV_ID  | R/W    | 8Ah     | Priv ID value to use if pass is 0. Reset Source: domain_default_rst_mod_g_rst_n                                                                                     |
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                            |
| 6     | DEF      | R      | 1h      | Default region indication. The default region is used when all other regions do not match. Reset Source: domain_default_rst_mod_g_rst_n                             |
| 5     | CH_MODE  | R      | 0h      | Enable channel mode to match region to a chanid value. Otherwise use address mode to match region to an address range. Reset Source: domain_default_rst_mod_g_rst_n |
| 4     | LOCK     | R/W1TS | 0h      | Lock region. Once set, the region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 3:0   | ENABLE   | R      | Ah      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                 |

## 14.1.4.2.154 CBASS\_CENTRAL\_GLB\_PID Register

## 14.1.4.2.154.1 CBASS\_CENTRAL\_GLB\_PID Register (Offset = 0h) [reset = 66000102h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-2957. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 4000h         |

## Figure 14-1470. CBASS\_CENTRAL\_GLB\_PID Name Register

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

## Table 14-2958. CBASS\_CENTRAL\_GLB\_PID Register Field Descriptions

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

[www.ti.com](https://www.ti.com/)

## 14.1.4.2.155 CBASS\_CENTRAL\_GLB\_DESTINATION\_ID Register

## 14.1.4.2.155.1 CBASS\_CENTRAL\_GLB\_DESTINATION\_ID Register (Offset = 4h) [reset = 0h]

The Destination ID Register defines the destination ID value for error messages.

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 4004h         |

## Table 14-2959. Instance Table

## Figure 14-1471. CBASS\_CENTRAL\_GLB\_DESTINATION\_ID Name Register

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

## Table 14-2960. CBASS\_CENTRAL\_GLB\_DESTINATION\_ID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                      |
|-------|----------|--------|---------|------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                         |
| 7:0   | DEST_ID  | R/W    | 0h      | The destination ID. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.156 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_CONTROL Register

## 14.1.4.2.156.1 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_CONTROL Register (Offset = 20h) [reset = 0h]

The Exception Logging Control Register controls the exception logging.

Return to Summary Table

Table 14-2961. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 4020h         |

## Figure 14-1472. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_CONTROL Name Register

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

## Table 14-2962. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_CONTROL Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                     |
|-------|--------------|--------|---------|---------------------------------------------------------------------------------|
| 31:2  | RESERVED     | NONE   | 0h      | Reserved                                                                        |
| 1     | DISABLE_PEND | R/W    | 0h      | Disables logging pending when set. Reset Source: domain_default_rst_mod_g_rst_n |
| 0     | DISABLE_F    | R/W    | 0h      | Disables logging when set. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

<!-- image -->

## 14.1.4.2.157 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Register

## 14.1.4.2.157.1 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Register (Offset = 24h) [reset = 0h]

The Exception Logging Header 0 Register contains the first word of the header.

Return to Summary Table

Table 14-2963. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 4024h         |

## Figure 14-1473. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Name Register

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

## Table 14-2964. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                  |
|-------|---------|--------|---------|--------------------------------------------------------------|
| 31:24 | TYPE_F  | R      | 0h      | Type. Reset Source: domain_default_rst_mod_g_rst_n           |
| 23:8  | SRC_ID  | R      | 0h      | Source ID. Reset Source: domain_default_rst_mod_g_rst_n      |
| 7:0   | DEST_ID | R      | 0h      | Destination ID. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.158 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Register

## 14.1.4.2.158.1 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Register (Offset = 28h) [reset = 0h]

The Exception Logging Header 1 Register contains the second word of the header.

Return to Summary Table

Table 14-2965. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 4028h         |

## Figure 14-1474. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Name Register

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

## Table 14-2966. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                         |
|-------|----------|--------|---------|-----------------------------------------------------|
| 31:24 | GROUP    | R      | 0h      | Group. Reset Source: domain_default_rst_mod_g_rst_n |
| 23:16 | CODE     | R      | 0h      | Code. Reset Source: domain_default_rst_mod_g_rst_n  |
| 15:0  | RESERVED | NONE   | 0h      | Reserved                                            |

<!-- image -->

<!-- image -->

## 14.1.4.2.159 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA0 Register

## 14.1.4.2.159.1 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA0 Register (Offset = 2Ch) [reset = 0h]

The Exception Logging Data 0 Register contains the first word of the data.

Return to Summary Table

Table 14-2967. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 402Ch         |

## Figure 14-1475. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA0 Name Register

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

## Table 14-2968. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                         |
|-------|---------|--------|---------|---------------------------------------------------------------------|
| 31:0  | ADDR_L  | R      | 0h      | Address lower 32 bits. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.160 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA1 Register

## 14.1.4.2.160.1 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA1 Register (Offset = 30h) [reset = 0h]

The Exception Logging Data 1 Register contains the second word of the data.

Return to Summary Table

Table 14-2969. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 4030h         |

## Figure 14-1476. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA1 Name Register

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

## Table 14-2970. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                  |
|-------|----------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                     |
| 15:0  | ADDR_H   | R      | 0h      | Address upper 16 bits.                       |
|       |          |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.4.2.161 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register

## 14.1.4.2.161.1 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register (Offset = 34h) [reset = 0h]

The Exception Logging Data 2 Register contains the third word of the data.

Return to Summary Table

Table 14-2971. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 4034h         |

Figure 14-1477. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA2 Name Register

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

## Table 14-2972. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions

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

## Table 14-2972. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                           |
|-------|---------|--------|---------|-------------------------------------------------------|
| 7:0   | PRIV_ID | R      | 0h      | Priv ID. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

## 14.1.4.2.162 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA3 Register

## 14.1.4.2.162.1 CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA3 Register (Offset = 38h) [reset = 0h]

The Exception Logging Data 3 Register contains the fourth word of the data.

Return to Summary Table

Table 14-2973. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 4038h         |

## Figure 14-1478. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA3 Name Register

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
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| BYTECNT  | BYTECNT  | BYTECNT  | BYTECNT  | BYTECNT  | BYTECNT  | BYTECNT  | BYTECNT  |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-2974. CBASS\_CENTRAL\_GLB\_EXCEPTION\_LOGGING\_DATA3 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                  |
|-------|----------|--------|---------|----------------------------------------------|
| 31:10 | RESERVED | NONE   | 0h      | Reserved                                     |
| 9:0   | BYTECNT  | R      | 0h      | Byte count.                                  |
|       |          |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.163 CBASS\_CENTRAL\_GLB\_EXCEPTION\_PEND\_SET Register

## 14.1.4.2.163.1 CBASS\_CENTRAL\_GLB\_EXCEPTION\_PEND\_SET Register (Offset = 40h) [reset = 0h]

The Exception Logging Pending Set Register allows to set the pend signal.

Return to Summary Table

Table 14-2975. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 4040h         |

Figure 14-1479. CBASS\_CENTRAL\_GLB\_EXCEPTION\_PEND\_SET Name Register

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

## Table 14-2976. CBASS\_CENTRAL\_GLB\_EXCEPTION\_PEND\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                 |
|-------|----------|--------|---------|---------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                    |
| 0     | PEND_SET | R/W1TS | 0h      | Write a 1 to set the exception pend signal. |

<!-- image -->

<!-- image -->

## 14.1.4.2.164 CBASS\_CENTRAL\_GLB\_EXCEPTION\_PEND\_CLEAR Register

## 14.1.4.2.164.1 CBASS\_CENTRAL\_GLB\_EXCEPTION\_PEND\_CLEAR Register (Offset = 44h) [reset = 0h]

The Exception Logging Pending Clear Register allows to clear the pend signal.

Return to Summary Table

## Table 14-2977. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45B0 4044h         |

Figure 14-1480. CBASS\_CENTRAL\_GLB\_EXCEPTION\_PEND\_CLEAR Name Register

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

## Table 14-2978. CBASS\_CENTRAL\_GLB\_EXCEPTION\_PEND\_CLEAR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                   |
| 0     | PEND_CLR | R/W1TC | 0h      | Write a 1 to clear the exception pend signal. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.4.2.165 CBASS\_CENTRAL\_QOS\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_MAP0 Register

## 14.1.4.2.165.1 CBASS\_CENTRAL\_QOS\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_MAP0 Register (Offset = 100h) [reset = 7000h]

The Map Register defines the fields for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp0 per channel.

Return to Summary Table

Table 14-2979. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45D0 4100h         |

## Figure 14-1481. CBASS\_CENTRAL\_QOS\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_MAP0 Name Register

| 31       | 30            | 29               | 28            | 27       | 26               | 25       | 24            |
|----------|---------------|------------------|---------------|----------|------------------|----------|---------------|
| RESERVED | RESERVED      | RESERVED         | RESERVED      | RESERVED | RESERVED         | RESERVED | RESERVED      |
| 22       | 22            | 22               | 22            | 22       | 22               | 22       | 22            |
| 21       | 21            | 21               | 21            | 21       | 21               | 21       | 21            |
| 20       | 19            | 23 18 15         | 17            | 16       | RESERVED NONE 0h | 14       | 13            |
| 12       | 12            | 12               | 12            | 12       | 12               | 12       | 12            |
| 11       | 11            | 11               | 11            | 11       | 11               | 11       | 11            |
| 10       | 10            | 10               | 10            | 10       | 10               | 10       | 10            |
| 9        | 8             | RESERVED NONE 0h | EPRIORITY     | R/W      | 7h               | 6        | ASEL R/W 0h 5 |
| 4        | 3             | 3                | 3             | 2        | 2                | 2        | 2             |
| 1        | 0             | 0                | 0             | ORDERID  | ORDERID          | ORDERID  | ORDERID       |
| RSVD     | RESERVED NONE | RESERVED NONE    | RESERVED NONE | 0h       | 0h               | 0h       | 0h            |
| 0h       | 0h            |                  |               |          |                  |          |               |

Table 14-2980. CBASS\_CENTRAL\_QOS\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_MAP0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:15 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 14:12 | EPRIORITY | R/W    | 7h      | epriority signal for channel N. This is the strict priority arbitration priority at the destination Reset Source: domain_default_rst_mod_g_rst_n                                                                                                                                                                                                                                                                                                                                       |
| 11:8  | ASEL      | R/W    | 0h      | Only used for PCIe, and cache coherency with A53 ACP. So traffic to MSRAM or DDR with asel set to below values will be routed via A53 cache controller. ASEL=0 &#124; normal ASEL=1 &#124; PCIe address space for the entire address ASEL=14 &#124; W &#124; cause L2 cache allocation: for cache warming feature ASEL=14 &#124; R &#124; does not cause L2 cache allocation ASEL=15 &#124; R/W &#124; does not cause L2 cache allocation Reset Source: domain_default_rst_mod_g_rst_n |
| 7:4   | ORDERID   | R/W    | 0h      | orderid signal for channel N. Selects to route for load balancing (0-7 uses one route, 8-15 another). Also used by DDR4/LPDDR4 re-ordering to maximize throughput. Order of transactions is only guaranteed with the same orderid Reset Source: domain_default_rst_mod_g_rst_n                                                                                                                                                                                                         |

<!-- image -->

<!-- image -->

## Table 14-2980. CBASS\_CENTRAL\_QOS\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP0\_MAP0 Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
|     3 | RESERVED | NONE   | 0h      | Reserved      |

## 14.1.4.2.166 CBASS\_CENTRAL\_QOS\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_MAP0 Register

## 14.1.4.2.166.1 CBASS\_CENTRAL\_QOS\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_MAP0 Register (Offset = 500h) [reset = 7000h]

The Map Register defines the fields for the initiator Iicss\_m\_main\_0.pr1\_mst\_vbusp1 per channel.

Return to Summary Table

Table 14-2981. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_CENTRAL2  | 45D0 4500h         |

## Figure 14-1482. CBASS\_CENTRAL\_QOS\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_MAP0 Name Register

| 31       | 30            | 29               | 28            | 27       | 26               | 25       | 24            |
|----------|---------------|------------------|---------------|----------|------------------|----------|---------------|
| RESERVED | RESERVED      | RESERVED         | RESERVED      | RESERVED | RESERVED         | RESERVED | RESERVED      |
| 22       | 22            | 22               | 22            | 22       | 22               | 22       | 22            |
| 21       | 21            | 21               | 21            | 21       | 21               | 21       | 21            |
| 20       | 19            | 23 18 15         | 17            | 16       | RESERVED NONE 0h | 14       | 13            |
| 12       | 12            | 12               | 12            | 12       | 12               | 12       | 12            |
| 11       | 11            | 11               | 11            | 11       | 11               | 11       | 11            |
| 10       | 10            | 10               | 10            | 10       | 10               | 10       | 10            |
| 9        | 8             | RESERVED NONE 0h | EPRIORITY     | R/W      | 7h               | 6        | ASEL R/W 0h 5 |
| 4        | 3             | 3                | 3             | 2        | 2                | 2        | 2             |
| 1        | 0             | 0                | 0             | ORDERID  | ORDERID          | ORDERID  | ORDERID       |
| RSVD     | RESERVED NONE | RESERVED NONE    | RESERVED NONE | 0h       | 0h               | 0h       | 0h            |
| 0h       | 0h            |                  |               |          |                  |          |               |

Table 14-2982. CBASS\_CENTRAL\_QOS\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_MAP0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:15 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 14:12 | EPRIORITY | R/W    | 7h      | epriority signal for channel N. This is the strict priority arbitration priority at the destination Reset Source: domain_default_rst_mod_g_rst_n                                                                                                                                                                                                                                                                                                                                       |
| 11:8  | ASEL      | R/W    | 0h      | Only used for PCIe, and cache coherency with A53 ACP. So traffic to MSRAM or DDR with asel set to below values will be routed via A53 cache controller. ASEL=0 &#124; normal ASEL=1 &#124; PCIe address space for the entire address ASEL=14 &#124; W &#124; cause L2 cache allocation: for cache warming feature ASEL=14 &#124; R &#124; does not cause L2 cache allocation ASEL=15 &#124; R/W &#124; does not cause L2 cache allocation Reset Source: domain_default_rst_mod_g_rst_n |
| 7:4   | ORDERID   | R/W    | 0h      | orderid signal for channel N. Selects to route for load balancing (0-7 uses one route, 8-15 another). Also used by DDR4/LPDDR4 re-ordering to maximize throughput. Order of transactions is only guaranteed with the same orderid Reset Source: domain_default_rst_mod_g_rst_n                                                                                                                                                                                                         |

<!-- image -->

<!-- image -->

## Table 14-2982. CBASS\_CENTRAL\_QOS\_IICSS\_M\_MAIN\_0\_PR1\_MST\_VBUSP1\_MAP0 Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
|     3 | RESERVED | NONE   | 0h      | Reserved      |