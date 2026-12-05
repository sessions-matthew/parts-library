## 14.7.5 DMASS\_PSILSS\_0

DMASS\_PSILSS\_0

14.7.5.1 DMASS\_PSILSS\_0 Summaries

DMASS\_PSILSS\_0 Summaries

## Table 14-15280. DMASS\_PSILSS\_0\_PSILSS\_MMRS Registers, Base Address=4814 0000h, Length=4096

| Offset   |   Length | Register Name                     | DMASS0_PSILSS_0 Physical Address   |
|----------|----------|-----------------------------------|------------------------------------|
| 0h       |       32 | DMASS_PSILSS_0_PSILSS_MMRS_PID    | 4814 0000h                         |
| 4h       |       32 | DMASS_PSILSS_0_PSILSS_MMRS_CONFIG | 4814 0004h                         |
| 10h      |       32 | DMASS_PSILSS_0_PSILSS_MMRS_EVENT  | 4814 0010h                         |
| 20h      |       32 | DMASS_PSILSS_0_PSILSS_MMRS_LINK   | 4814 0020h                         |
| 40h      |       32 | DMASS_PSILSS_0_PSILSS_MMRS_DOWN   | 4814 0040h                         |

## Table 14-15281. DMASS\_PSILSS\_0\_ETLSW\_MMRS Registers, Base Address=4823 0000h, Length=4096

| Offset   |   Length | Register Name                    | DMASS0_PSILSS_0 Physical Address   |
|----------|----------|----------------------------------|------------------------------------|
| 0h       |       32 | DMASS_PSILSS_0_ETLSW_MMRS_PID    | 4823 0000h                         |
| 4h       |       32 | DMASS_PSILSS_0_ETLSW_MMRS_CONFIG | 4823 0004h                         |
| 10h      |       32 | DMASS_PSILSS_0_ETLSW_MMRS_EVENT  | 4823 0010h                         |
| 20h      |       32 | DMASS_PSILSS_0_ETLSW_MMRS_LINK   | 4823 0020h                         |
| 40h      |       32 | DMASS_PSILSS_0_ETLSW_MMRS_DOWN   | 4823 0040h                         |

14.7.5.2 DMASS\_PSILSS\_0 Registers

DMASS\_PSILSS\_0 Registers

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.7.5.2.1 DMASS\_PSILSS\_0\_PSILSS\_MMRS\_PID Register

## 14.7.5.2.1.1 DMASS\_PSILSS\_0\_PSILSS\_MMRS\_PID Register (Offset = 0h) [reset = 66C4C100h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-15282. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DMASS0_PSILSS_0 | 4814 0000h         |

## Figure 14-7567. DMASS\_PSILSS\_0\_PSILSS\_MMRS\_PID Name Register

| 31     | 30     | 29    | 28    | 27    | 26    | 25    | 24    |
|--------|--------|-------|-------|-------|-------|-------|-------|
| SCHEME | SCHEME | BU    | BU    | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 1h     | 1h     | 2h    | 2h    | 6C4h  | 6C4h  | 6C4h  | 6C4h  |
| 23     | 22     | 21    | 20    | 19    | 18    | 17    | 16    |
| FUNC   | FUNC   | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 6C4h   | 6C4h   | 6C4h  | 6C4h  | 6C4h  | 6C4h  | 6C4h  | 6C4h  |
| 15     | 14     | 13    | 12    | 11    | 10    | 9     | 8     |
|        |        | RTL   |       |       |       | MAJOR |       |
|        |        | R     |       |       |       | R     |       |
|        |        | 18h   |       |       |       | 1h    |       |
| 7      | 6      | 5     | 4     | 3     | 2     | 1     | 0     |
| CUSTOM | CUSTOM | MINOR | MINOR | MINOR | MINOR | MINOR | MINOR |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 0h     | 0h     | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15283. DMASS\_PSILSS\_0\_PSILSS\_MMRS\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                 |
|-------|---------|--------|---------|-----------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: rst_mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: rst_mod_g_rst_n                |
| 27:16 | FUNC    | R      | 6C4h    | Module ID Reset Source: rst_mod_g_rst_n                                     |
| 15:11 | RTL     | R      | 18h     | RTL revision. Will vary depending on release. Reset Source: rst_mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: rst_mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: rst_mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 0h      | Minor revision Reset Source: rst_mod_g_rst_n                                |

## 14.7.5.2.2 DMASS\_PSILSS\_0\_PSILSS\_MMRS\_CONFIG Register

## 14.7.5.2.2.1 DMASS\_PSILSS\_0\_PSILSS\_MMRS\_CONFIG Register (Offset = 4h) [reset = 15h]

The Config Register shows configured params.

Return to Summary Table

Table 14-15284. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DMASS0_PSILSS_0 | 4814 0004h         |

Figure 14-7568. DMASS\_PSILSS\_0\_PSILSS\_MMRS\_CONFIG Name Register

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
| ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 15h       | 15h       | 15h       | 15h       | 15h       | 15h       | 15h       | 15h       |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 15h       | 15h       | 15h       | 15h       | 15h       | 15h       | 15h       | 15h       |

