<!-- image -->

14.3.1.3.2.23 A53\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_MAX Register

## 14.3.1.3.2.23.1 A53\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_MAX Register (Offset = 43Ch) [reset = 0h]

Write Transaction Statistics - Max Observed Outstanding Write Transactions

Return to Summary Table

Table 14-8990. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| A53_WS_BW_LIMITER1 | 3040 243Ch         |

## Figure 14-4457. A53\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_MAX Name Register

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

## Table 14-8991. A53\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_MAX Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                       |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                          |
| 15:0  | VAL      | R      | 0h      | The maximum outstanding write transactions at any point in time, regardless of the programmed limit Reset Source: rst_mod_g_rst_n |

## 14.3.2 M4FSS Registers

14.3.2.1 M4FSS\_DRAM\_0

M4FSS\_DRAM\_0 14.3.2.1.1 M4FSS\_DRAM\_0 Summaries

M4FSS\_DRAM\_0 Summaries

## Table 14-8992. M4FSS\_DRAM\_0\_DRAM Registers, Base Address=0504 0000h, Length=65536

| Offset   |   Length | Register Name               | MCU_M4FSS0_DRAM_0 Physical Address   |
|----------|----------|-----------------------------|--------------------------------------|
| 0h       |       32 | M4FSS_DRAM_0_DRAM_RAM_REG_J | 0504 0000h + formula                 |

14.3.2.1.2 M4FSS\_DRAM\_0 Registers

M4FSS\_DRAM\_0 Registers www.ti.com

<!-- image -->

<!-- image -->

## 14.3.2.1.2.1 M4FSS\_DRAM\_0\_DRAM\_RAM\_REG\_j Register

## 14.3.2.1.2.1.1 M4FSS\_DRAM\_0\_DRAM\_RAM\_REG\_j Register (Offset = 0h) [reset = 0h]

The RAM memory words provide memory mapped random access data storage.

Return to Summary Table

Table 14-8993. Instance Table

| Instance Name     | Physical Address     |
|-------------------|----------------------|
| MCU_M4FSS0_DRAM_0 | 0504 0000h + formula |

## Figure 14-4458. M4FSS\_DRAM\_0\_DRAM\_RAM\_REG\_j Name Register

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

## Table 14-8994. M4FSS\_DRAM\_0\_DRAM\_RAM\_REG\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                       |
|-------|---------|--------|---------|---------------------------------------------------|
| 31:24 | BYTE3   | R/W    | 0h      | This is the MS byte Reset Source: rst_mod_g_rst_n |
| 23:16 | BYTE2   | R/W    | 0h      | This is the UM byte Reset Source: rst_mod_g_rst_n |
| 15:8  | BYTE1   | R/W    | 0h      | This is the LM byte Reset Source: rst_mod_g_rst_n |
| 7:0   | BYTE0   | R/W    | 0h      | This is the LS byte Reset Source: rst_mod_g_rst_n |

14.3.2.2 M4FSS\_IRAM\_0

M4FSS\_IRAM\_0 14.3.2.2.1 M4FSS\_IRAM\_0 Summaries

M4FSS\_IRAM\_0 Summaries

Table 14-8995. M4FSS\_IRAM\_0\_IRAM Registers, Base Address=0500 0000h, Length=262144

| Offset   |   Length | Register Name               | MCU_M4FSS0_IRAM_0 Physical Address   |
|----------|----------|-----------------------------|--------------------------------------|
| 0h       |       32 | M4FSS_IRAM_0_IRAM_RAM_REG_J | 0500 0000h + formula                 |

14.3.2.2.2 M4FSS\_IRAM\_0 Registers

M4FSS\_IRAM\_0 Registers www.ti.com

<!-- image -->

<!-- image -->

## 14.3.2.2.2.1 M4FSS\_IRAM\_0\_IRAM\_RAM\_REG\_j Register

