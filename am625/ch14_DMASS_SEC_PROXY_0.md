## 14.7.7 DMASS\_SEC\_PROXY\_0

DMASS\_SEC\_PROXY\_0 14.7.7.1 DMASS\_SEC\_PROXY\_0 Summaries

DMASS\_SEC\_PROXY\_0 Summaries

Table 14-15335. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS Registers, Base Address=4825 0000h, Length=256

| Offset   |   Length | Register Name                             | DMASS0_SEC_PROXY_0 Physical Address   |
|----------|----------|-------------------------------------------|---------------------------------------|
| 0h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_MMRS_PID      | 4825 0000h                            |
| 4h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_MMRS_CONFIG   | 4825 0004h                            |
| 14h      |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_MMRS_GLB_EV T | 4825 0014h                            |

Table 14-15336. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG Registers, Base Address=4A40 0000h, Length=524288

| Offset   |   Length | Register Name                                      | DMASS0_SEC_PROXY_0 Physical Address   |
|----------|----------|----------------------------------------------------|---------------------------------------|
| 0h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_SCFG_BUFFER_ L         | 4A40 0000h                            |
| 4h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_SCFG_BUFFER_ H         | 4A40 0004h                            |
| 8h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_SCFG_TARGET_ L         | 4A40 0008h                            |
| Ch       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_SCFG_TARGET_ H         | 4A40 000Ch                            |
| 10h      |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_SCFG_ORDERID           | 4A40 0010h                            |
| 0h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_SCFG_THREAD_ CTL_J     | 4A40 0000h + formula                  |
| 4h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_SCFG_THREAD_ EVT_MAP_J | 4A40 0004h + formula                  |
| 8h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_SCFG_THREAD_ DST_J     | 4A40 0008h + formula                  |

Table 14-15337. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_RT Registers, Base Address=4A60 0000h, Length=524288

| Offset   |   Length | Register Name                                   | DMASS0_SEC_PROXY_0 Physical Address   |
|----------|----------|-------------------------------------------------|---------------------------------------|
| 0h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_RT_THREAD_ST ATUS_J | 4A60 0000h + formula                  |
| 4h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_RT_THREAD_TH R_J    | 4A60 0004h + formula                  |

Table 14-15338. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SRC\_TARGET\_DATA Registers, Base Address=4D00 0000h, Length=524288

| Offset   |   Length | Register Name                                              | DMASS0_SEC_PROXY_0 Physical Address   |
|----------|----------|------------------------------------------------------------|---------------------------------------|
| 0h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_SRC_TARGET_D ATA_THREAD_DATA_J | 4D00 0000h + formula                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15338. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SRC\_TARGET\_DATA Registers, Base Address=4D00 0000h, Length=524288 (continued)

| Offset   |   Length | Register Name                                                   | DMASS0_SEC_PROXY_0 Physical Address   |
|----------|----------|-----------------------------------------------------------------|---------------------------------------|
| 4h       |       32 | DMASS_SEC_PROXY_0_SEC_PROXY_SRC_TARGET_D ATA_THREAD_MESSAGE_J_K | 4D00 0004h + formula                  |

14.7.7.2 DMASS\_SEC\_PROXY\_0 Registers

DMASS\_SEC\_PROXY\_0 Registers

## 14.7.7.2.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_PID Register

## 14.7.7.2.1.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_PID Register (Offset = 0h) [reset = 66367100h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-15339. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| DMASS0_SEC_PROXY_0 | 4825 0000h         |

## Figure 14-7592. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_PID Name Register