## Table 14-15285. DMASS\_PSILSS\_0\_PSILSS\_MMRS\_CONFIG Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                    |
|-------|-----------|--------|---------|--------------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                       |
| 15:0  | ENDPOINTS | R      | 15h     | Number of endpoints supported. |
|       |           |        |         | Reset Source: rst_mod_g_rst_n  |

<!-- image -->

<!-- image -->

## 14.7.5.2.3 DMASS\_PSILSS\_0\_PSILSS\_MMRS\_EVENT Register

## 14.7.5.2.3.1 DMASS\_PSILSS\_0\_PSILSS\_MMRS\_EVENT Register (Offset = 10h) [reset = FFFFh]

The Event Register defines the event to produce for a link down event.

Return to Summary Table

Table 14-15286. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DMASS0_PSILSS_0 | 4814 0010h         |

## Figure 14-7569. DMASS\_PSILSS\_0\_PSILSS\_MMRS\_EVENT Name Register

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
| EVT      | EVT      | EVT      | EVT      | EVT      | EVT      | EVT      | EVT      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| EVT      | EVT      | EVT      | EVT      | EVT      | EVT      | EVT      | EVT      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |

## Table 14-15287. DMASS\_PSILSS\_0\_PSILSS\_MMRS\_EVENT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                   |
|-------|----------|--------|---------|-------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                      |
| 15:0  | EVT      | R/W    | FFFFh   | The event to produce.         |
|       |          |        |         | Reset Source: rst_mod_g_rst_n |

## 14.7.5.2.4 DMASS\_PSILSS\_0\_PSILSS\_MMRS\_LINK Register

## 14.7.5.2.4.1 DMASS\_PSILSS\_0\_PSILSS\_MMRS\_LINK Register (Offset = 20h) [reset = 0h]

The Link Register shows the current status of the endpoint links.

Return to Summary Table

Table 14-15288. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DMASS0_PSILSS_0 | 4814 0020h         |

## Figure 14-7570. DMASS\_PSILSS\_0\_PSILSS\_MMRS\_LINK Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R      | R      | R      | R      | R      | R      | R      | R      |
| X      | X      | X      | X      | X      | X      | X      | X      |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R      | R      | R      | R      | R      | R      | R      | R      |
| X      | X      | X      | X      | X      | X      | X      | X      |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R      | R      | R      | R      | R      | R      | R      | R      |
| X      | X      | X      | X      | X      | X      | X      | X      |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R      | R      | R      | R      | R      | R      | R      | R      |
| X      | X      | X      | X      | X      | X      | X      | X      |

## Table 14-15289. DMASS\_PSILSS\_0\_PSILSS\_MMRS\_LINK Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | STATUS  | R      | X       | The status of the endpoint links. |

<!-- image -->

<!-- image -->

## 14.7.5.2.5 DMASS\_PSILSS\_0\_PSILSS\_MMRS\_DOWN Register

## 14.7.5.2.5.1 DMASS\_PSILSS\_0\_PSILSS\_MMRS\_DOWN Register (Offset = 40h) [reset = 0h]

The Link Down Register shows which links are down for the endpoints.

Return to Summary Table

Table 14-15290. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DMASS0_PSILSS_0 | 4814 0040h         |

## Figure 14-7571. DMASS\_PSILSS\_0\_PSILSS\_MMRS\_DOWN Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15291. DMASS\_PSILSS\_0\_PSILSS\_MMRS\_DOWN Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                            |
|-------|---------|--------|---------|----------------------------------------|
| 31:0  | STATUS  | R/W1TC | 0h      | The down status of the endpoint links. |

## 14.7.5.2.6 DMASS\_PSILSS\_0\_ETLSW\_MMRS\_PID Register

## 14.7.5.2.6.1 DMASS\_PSILSS\_0\_ETLSW\_MMRS\_PID Register (Offset = 0h) [reset = 66C4C100h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-15292. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DMASS0_PSILSS_0 | 4823 0000h         |

## Figure 14-7572. DMASS\_PSILSS\_0\_ETLSW\_MMRS\_PID Name Register

| 31     | 30     | 29    | 28    | 27    | 26    | 25    | 24    |
|--------|--------|-------|-------|-------|-------|-------|-------|
| SCHEME | SCHEME | BU    | BU    | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 1h     | 1h     | 2h    | 2h    | 6C4h  | 6C4h  | 6C4h  | 6C4h  |
| 23     | 22     | 21    | 20    | 19    | 18    | 17    | 16    |
| FUNC   | FUNC   | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 6C4h   | 6C4h   | 6C4h  | 6C4h  | 6C4h  | 6C4h  | 6C4h  | 6C4h  |
| 15     | 14     | 13    | 12    | 11    | 10    | 9     | 8     |
| RTL    | RTL    | RTL   | RTL   | RTL   | MAJOR | MAJOR | MAJOR |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 18h    | 18h    | 18h   | 18h   | 18h   | 1h    | 1h    | 1h    |
| 7      | 6      | 5     | 4     | 3     | 2     | 1     | 0     |
| CUSTOM | CUSTOM | MINOR | MINOR | MINOR | MINOR | MINOR | MINOR |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 0h     | 0h     | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15293. DMASS\_PSILSS\_0\_ETLSW\_MMRS\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                 |
|-------|---------|--------|---------|-----------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: rst_mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: rst_mod_g_rst_n                |
| 27:16 | FUNC    | R      | 6C4h    | Module ID Reset Source: rst_mod_g_rst_n                                     |
| 15:11 | RTL     | R      | 18h     | RTL revision. Will vary depending on release. Reset Source: rst_mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: rst_mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: rst_mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 0h      | Minor revision Reset Source: rst_mod_g_rst_n                                |