## 14.3.2.2.2.1.1 M4FSS\_IRAM\_0\_IRAM\_RAM\_REG\_j Register (Offset = 0h) [reset = 0h]

The RAM memory words provide memory mapped random access data storage.

Return to Summary Table

## Table 14-8996. Instance Table

| Instance Name     | Physical Address     |
|-------------------|----------------------|
| MCU_M4FSS0_IRAM_0 | 0500 0000h + formula |

## Figure 14-4459. M4FSS\_IRAM\_0\_IRAM\_RAM\_REG\_j Name Register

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

## Table 14-8997. M4FSS\_IRAM\_0\_IRAM\_RAM\_REG\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                   |
|-------|---------|--------|---------|-----------------------------------------------|
| 31:24 | BYTE3   | R/W    | 0h      | This is the MS byte Reset Source: mod_g_rst_n |
| 23:16 | BYTE2   | R/W    | 0h      | This is the UM byte Reset Source: mod_g_rst_n |
| 15:8  | BYTE1   | R/W    | 0h      | This is the LM byte Reset Source: mod_g_rst_n |
| 7:0   | BYTE0   | R/W    | 0h      | This is the LS byte Reset Source: mod_g_rst_n |

## 14.3.2.3 M4FSS\_RAT\_0

M4FSS\_RAT\_0 14.3.2.3.1 M4FSS\_RAT\_0 Summaries

## M4FSS\_RAT\_0 Summaries

Table 14-8998. RAT Registers, Base Address=05FF 0000h, Length=4096

| Offset   |   Length | Register Name                 | MCU_M4FSS0_RAT_0 Physical Address   |
|----------|----------|-------------------------------|-------------------------------------|
| 0h       |       32 | RAT_PID                       | 05FF 0000h                          |
| 4h       |       32 | RAT_CONFIG                    | 05FF 0004h                          |
| 804h     |       32 | RAT_DESTINATION_ID            | 05FF 0804h                          |
| 820h     |       32 | RAT_EXCEPTION_LOGGING_CONTROL | 05FF 0820h                          |
| 824h     |       32 | RAT_EXCEPTION_LOGGING_HEADER0 | 05FF 0824h                          |
| 828h     |       32 | RAT_EXCEPTION_LOGGING_HEADER1 | 05FF 0828h                          |
| 82Ch     |       32 | RAT_EXCEPTION_LOGGING_DATA0   | 05FF 082Ch                          |
| 830h     |       32 | RAT_EXCEPTION_LOGGING_DATA1   | 05FF 0830h                          |
| 834h     |       32 | RAT_EXCEPTION_LOGGING_DATA2   | 05FF 0834h                          |
| 838h     |       32 | RAT_EXCEPTION_LOGGING_DATA3   | 05FF 0838h                          |
| 840h     |       32 | RAT_EXCEPTION_PEND_SET        | 05FF 0840h                          |
| 844h     |       32 | RAT_EXCEPTION_PEND_CLEAR      | 05FF 0844h                          |
| 848h     |       32 | RAT_EXCEPTION_ENABLE_SET      | 05FF 0848h                          |
| 84Ch     |       32 | RAT_EXCEPTION_ENABLE_CLEAR    | 05FF 084Ch                          |
| 850h     |       32 | RAT_EOI_REG                   | 05FF 0850h                          |
| 0h       |       32 | RAT_REGION_CTRL_J             | 05FF 0000h + formula                |
| 4h       |       32 | RAT_REGION_BASE_J             | 05FF 0004h + formula                |
| 8h       |       32 | RAT_REGION_TRANS_L_J          | 05FF 0008h + formula                |
| Ch       |       32 | RAT_REGION_TRANS_U_J          | 05FF 000Ch + formula                |

14.3.2.3.2 M4FSS\_RAT\_0 Registers

M4FSS\_RAT\_0 Registers www.ti.com

<!-- image -->

<!-- image -->