| 31     | 30     | 29    | 28    | 27    | 26    | 25    | 24    |
|--------|--------|-------|-------|-------|-------|-------|-------|
| SCHEME | SCHEME | BU    | BU    | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 1h     | 1h     | 2h    | 2h    | 636h  | 636h  | 636h  | 636h  |
| 23     | 22     | 21    | 20    | 19    | 18    | 17    | 16    |
| FUNC   | FUNC   | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 636h   | 636h   | 636h  | 636h  | 636h  | 636h  | 636h  | 636h  |
| 15     | 14     | 13    | 12    | 11    | 10    | 9     | 8     |
|        |        | RTL   |       |       |       | MAJOR |       |
|        |        | R     |       |       |       | R     |       |
|        |        | Eh    |       |       |       | 1h    |       |
| 7      | 6      | 5     | 4     | 3     | 2     | 1     | 0     |
| CUSTOM | CUSTOM | MINOR | MINOR | MINOR | MINOR | MINOR | MINOR |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 0h     | 0h     | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15340. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                 |
|-------|---------|--------|---------|-----------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: rst_mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: rst_mod_g_rst_n                |
| 27:16 | FUNC    | R      | 636h    | Module ID Reset Source: rst_mod_g_rst_n                                     |
| 15:11 | RTL     | R      | Eh      | RTL revision. Will vary depending on release. Reset Source: rst_mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: rst_mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: rst_mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 0h      | Minor revision Reset Source: rst_mod_g_rst_n                                |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.7.7.2.2 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_CONFIG Register

## 14.7.7.2.2.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_CONFIG Register (Offset = 4h) [reset = 40004Ch]

The Config Register shows configured params.

Return to Summary Table

Table 14-15341. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| DMASS0_SEC_PROXY_0 | 4825 0004h         |

## Figure 14-7593. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_CONFIG Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| MSG_SIZE | MSG_SIZE | MSG_SIZE | MSG_SIZE | MSG_SIZE | MSG_SIZE | MSG_SIZE | MSG_SIZE |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| MSG_SIZE | MSG_SIZE | MSG_SIZE | MSG_SIZE | MSG_SIZE | MSG_SIZE | MSG_SIZE | MSG_SIZE |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| THREADS  | THREADS  | THREADS  | THREADS  | THREADS  | THREADS  | THREADS  | THREADS  |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 4Ch      | 4Ch      | 4Ch      | 4Ch      | 4Ch      | 4Ch      | 4Ch      | 4Ch      |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| THREADS  | THREADS  | THREADS  | THREADS  | THREADS  | THREADS  | THREADS  | THREADS  |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 4Ch      | 4Ch      | 4Ch      | 4Ch      | 4Ch      | 4Ch      | 4Ch      | 4Ch      |

## Table 14-15342. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_CONFIG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                      |
|-------|----------|--------|---------|------------------------------------------------------------------|
| 31:16 | MSG_SIZE | R      | 40h     | Supported message size in bytes. Reset Source: rst_mod_g_rst_n   |
| 15:0  | THREADS  | R      | 4Ch     | Number of proxy threads supported. Reset Source: rst_mod_g_rst_n |

## 14.7.7.2.3 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_GLB\_EVT Register

## 14.7.7.2.3.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_GLB\_EVT Register (Offset = 14h) [reset = FFFFh]

The Global Event Register defines the event to send for a global error.

Return to Summary Table

Table 14-15343. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| DMASS0_SEC_PROXY_0 | 4825 0014h         |

## Figure 14-7594. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_GLB\_EVT Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| ERR_EVENT | ERR_EVENT | ERR_EVENT | ERR_EVENT | ERR_EVENT | ERR_EVENT | ERR_EVENT | ERR_EVENT |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| FFFFh     | FFFFh     | FFFFh     | FFFFh     | FFFFh     | FFFFh     | FFFFh     | FFFFh     |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| ERR_EVENT | ERR_EVENT | ERR_EVENT | ERR_EVENT | ERR_EVENT | ERR_EVENT | ERR_EVENT | ERR_EVENT |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| FFFFh     | FFFFh     | FFFFh     | FFFFh     | FFFFh     | FFFFh     | FFFFh     | FFFFh     |

## Table 14-15344. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_MMRS\_GLB\_EVT Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                               |
|-------|-----------|--------|---------|-----------------------------------------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                                                  |
| 15:0  | ERR_EVENT | R/W    | FFFFh   | Global error event destination. 0xFFFF disables the event |
|       |           |        |         | Reset Source: rst_mod_g_rst_n                             |

<!-- image -->

<!-- image -->

14.7.7.2.4 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_BUFFER\_L Register

## 14.7.7.2.4.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_BUFFER\_L Register (Offset = 0h) [reset = 0h]

The Buffer Register defines the pointer for the external buffer.

Return to Summary Table

Table 14-15345. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| DMASS0_SEC_PROXY_0 | 4A40 0000h         |

