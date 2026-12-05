<!-- image -->

[www.ti.com](https://www.ti.com/)

14.7.4 DMASS\_PSILCFG\_0

DMASS\_PSILCFG\_0

14.7.4.1 DMASS\_PSILCFG\_0 Summaries

DMASS\_PSILCFG\_0 Summaries

Table 14-15267. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY Registers, Base Address=4813 0000h, Length=512

| Offset   |   Length | Register Name                          | DMASS0_PSILCFG_0 Physical Address   |
|----------|----------|----------------------------------------|-------------------------------------|
| 0h       |       32 | DMASS_PSILCFG_0_PSILCFG_PROXY_REVISION | 4813 0000h                          |
| 10h      |       32 | DMASS_PSILCFG_0_PSILCFG_PROXY_PSIL_TO  | 4813 0010h                          |
| 100h     |       32 | DMASS_PSILCFG_0_PSILCFG_PROXY_CMDA     | 4813 0100h                          |
| 104h     |       32 | DMASS_PSILCFG_0_PSILCFG_PROXY_CMDB     | 4813 0104h                          |
| 108h     |       32 | DMASS_PSILCFG_0_PSILCFG_PROXY_WDATA    | 4813 0108h                          |
| 140h     |       32 | DMASS_PSILCFG_0_PSILCFG_PROXY_RDATA    | 4813 0140h                          |

14.7.4.2 DMASS\_PSILCFG\_0 Registers

DMASS\_PSILCFG\_0 Registers

## 14.7.4.2.1 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_REVISION Register

## 14.7.4.2.1.1 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_REVISION Register (Offset = 0h) [reset = 66C00100h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-15268. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_PSILCFG_0 | 4813 0000h         |

Figure 14-7561. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_REVISION Name Register

| 31        | 30    | 29     | 28     | 27    | 26            | 25    | 24     |
|-----------|-------|--------|--------|-------|---------------|-------|--------|
| MODID     | MODID | MODID  | MODID  | MODID | MODID         | MODID | MODID  |
| 22        | 22    | 22     | 22     | 22    | 22            | 22    | 22     |
| 21        | 21    | 21     | 21     | 21    | 21            | 21    | 21     |
| 23 20     | 19    | 18     | 17     | 16    | MODID R 66C0h | 14    | 13     |
| 12        | 12    | 12     | 12     | 12    | 12            | 12    | 12     |
| 11        | 11    | 11     | 11     | 11    | 11            | 11    | 11     |
| 10        | 10    | 10     | 10     | 10    | 10            | 10    | 10     |
| 15 9      | 8     | REVRTL | REVMAJ |       | R             | R     |        |
| 1h        | 1h    | 1h     | 1h     | 1h    |               |       |        |
| 7 6 5     | 3     |        |        | 1     |               | 4     |        |
| 2         | 2     | 2      | 2      | 2     |               | 0     | REVMIN |
| R R 0h 0h |       |        |        |       |               |       |        |

## Table 14-15269. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_REVISION Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                        |
|-------|---------|--------|---------|--------------------------------------------------------------------|
| 31:16 | MODID   | R      | 66C0h   | Module ID field Reset Source: srst_n                               |
| 15:11 | REVRTL  | R      | 0h      | RTL revision. Will vary depending on release. Reset Source: srst_n |
| 10:8  | REVMAJ  | R      | 1h      | Major revision Reset Source: srst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: srst_n                                        |
| 5:0   | REVMIN  | R      | 0h      | Minor revision Reset Source: srst_n                                |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.7.4.2.2 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_PSIL\_TO Register

## 14.7.4.2.2.1 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_PSIL\_TO Register (Offset = 10h) [reset = 400h]

The PSI-L proxy timeout register controls the timeout watchdog and reports timeout occurrances on PSI-L configuration transactions issued by the built in PSI-L proxy.

Return to Summary Table

Table 14-15270. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_PSILCFG_0 | 4813 0010h         |

## Figure 14-7562. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_PSIL\_TO Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| TOUT     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| TOUT_CNT | TOUT_CNT | TOUT_CNT | TOUT_CNT | TOUT_CNT | TOUT_CNT | TOUT_CNT | TOUT_CNT |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| TOUT_CNT | TOUT_CNT | TOUT_CNT | TOUT_CNT | TOUT_CNT | TOUT_CNT | TOUT_CNT | TOUT_CNT |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     |

## Table 14-15271. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_PSIL\_TO Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | TOUT     | R/W    | 0h      | Timeout occurred. When set indicates that a timeout has occurred on a config access. Once set, this bit is persistent until manually cleared Reset Source: srst_n |
| 30:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                          |
| 15:0  | TOUT_CNT | R/W    | 400h    | Timeout period. Specifies how many cycles to wait before closing up a conifiguration read or write transaction and asserting the tout bit Reset Source: srst_n    |

## 14.7.4.2.3 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_CMDA Register

## 14.7.4.2.3.1 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_CMDA Register (Offset = 100h) [reset = 0h]

The Command Register A contains the busy indicator, direction, and thread number for the configuration transaction.

Return to Summary Table

Table 14-15272. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_PSILCFG_0 | 4813 0100h         |

## Figure 14-7563. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_CMDA Name Register

| 31              | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| PROXY_BUSY      | PROXY_DIR       | PROXY_TOUT      |                 |                 | RESERVED        |                 |                 |
| R/W             | R/W             | R/W             |                 |                 | NONE            |                 |                 |
| 0h              | 0h              | 0h              |                 |                 | 0h              |                 |                 |
| 23              | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
| RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 15              | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID |
| R/W             | R/W             | R/W             | R/W             | R/W             | R/W             | R/W             | R/W             |
| 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7               | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
| PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID | PROXY_THREAD_ID |
| R/W             | R/W             | R/W             | R/W             | R/W             | R/W             | R/W             | R/W             |
| 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |

## Table 14-15273. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_CMDA Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                          |
|-------|-----------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------|
| 31    | PROXY_BUSY      | R/W    | 0h      | Indication that a configuration read or write is in progress Reset Source: srst_n 1 Transaction is in progress                       |
| 30    | PROXY_DIR       | R/W    | 0h      | Direction of configuration transaction Reset Source: srst_n 1 Read transaction                                                       |
| 29    | PROXY_TOUT      | R/W    | 0h      | Indication that a timeout occurred. This bit should be written to 0 on each new transaction. Reset Source: srst_n 1 Timeout Occurred |
| 28:16 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                             |
| 15:0  | PROXY_THREAD_ID | R/W    | 0h      | Thread ID to which configuration read or write is being sent Reset Source: srst_n                                                    |

<!-- image -->

<!-- image -->

## 14.7.4.2.4 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_CMDB Register

## 14.7.4.2.4.1 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_CMDB Register (Offset = 104h) [reset = 0h]

The Command Register B contains the byte enables and word address for the configuration transaction.

Return to Summary Table

Table 14-15274. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_PSILCFG_0 | 4813 0104h         |

## Figure 14-7564. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_CMDB Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| PROXY_BYTEN   | PROXY_BYTEN   | PROXY_BYTEN   | PROXY_BYTEN   |               | RESERVED      | RESERVED      | RESERVED      |
| R/W           | R/W           | R/W           | R/W           |               | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            |               | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS | PROXY_ADDRESS |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |

## Table 14-15275. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_CMDB Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                               |
|-------|---------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:28 | PROXY_BYTEN   | R/W    | 0h      | Byte enables to use for configuration read or write Reset Source: srst_n                                                                                                                                                  |
| 27:16 | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                  |
| 15:0  | PROXY_ADDRESS | R/W    | 0h      | Word (32-bit) address within thread configuration space for transaction Reset Source: srst_n 1 Peer credit register. Implemented for src threads only. 2 Enable register 64 Capabilities register 1024 Static TR register |

## 14.7.4.2.5 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_WDATA Register

## 14.7.4.2.5.1 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_WDATA Register (Offset = 108h) [reset = 0h]

The Write Data Register contains the data which is to be written during the configuration transaction.

Return to Summary Table

Table 14-15276. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_PSILCFG_0 | 4813 0108h         |

Figure 14-7565. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_WDATA Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA | PROXY_WDATA |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15277. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_WDATA Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                           |
|-------|-------------|--------|---------|---------------------------------------|
| 31:0  | PROXY_WDATA | R/W    | 0h      | Configuration data word to be written |

<!-- image -->

<!-- image -->

## 14.7.4.2.6 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_RDATA Register

## 14.7.4.2.6.1 DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_RDATA Register (Offset = 140h) [reset = 0h]

The Read Data Register contains the data which which was read back during the configuration transaction.

Return to Summary Table

Table 14-15278. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_PSILCFG_0 | 4813 0140h         |

Figure 14-7566. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_RDATA Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA | PROXY_RDATA |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15279. DMASS\_PSILCFG\_0\_PSILCFG\_PROXY\_RDATA Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                           |
|-------|-------------|--------|---------|---------------------------------------|
| 31:0  | PROXY_RDATA | R/W    | 0h      | Configuration data word that was read |