## 14.3.2.3.2.1 RAT\_PID Register

## 14.3.2.3.2.1.1 RAT\_PID Register (Offset = 0h) [reset = 66804100h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

## Table 14-8999. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0000h         |

## Figure 14-4460. RAT\_PID Name Register

| 31     | 30     | 29    | 28    | 27    | 26    | 25    | 24    |
|--------|--------|-------|-------|-------|-------|-------|-------|
| SCHEME | SCHEME | BU    | BU    | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 1h     | 1h     | 2h    | 2h    | 680h  | 680h  | 680h  | 680h  |
| 23     | 22     | 21    | 20    | 19    | 18    | 17    | 16    |
| FUNC   | FUNC   | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 680h   | 680h   | 680h  | 680h  | 680h  | 680h  | 680h  | 680h  |
| 15     | 14     | 13    | 12    | 11    | 10    | 9     | 8     |
|        |        | RTL   |       |       |       | MAJOR |       |
|        |        | R     |       |       |       | R     |       |
|        |        | 8h    |       |       |       | 1h    |       |
| 7      | 6      | 5     | 4     | 3     | 2     | 1     | 0     |
| CUSTOM | CUSTOM | MINOR | MINOR | MINOR | MINOR | MINOR | MINOR |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 0h     | 0h     | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-9000. RAT\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: mod_g_rst_n                |
| 27:16 | FUNC    | R      | 680h    | Module ID Reset Source: mod_g_rst_n                                     |
| 15:11 | RTL     | R      | 8h      | RTL revision. Will vary depending on release. Reset Source: mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 0h      | Minor revision Reset Source: mod_g_rst_n                                |

## 14.3.2.3.2.2 RAT\_CONFIG Register

## 14.3.2.3.2.2.1 RAT\_CONFIG Register (Offset = 4h) [reset = 240108h]

The Config Register contains the configuration values for the module.

Return to Summary Table

## Table 14-9001. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0004h         |

## Figure 14-4461. RAT\_CONFIG Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| ADDR_WIDTH | ADDR_WIDTH | ADDR_WIDTH | ADDR_WIDTH | ADDR_WIDTH | ADDR_WIDTH | ADDR_WIDTH | ADDR_WIDTH |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 24h        | 24h        | 24h        | 24h        | 24h        | 24h        | 24h        | 24h        |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| ADDRS      | ADDRS      | ADDRS      | ADDRS      | ADDRS      | ADDRS      | ADDRS      | ADDRS      |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 1h         | 1h         | 1h         | 1h         | 1h         | 1h         | 1h         | 1h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| REGIONS    | REGIONS    | REGIONS    | REGIONS    | REGIONS    | REGIONS    | REGIONS    | REGIONS    |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 8h         | 8h         | 8h         | 8h         | 8h         | 8h         | 8h         | 8h         |

## Table 14-9002. RAT\_CONFIG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                      |
|-------|------------|--------|---------|--------------------------------------------------|
| 31:24 | RESERVED   | NONE   | 0h      | Reserved                                         |
| 23:16 | ADDR_WIDTH | R      | 24h     | Number of address bits Reset Source: mod_g_rst_n |
| 15:8  | ADDRS      | R      | 1h      | Number of addresses Reset Source: mod_g_rst_n    |
| 7:0   | REGIONS    | R      | 8h      | Number of regions Reset Source: mod_g_rst_n      |

<!-- image -->

<!-- image -->

## 14.3.2.3.2.3 RAT\_DESTINATION\_ID Register

## 14.3.2.3.2.3.1 RAT\_DESTINATION\_ID Register (Offset = 804h) [reset = 0h]

The Destination ID Register defines the destination ID value for error messages.

Return to Summary Table

## Table 14-9003. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0804h         |

## Figure 14-4462. RAT\_DESTINATION\_ID Name Register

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