Figure 14-7595. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_BUFFER\_L Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L | BASE_L |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15346. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_BUFFER\_L Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                              |
|-------|---------|--------|---------|----------------------------------------------------------|
| 31:0  | BASE_L  | R/W    | 0h      | The base address for the external buffer, lower 32 bits. |

14.7.7.2.5 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_BUFFER\_H Register

## 14.7.7.2.5.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_BUFFER\_H Register (Offset = 4h) [reset = 0h]

The Buffer Register defines the pointer for the external buffer.

Return to Summary Table

Table 14-15347. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| DMASS0_SEC_PROXY_0 | 4A40 0004h         |

Figure 14-7596. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_BUFFER\_H Name Register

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
| BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15348. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_BUFFER\_H Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                            |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                               |
| 15:0  | BASE_H   | R/W    | 0h      | The base address for the external buffer, upper 16 bits. Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.7.7.2.6 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_TARGET\_L Register

## 14.7.7.2.6.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_TARGET\_L Register (Offset = 8h) [reset = 400000h]

The Target Register defines the pointer for the external target.

Return to Summary Table

Table 14-15349. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| DMASS0_SEC_PROXY_0 | 4A40 0008h         |

## Figure 14-7597. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_TARGET\_L Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 400000h | 400000h | 400000h | 400000h | 400000h | 400000h | 400000h | 400000h |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 400000h | 400000h | 400000h | 400000h | 400000h | 400000h | 400000h | 400000h |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 400000h | 400000h | 400000h | 400000h | 400000h | 400000h | 400000h | 400000h |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  | BASE_L  |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 400000h | 400000h | 400000h | 400000h | 400000h | 400000h | 400000h | 400000h |

## Table 14-15350. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_TARGET\_L Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                            |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------|
| 31:0  | BASE_L  | R/W    | 400000h | The base address for the external target, lower 32 bits. Reset Source: rst_mod_g_rst_n |

14.7.7.2.7 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_TARGET\_H Register

## 14.7.7.2.7.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_TARGET\_H Register (Offset = Ch) [reset = 0h]

The Target Register defines the pointer for the external target.

Return to Summary Table

Table 14-15351. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| DMASS0_SEC_PROXY_0 | 4A40 000Ch         |

Figure 14-7598. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_TARGET\_H Name Register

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
| BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   | BASE_H   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15352. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_TARGET\_H Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                            |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                               |
| 15:0  | BASE_H   | R/W    | 0h      | The base address for the external target, upper 16 bits. Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.7.7.2.8 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_ORDERID Register

## 14.7.7.2.8.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_ORDERID Register (Offset = 10h) [reset = 0h]

The Buffer OrderID Register contains the bus orderid value for the buffer memory access.

Return to Summary Table

Table 14-15353. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| DMASS0_SEC_PROXY_0 | 4A40 0010h         |

Figure 14-7599. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_ORDERID Name Register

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
| RESERVED |          |          | REPLACE  |          | ORDERID  |          |          |
|          | NONE     |          | R/W      |          | R/W      |          |          |
|          | 0h       |          | 0h       |          | 0h       |          |          |

## Table 14-15354. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_ORDERID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                               |
| 4     | REPLACE  | R/W    | 0h      | Indicates to replace the bus orderid value for the buffer access with the orderid MMR field. This allows control over the orderid value when it must be restricted due to the topology for QoS reasons. 0 = bypass and use the orderid from the source transaction for the destination transaction. 1 = use the orderid MMR field value for the destination transaction. Reset Source: rst_mod_g_rst_n |
| 3:0   | ORDERID  | R/W    | 0h      | Defines the bus orderid value for the buffer access. Reset Source: rst_mod_g_rst_n                                                                                                                                                                                                                                                                                                                     |

## 14.7.7.2.9 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_CTL\_j Register

## 14.7.7.2.9.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_CTL\_j Register (Offset = 0h) [reset = 0h]

The Control Register defines controls for proxy thread a.

Return to Summary Table

Table 14-15355. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| DMASS0_SEC_PROXY_0 | 4A40 0000h + formula |

## Figure 14-7600. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_CTL\_j Name Register

| 31      | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|---------|----------|----------|----------|----------|----------|----------|----------|
| DIR     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23      | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| MAX_CNT | MAX_CNT  | MAX_CNT  | MAX_CNT  | MAX_CNT  | MAX_CNT  | MAX_CNT  | MAX_CNT  |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15      | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| QUEUE   | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7       | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| QUEUE   | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