<!-- image -->

<!-- image -->

14.7.5.2.7 DMASS\_PSILSS\_0\_ETLSW\_MMRS\_CONFIG Register

## 14.7.5.2.7.1 DMASS\_PSILSS\_0\_ETLSW\_MMRS\_CONFIG Register (Offset = 4h) [reset = 3h]

The Config Register shows configured params.

Return to Summary Table

Table 14-15294. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DMASS0_PSILSS_0 | 4823 0004h         |

## Figure 14-7573. DMASS\_PSILSS\_0\_ETLSW\_MMRS\_CONFIG Name Register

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
| ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 3h        | 3h        | 3h        | 3h        | 3h        | 3h        | 3h        | 3h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS | ENDPOINTS |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 3h        | 3h        | 3h        | 3h        | 3h        | 3h        | 3h        | 3h        |

## Table 14-15295. DMASS\_PSILSS\_0\_ETLSW\_MMRS\_CONFIG Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                    |
|-------|-----------|--------|---------|--------------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                       |
| 15:0  | ENDPOINTS | R      | 3h      | Number of endpoints supported. |
|       |           |        |         | Reset Source: rst_mod_g_rst_n  |

## 14.7.5.2.8 DMASS\_PSILSS\_0\_ETLSW\_MMRS\_EVENT Register

## 14.7.5.2.8.1 DMASS\_PSILSS\_0\_ETLSW\_MMRS\_EVENT Register (Offset = 10h) [reset = FFFFh]

The Event Register defines the event to produce for a link down event.

Return to Summary Table

Table 14-15296. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DMASS0_PSILSS_0 | 4823 0010h         |

## Figure 14-7574. DMASS\_PSILSS\_0\_ETLSW\_MMRS\_EVENT Name Register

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
| EVT      | EVT      | EVT      | EVT      | EVT      | EVT      | EVT      | EVT      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| EVT      | EVT      | EVT      | EVT      | EVT      | EVT      | EVT      | EVT      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |

## Table 14-15297. DMASS\_PSILSS\_0\_ETLSW\_MMRS\_EVENT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                   |
|-------|----------|--------|---------|-------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                      |
| 15:0  | EVT      | R/W    | FFFFh   | The event to produce.         |
|       |          |        |         | Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.7.5.2.9 DMASS\_PSILSS\_0\_ETLSW\_MMRS\_LINK Register

## 14.7.5.2.9.1 DMASS\_PSILSS\_0\_ETLSW\_MMRS\_LINK Register (Offset = 20h) [reset = 0h]

The Link Register shows the current status of the endpoint links.

Return to Summary Table

Table 14-15298. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DMASS0_PSILSS_0 | 4823 0020h         |

## Figure 14-7575. DMASS\_PSILSS\_0\_ETLSW\_MMRS\_LINK Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R      | R      | R      | R      | R      | R      | R      | R      |
| X      | X      | X      | X      | X      | X      | X      | X      |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R      | R      | R      | R      | R      | R      | R      | R      |
| X      | X      | X      | X      | X      | X      | X      | X      |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R      | R      | R      | R      | R      | R      | R      | R      |
| X      | X      | X      | X      | X      | X      | X      | X      |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R      | R      | R      | R      | R      | R      | R      | R      |
| X      | X      | X      | X      | X      | X      | X      | X      |

## Table 14-15299. DMASS\_PSILSS\_0\_ETLSW\_MMRS\_LINK Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | STATUS  | R      | X       | The status of the endpoint links. |

## 14.7.5.2.10 DMASS\_PSILSS\_0\_ETLSW\_MMRS\_DOWN Register

## 14.7.5.2.10.1 DMASS\_PSILSS\_0\_ETLSW\_MMRS\_DOWN Register (Offset = 40h) [reset = 0h]

The Link Down Register shows which links are down for the endpoints.

Return to Summary Table

Table 14-15300. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DMASS0_PSILSS_0 | 4823 0040h         |

## Figure 14-7576. DMASS\_PSILSS\_0\_ETLSW\_MMRS\_DOWN Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15301. DMASS\_PSILSS\_0\_ETLSW\_MMRS\_DOWN Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                            |
|-------|---------|--------|---------|----------------------------------------|
| 31:0  | STATUS  | R/W1TC | 0h      | The down status of the endpoint links. |

<!-- image -->