## Table 14-9004. RAT\_DESTINATION\_ID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                      |
| 7:0   | DEST_ID  | R/W    | 0h      | The destination ID. Reset Source: mod_g_rst_n |

## 14.3.2.3.2.4 RAT\_EXCEPTION\_LOGGING\_CONTROL Register

## 14.3.2.3.2.4.1 RAT\_EXCEPTION\_LOGGING\_CONTROL Register (Offset = 820h) [reset = 0h]

The Exception Logging Control Register controls the exception logging.

Return to Summary Table

Table 14-9005. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0820h         |

## Figure 14-4463. RAT\_EXCEPTION\_LOGGING\_CONTROL Name Register

| 31               | 30       | 29       | 28       | 27              | 26       | 25       | 24       |
|------------------|----------|----------|----------|-----------------|----------|----------|----------|
| RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED        | RESERVED | RESERVED | RESERVED |
| 22               | 22       | 22       | 22       | 22              | 22       | 22       | 22       |
| 21               | 21       | 21       | 21       | 21              | 21       | 21       | 21       |
| 23 20 NONE 0h 15 | 19       | 18       | 17       | 16              | RESERVED | 14       | 13       |
| 12               | 12       | 12       | 12       | 12              | 12       | 12       | 12       |
| 11               | 11       | 11       | 11       | 11              | 11       | 11       | 11       |
| 10               | 10       | 10       | 10       | 10              | 10       | 10       | 10       |
| 9 NONE 0h 7      | 8        | RESERVED | 6        | 5               | 4        | 3        | 2        |
| 1                | 1        | 1        | 1        | 1               | 1        | 1        | 1        |
| 0                | 0        | 0        | 0        | 0               | 0        | 0        | 0        |
| RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED        | RESERVED | RESERVED | RESERVED |
| DISABLE_F        | NONE     | R/W      | R/W      | DISABLE_INTR 0h | 0h       | 0h       |          |

## Table 14-9006. RAT\_EXCEPTION\_LOGGING\_CONTROL Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                           |
|-------|--------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED     | NONE   | 0h      | Reserved                                                                                                                                                                                              |
| 1     | DISABLE_INTR | R/W    | 0h      | Disables logging interrupt when set. This will not disable logging, so if cleared the current log should also be cleared to guarantee the next log generates the interrupt. Reset Source: mod_g_rst_n |
| 0     | DISABLE_F    | R/W    | 0h      | Disables logging when set. This will also disable interrupts. Reset Source: mod_g_rst_n                                                                                                               |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.2.3.2.5 RAT\_EXCEPTION\_LOGGING\_HEADER0 Register

## 14.3.2.3.2.5.1 RAT\_EXCEPTION\_LOGGING\_HEADER0 Register (Offset = 824h) [reset = 0h]

The Exception Logging Header 0 Register contains the first word of the header.

Return to Summary Table

Table 14-9007. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0824h         |

## Figure 14-4464. RAT\_EXCEPTION\_LOGGING\_HEADER0 Name Register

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

## Table 14-9008. RAT\_EXCEPTION\_LOGGING\_HEADER0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                               |
|-------|---------|--------|---------|-------------------------------------------|
| 31:24 | TYPE_F  | R      | 0h      | Type. 4 = RAT. Reset Source: mod_g_rst_n  |
| 23:8  | SRC_ID  | R      | 0h      | Source ID. Reset Source: mod_g_rst_n      |
| 7:0   | DEST_ID | R      | 0h      | Destination ID. Reset Source: mod_g_rst_n |

## 14.3.2.3.2.6 RAT\_EXCEPTION\_LOGGING\_HEADER1 Register

## 14.3.2.3.2.6.1 RAT\_EXCEPTION\_LOGGING\_HEADER1 Register (Offset = 828h) [reset = 0h]

The Exception Logging Header 1 Register contains the second word of the header.

Return to Summary Table

Table 14-9009. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0828h         |