Table 14-15356. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_CTL\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | DIR      | R/W    | 0h      | Direction for the proxy thread. 0 = outbound, write only. 1 = inbound, read only. Reset Source: rst_mod_g_rst_n                                                                                 |
| 30:24 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 23:16 | MAX_CNT  | R/W    | 0h      | Max message count allowed for an outbound proxy thread. Is not used otherwise. Reset Source: rst_mod_g_rst_n                                                                                    |
| 15:0  | QUEUE    | R/W    | 0h      | Queue number in the target to use for the proxy thread. If the target base does not start at queue 0 then this is the relative queue number from that base queue. Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.7.7.2.10 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_EVT\_MAP\_j Register

## 14.7.7.2.10.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_EVT\_MAP\_j Register (Offset = 4h) [reset = FFFFFFFFh]

The Event Map Register defines the event numbers for proxy thread a.

Return to Summary Table

Table 14-15357. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| DMASS0_SEC_PROXY_0 | 4A40 0004h + formula |

## Figure 14-7601. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_EVT\_MAP\_j Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| ERR_EVT | ERR_EVT | ERR_EVT | ERR_EVT | ERR_EVT | ERR_EVT | ERR_EVT | ERR_EVT |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| ERR_EVT | ERR_EVT | ERR_EVT | ERR_EVT | ERR_EVT | ERR_EVT | ERR_EVT | ERR_EVT |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| THR_EVT | THR_EVT | THR_EVT | THR_EVT | THR_EVT | THR_EVT | THR_EVT | THR_EVT |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| THR_EVT | THR_EVT | THR_EVT | THR_EVT | THR_EVT | THR_EVT | THR_EVT | THR_EVT |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   | FFFFh   |

## Table 14-15358. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_EVT\_MAP\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                             |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------|
| 31:16 | ERR_EVT | R/W    | FFFFh   | Event number for an error from the proxy thread. Reset Source: rst_mod_g_rst_n          |
| 15:0  | THR_EVT | R/W    | FFFFh   | Event number for a threshold event from the proxy thread. Reset Source: rst_mod_g_rst_n |

## 14.7.7.2.11 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_DST\_j Register

## 14.7.7.2.11.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_DST\_j Register (Offset = 8h) [reset = 0h]

The Destination Register defines the destination proxy thread for outbound proxy thread a.

Return to Summary Table

Table 14-15359. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| DMASS0_SEC_PROXY_0 | 4A40 0008h + formula |

## Figure 14-7602. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_DST\_j Name Register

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
| THREAD   | THREAD   | THREAD   | THREAD   | THREAD   | THREAD   | THREAD   | THREAD   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| THREAD   | THREAD   | THREAD   | THREAD   | THREAD   | THREAD   | THREAD   | THREAD   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

Table 14-15360. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SCFG\_THREAD\_DST\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                   |
| 15:0  | THREAD   | R/W    | 0h      | The proxy thread that is the destination of messages from this outbound proxy thread, based on the queue numbers. This is ignored for inbound proxy threads. Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.7.7.2.12 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_RT\_THREAD\_STATUS\_j Register

## 14.7.7.2.12.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_RT\_THREAD\_STATUS\_j Register (Offset = 0h) [reset = 0h]

The Status Register gives status for proxy thread a.

Return to Summary Table

Table 14-15361. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| DMASS0_SEC_PROXY_0 | 4A60 0000h + formula |

## Figure 14-7603. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_RT\_THREAD\_STATUS\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| ERROR    | DIR      | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W      | R        | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| MAX_CNT  | MAX_CNT  | MAX_CNT  | MAX_CNT  | MAX_CNT  | MAX_CNT  | MAX_CNT  | MAX_CNT  |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CUR_CNT  | CUR_CNT  | CUR_CNT  | CUR_CNT  | CUR_CNT  | CUR_CNT  | CUR_CNT  | CUR_CNT  |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15362. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_RT\_THREAD\_STATUS\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                 |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | ERROR    | R/W    | 0h      | Error detected on proxy thread. The error will also use the err_evt field to generate an error event which can generate an interrupt. While in error a proxy thread will not process any operations. Write a 0 to clear the error and reset the proxy thread. Reset Source: rst_mod_g_rst_n |
| 30    | DIR      | R      | 0h      | Direction for the proxy thread. 0 = outbound, write only. 1 = inbound, read only. Reset Source: rst_mod_g_rst_n                                                                                                                                                                             |
| 29:24 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                    |
| 23:16 | MAX_CNT  | R      | 0h      | Max message count allowed for an outbound proxy thread. Reset Source: rst_mod_g_rst_n                                                                                                                                                                                                       |
| 15:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                    |