## Figure 14-4465. RAT\_EXCEPTION\_LOGGING\_HEADER1 Name Register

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

## Table 14-9010. RAT\_EXCEPTION\_LOGGING\_HEADER1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                  |
|-------|----------|--------|---------|--------------------------------------------------------------|
| 31:24 | GROUP    | R      | 0h      | Group. Reset Source: mod_g_rst_n                             |
| 23:16 | CODE     | R      | 0h      | Code. 1 = Boundary crossing error. Reset Source: mod_g_rst_n |
| 15:0  | RESERVED | NONE   | 0h      | Reserved                                                     |

<!-- image -->

<!-- image -->

## 14.3.2.3.2.7 RAT\_EXCEPTION\_LOGGING\_DATA0 Register

## 14.3.2.3.2.7.1 RAT\_EXCEPTION\_LOGGING\_DATA0 Register (Offset = 82Ch) [reset = 0h]

The Exception Logging Data 0 Register contains the first word of the data.

Return to Summary Table

## Table 14-9011. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 082Ch         |

## Figure 14-4466. RAT\_EXCEPTION\_LOGGING\_DATA0 Name Register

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

## Table 14-9012. RAT\_EXCEPTION\_LOGGING\_DATA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description            |
|-------|---------|--------|---------|------------------------|
| 31:0  | ADDR_L  | R      | 0h      | Address lower 32 bits. |

## 14.3.2.3.2.8 RAT\_EXCEPTION\_LOGGING\_DATA1 Register

## 14.3.2.3.2.8.1 RAT\_EXCEPTION\_LOGGING\_DATA1 Register (Offset = 830h) [reset = 0h]

The Exception Logging Data 1 Register contains the second word of the data.

Return to Summary Table

## Table 14-9013. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0830h         |

## Figure 14-4467. RAT\_EXCEPTION\_LOGGING\_DATA1 Name Register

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

## Table 14-9014. RAT\_EXCEPTION\_LOGGING\_DATA1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                      |
|-------|----------|--------|---------|--------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                         |
| 15:0  | ADDR_H   | R      | 0h      | Address upper 12 bits. Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.3.2.3.2.9 RAT\_EXCEPTION\_LOGGING\_DATA2 Register

## 14.3.2.3.2.9.1 RAT\_EXCEPTION\_LOGGING\_DATA2 Register (Offset = 834h) [reset = 0h]

The Exception Logging Data 2 Register contains the third word of the data.

Return to Summary Table

Table 14-9015. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0834h         |

## Figure 14-4468. RAT\_EXCEPTION\_LOGGING\_DATA2 Name Register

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

## Table 14-9016. RAT\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                          |
|-------|-----------|--------|---------|--------------------------------------|
| 31:28 | RESERVED  | NONE   | 0h      | Reserved                             |
| 27:16 | ROUTEID   | R      | 0h      | Route ID. Reset Source: mod_g_rst_n  |
| 15:14 | RESERVED  | NONE   | 0h      | Reserved                             |
| 13    | WRITE     | R      | 0h      | Write. Reset Source: mod_g_rst_n     |
| 12    | READ      | R      | 0h      | Read. Reset Source: mod_g_rst_n      |
| 11    | DEBUG     | R      | 0h      | Debug. Reset Source: mod_g_rst_n     |
| 10    | CACHEABLE | R      | 0h      | Cacheable. Reset Source: mod_g_rst_n |
| 9     | PRIV      | R      | 0h      | Priv. Reset Source: mod_g_rst_n      |
| 8     | SECURE    | R      | 0h      | Secure. Reset Source: mod_g_rst_n    |

<!-- image -->

## Table 14-9016. RAT\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description   |
|-------|---------|--------|---------|---------------|
| 7:0   | PRIV_ID | R      | 0h      | Priv ID.      |

<!-- image -->

## 14.3.2.3.2.10 RAT\_EXCEPTION\_LOGGING\_DATA3 Register