<!-- image -->

## Table 14-15362. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_RT\_THREAD\_STATUS\_j Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:0   | CUR_CNT | R      | 0h      | Current message count for the proxy thread. For an inbound proxy this is the number of available messages. For an outbound proxy this is the number of free messages that can be written. This value will initialize itself to 0 if the THREAD[a]_CTL register is written with dir set to inbound, or to the max_cnt value if the THREAD[a]_CTL register is written with dir set to outbound, as these are the starting values for a newly configured thread. Reset Source: rst_mod_g_rst_n |

<!-- image -->

14.7.7.2.13 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_RT\_THREAD\_THR\_j Register

## 14.7.7.2.13.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_RT\_THREAD\_THR\_j Register (Offset = 4h) [reset = 0h]

The Threshold Register controls the threshold for proxy thread a events.

Return to Summary Table

Table 14-15363. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| DMASS0_SEC_PROXY_0 | 4A60 0004h + formula |

## Figure 14-7604. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_RT\_THREAD\_THR\_j Name Register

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
| THR_CNT  | THR_CNT  | THR_CNT  | THR_CNT  | THR_CNT  | THR_CNT  | THR_CNT  | THR_CNT  |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15364. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_RT\_THREAD\_THR\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                            |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                               |
| 7:0   | THR_CNT  | R/W    | 0h      | Threshold count that causes proxy thread events. For an outbound proxy this will be the number of free messages to cause an event. For an inbound proxy this will be the number of available messages to cause an event. Reset Source: rst_mod_g_rst_n |

Table 14-15365. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| DMASS0_SEC_PROXY_0 | 4D00 0000h + formula |

## Figure 14-7605. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SRC\_TARGET\_DATA\_THREAD\_DATA\_j Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SRC_THR  | SRC_THR  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        | R        |
|          |          |          |          |          |          | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| SRC_THR  | SRC_THR  | SRC_THR  | SRC_THR  | SRC_THR  | SRC_THR  | SRC_THR  | SRC_THR  |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15366. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SRC\_TARGET\_DATA\_THREAD\_DATA\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                     |
|-------|----------|--------|---------|---------------------------------|
| 31:10 | RESERVED | NONE   | 0h      | Reserved                        |
| 9:0   | SRC_THR  | R      | 0h      | Proxy source thread of message. |
|       |          |        |         | Reset Source: rst_mod_g_rst_n   |

<!-- image -->

## 14.7.7.2.14 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SRC\_TARGET\_DATA\_THREAD\_DATA\_j Register

## 14.7.7.2.14.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SRC\_TARGET\_DATA\_THREAD\_DATA\_j Register (Offset = 0h) [reset = 0h]

The Proxy Private register contains private information for the proxy thread a and should not be written, writes are ignored. Reads are allowed to know the source thread of the message.

Return to Summary Table www.ti.com

<!-- image -->

14.7.7.2.15 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SRC\_TARGET\_DATA\_THREAD\_MESSAGE\_j\_k Register

## 14.7.7.2.15.1 DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SRC\_TARGET\_DATA\_THREAD\_MESSAGE\_j\_k Register (Offset = 4h) [reset = 0h]

The Message Data for proxy thread a. The word with index b = 14 contains the completion final byte.

Return to Summary Table

Table 14-15367. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| DMASS0_SEC_PROXY_0 | 4D00 0004h + formula |

## Figure 14-7606. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SRC\_TARGET\_DATA\_THREAD\_MESSAGE\_j\_k

Name Register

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

## Table 14-15368. DMASS\_SEC\_PROXY\_0\_SEC\_PROXY\_SRC\_TARGET\_DATA\_THREAD\_MESSAGE\_j\_k Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                      |
|-------|---------|--------|---------|--------------------------------------------------|
| 31:0  | DATA    | R/W    | 0h      | Proxy Message Data Reset Source: rst_mod_g_rst_n |