## 14.3.2.3.2.10.1 RAT\_EXCEPTION\_LOGGING\_DATA3 Register (Offset = 838h) [reset = 0h]

The Exception Logging Data 3 Register contains the fourth word of the data. Reading this register will clear the error pending bit.

Return to Summary Table

Table 14-9017. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0838h         |

## Figure 14-4469. RAT\_EXCEPTION\_LOGGING\_DATA3 Name Register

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

## Table 14-9018. RAT\_EXCEPTION\_LOGGING\_DATA3 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description               |
|-------|----------|--------|---------|---------------------------|
| 31:10 | RESERVED | NONE   | 0h      | Reserved                  |
| 9:0   | BYTECNT  | R      | 0h      | Byte count.               |
|       |          |        |         | Reset Source: mod_g_rst_n |

## 14.3.2.3.2.11 RAT\_EXCEPTION\_PEND\_SET Register

## 14.3.2.3.2.11.1 RAT\_EXCEPTION\_PEND\_SET Register (Offset = 840h) [reset = 0h]

The Exception Logging Interrupt Pending Set Register allows to set the pend signal.

Return to Summary Table

## Table 14-9019. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0840h         |

## Figure 14-4470. RAT\_EXCEPTION\_PEND\_SET Name Register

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

## Table 14-9020. RAT\_EXCEPTION\_PEND\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                           |
|-------|----------|--------|---------|-----------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                              |
| 0     | PEND_SET | R/W1TS | 0h      | Write a 1 to set the exception pend signal. Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.3.2.3.2.12 RAT\_EXCEPTION\_PEND\_CLEAR Register

## 14.3.2.3.2.12.1 RAT\_EXCEPTION\_PEND\_CLEAR Register (Offset = 844h) [reset = 0h]

The Exception Logging Interrupt Pending Clear Register allows to clear the pend signal.

Return to Summary Table

## Table 14-9021. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0844h         |

## Figure 14-4471. RAT\_EXCEPTION\_PEND\_CLEAR Name Register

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

## Table 14-9022. RAT\_EXCEPTION\_PEND\_CLEAR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                             |
|-------|----------|--------|---------|-------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                |
| 0     | PEND_CLR | R/W1TC | 0h      | Write a 1 to clear the exception pend signal. Reset Source: mod_g_rst_n |

## 14.3.2.3.2.13 RAT\_EXCEPTION\_ENABLE\_SET Register

## 14.3.2.3.2.13.1 RAT\_EXCEPTION\_ENABLE\_SET Register (Offset = 848h) [reset = 0h]

The Exception Logging Interrupt Enable Set Register allows to set the interrupt enable signal.

Return to Summary Table

## Table 14-9023. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0848h         |

## Figure 14-4472. RAT\_EXCEPTION\_ENABLE\_SET Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24         |
|----------|----------|----------|----------|----------|----------|----------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | ENABLE_SET |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |

## Table 14-9024. RAT\_EXCEPTION\_ENABLE\_SET Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                       |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------|
| 31:1  | RESERVED   | NONE   | 0h      | Reserved                                                                          |
| 0     | ENABLE_SET | R/W1TS | 0h      | Write a 1 to set the exception interrupt enable signal. Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.2.3.2.14 RAT\_EXCEPTION\_ENABLE\_CLEAR Register

## 14.3.2.3.2.14.1 RAT\_EXCEPTION\_ENABLE\_CLEAR Register (Offset = 84Ch) [reset = 0h]

The Exception Logging Interrupt Enable Clear Register allows to clear the interrupt enable signal.

Return to Summary Table

## Table 14-9025. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 084Ch         |

## Figure 14-4473. RAT\_EXCEPTION\_ENABLE\_CLEAR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24         |
|----------|----------|----------|----------|----------|----------|----------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | ENABLE_CLR |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TC     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |

## Table 14-9026. RAT\_EXCEPTION\_ENABLE\_CLEAR Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                         |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------|
| 31:1  | RESERVED   | NONE   | 0h      | Reserved                                                                            |
| 0     | ENABLE_CLR | R/W1TC | 0h      | Write a 1 to clear the exception interrupt enable signal. Reset Source: mod_g_rst_n |

## 14.3.2.3.2.15 RAT\_EOI\_REG Register

## 14.3.2.3.2.15.1 RAT\_EOI\_REG Register (Offset = 850h) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-9027. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0850h         |

## Figure 14-4474. RAT\_EOI\_REG Name Register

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

## Table 14-9028. RAT\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                            |
|-------|----------|--------|---------|----------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                               |
| 15:0  | EOI_WR   | R/W    | 0h      | EOI Register Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.2.3.2.16 RAT\_REGION\_CTRL\_j Register

## 14.3.2.3.2.16.1 RAT\_REGION\_CTRL\_j Register (Offset = 0h) [reset = 0h]

The Control for Region a

Return to Summary Table

## Table 14-9029. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0000h + formula |

## Figure 14-4475. RAT\_REGION\_CTRL\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| EN       | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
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
| RESERVED | RESERVED | SIZE     | SIZE     | SIZE     | SIZE     | SIZE     | SIZE     |
| NONE     | NONE     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-9030. RAT\_REGION\_CTRL\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                            |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31    | EN       | R/W    | 0h      | Enable for the Region Reset Source: mod_g_rst_n                                                                        |
| 30:6  | RESERVED | NONE   | 0h      | Reserved                                                                                                               |
| 5:0   | SIZE     | R/W    | 0h      | Size of the Region in Address Bits. 0 = 1 byte, 1 = 2B, 2 = 4B, 3 = 8B, etc. up to 32 = 4GB. Reset Source: mod_g_rst_n |

## 14.3.2.3.2.17 RAT\_REGION\_BASE\_j Register

## 14.3.2.3.2.17.1 RAT\_REGION\_BASE\_j Register (Offset = 4h) [reset = 0h]

The Base Address for Region a. This is the source address for matching to a region.

Return to Summary Table

Table 14-9031. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0004h + formula |

## Figure 14-4476. RAT\_REGION\_BASE\_j Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| BASE | BASE | BASE | BASE | BASE | BASE | BASE | BASE |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| BASE | BASE | BASE | BASE | BASE | BASE | BASE | BASE |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| BASE | BASE | BASE | BASE | BASE | BASE | BASE | BASE |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| BASE | BASE | BASE | BASE | BASE | BASE | BASE | BASE |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-9032. RAT\_REGION\_BASE\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                       |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------|
| 31:0  | BASE    | R/W    | 0h      | Base Address for the Region. It must be aligned to the programmed size. Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.2.3.2.18 RAT\_REGION\_TRANS\_L\_j Register

## 14.3.2.3.2.18.1 RAT\_REGION\_TRANS\_L\_j Register (Offset = 8h) [reset = 0h]

The Translated Lower Address Bits for Region a

Return to Summary Table

## Table 14-9033. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| MCU_M4FSS0_RAT_0 | 05FF 0008h + formula |

## Figure 14-4477. RAT\_REGION\_TRANS\_L\_j Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| LOWER | LOWER | LOWER | LOWER | LOWER | LOWER | LOWER | LOWER |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| LOWER | LOWER | LOWER | LOWER | LOWER | LOWER | LOWER | LOWER |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| LOWER | LOWER | LOWER | LOWER | LOWER | LOWER | LOWER | LOWER |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| LOWER | LOWER | LOWER | LOWER | LOWER | LOWER | LOWER | LOWER |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-9034. RAT\_REGION\_TRANS\_L\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                        |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------|
| 31:0  | LOWER   | R/W    | 0h      | Translated Lower Address Bits for the Region. It must be aligned to the programmed size. Reset Source: mod_g_rst_n |