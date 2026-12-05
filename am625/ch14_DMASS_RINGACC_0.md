<!-- image -->

[www.ti.com](https://www.ti.com/)

14.7.6 DMASS\_RINGACC\_0

DMASS\_RINGACC\_0

14.7.6.1 DMASS\_RINGACC\_0 Summaries

DMASS\_RINGACC\_0 Summaries

Table 14-15302. DMASS\_RINGACC\_0\_RINGACC\_GCFG Registers, Base Address=4824 0000h, Length=1024

| Offset   |   Length | Register Name                          | DMASS0_RINGACC_0 Physical Address   |
|----------|----------|----------------------------------------|-------------------------------------|
| 0h       |       32 | DMASS_RINGACC_0_RINGACC_GCFG_REVISION  | 4824 0000h                          |
| 10h      |       32 | DMASS_RINGACC_0_RINGACC_GCFG_TRACE_CTL | 4824 0010h                          |
| 20h      |       32 | DMASS_RINGACC_0_RINGACC_GCFG_OVRFLOW   | 4824 0020h                          |
| 40h      |       32 | DMASS_RINGACC_0_RINGACC_GCFG_ERROR_EVT | 4824 0040h                          |
| 44h      |       32 | DMASS_RINGACC_0_RINGACC_GCFG_ERROR_LOG | 4824 0044h                          |

Table 14-15303. DMASS\_RINGACC\_0\_RINGACC\_RT Registers, Base Address=4900 0000h, Length=4194304

| Offset   |   Length | Register Name                               | DMASS0_RINGACC_0 Physical Address   |
|----------|----------|---------------------------------------------|-------------------------------------|
| 10h      |       32 | DMASS_RINGACC_0_RINGACC_RT_RINGRT_DB_J      | 4900 0010h + formula                |
| 18h      |       32 | DMASS_RINGACC_0_RINGACC_RT_RINGRT_OCC_J     | 4900 0018h + formula                |
| 1Ch      |       32 | DMASS_RINGACC_0_RINGACC_RT_RINGRT_INDX_J    | 4900 001Ch + formula                |
| 20h      |       32 | DMASS_RINGACC_0_RINGACC_RT_RINGRT_HWOCC_ J  | 4900 0020h + formula                |
| 24h      |       32 | DMASS_RINGACC_0_RINGACC_RT_RINGRT_HWINDX_ J | 4900 0024h + formula                |

Table 14-15304. DMASS\_RINGACC\_0\_RINGACC\_CFG Registers, Base Address=4980 0000h, Length=262144

| Offset   |   Length | Register Name                               | DMASS0_RINGACC_0 Physical Address   |
|----------|----------|---------------------------------------------|-------------------------------------|
| 40h      |       32 | DMASS_RINGACC_0_RINGACC_CFG_RING_BA_LO_J    | 4980 0040h + formula                |
| 44h      |       32 | DMASS_RINGACC_0_RINGACC_CFG_RING_BA_HI_J    | 4980 0044h + formula                |
| 48h      |       32 | DMASS_RINGACC_0_RINGACC_CFG_RING_SIZE_J     | 4980 0048h + formula                |
| 4Ch      |       32 | DMASS_RINGACC_0_RINGACC_CFG_RING_EVENT_J    | 4980 004Ch + formula                |
| 50h      |       32 | DMASS_RINGACC_0_RINGACC_CFG_RING_ORDERID_ J | 4980 0050h + formula                |

14.7.6.2 DMASS\_RINGACC\_0 Registers

DMASS\_RINGACC\_0 Registers

## 14.7.6.2.1 DMASS\_RINGACC\_0\_RINGACC\_GCFG\_REVISION Register

## 14.7.6.2.1.1 DMASS\_RINGACC\_0\_RINGACC\_GCFG\_REVISION Register (Offset = 0h) [reset = 663C0101h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-15305. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_RINGACC_0 | 4824 0000h         |

## Figure 14-7577. DMASS\_RINGACC\_0\_RINGACC\_GCFG\_REVISION Name Register

| 31        | 30    | 29     | 28     | 27    | 26            | 25    | 24     |
|-----------|-------|--------|--------|-------|---------------|-------|--------|
| MODID     | MODID | MODID  | MODID  | MODID | MODID         | MODID | MODID  |
| 22        | 22    | 22     | 22     | 22    | 22            | 22    | 22     |
| 21        | 21    | 21     | 21     | 21    | 21            | 21    | 21     |
| 23 20     | 19    | 18     | 17     | 16    | MODID R 663Ch | 14    | 13     |
| 12        | 12    | 12     | 12     | 12    | 12            | 12    | 12     |
| 11        | 11    | 11     | 11     | 11    | 11            | 11    | 11     |
| 10        | 10    | 10     | 10     | 10    | 10            | 10    | 10     |
| 15 9      | 8     | REVRTL | REVMAJ |       | R             | R     |        |
| 1h        | 1h    | 1h     | 1h     | 1h    |               |       |        |
| 7 6 5     | 3     |        |        | 1     |               | 4     |        |
|           |       |        |        |       | 2             | 0     | REVMIN |
| R R 0h 1h |       |        |        |       |               |       |        |

## Table 14-15306. DMASS\_RINGACC\_0\_RINGACC\_GCFG\_REVISION Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                        |
|-------|---------|--------|---------|--------------------------------------------------------------------|
| 31:16 | MODID   | R      | 663Ch   | Module ID field Reset Source: srst_n                               |
| 15:11 | REVRTL  | R      | 0h      | RTL revision. Will vary depending on release. Reset Source: srst_n |
| 10:8  | REVMAJ  | R      | 1h      | Major revision Reset Source: srst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: srst_n                                        |
| 5:0   | REVMIN  | R      | 1h      | Minor revision Reset Source: srst_n                                |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.7.6.2.2 DMASS\_RINGACC\_0\_RINGACC\_GCFG\_TRACE\_CTL Register

## 14.7.6.2.2.1 DMASS\_RINGACC\_0\_RINGACC\_GCFG\_TRACE\_CTL Register (Offset = 10h) [reset = 0h]

Trace Control Register

Return to Summary Table

## Table 14-15307. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_RINGACC_0 | 4824 0010h         |

Figure 14-7578. DMASS\_RINGACC\_0\_RINGACC\_GCFG\_TRACE\_CTL Name Register

| 31       | 30         | 29       | 28       | 27       | 26       | 25    | 24    |
|----------|------------|----------|----------|----------|----------|-------|-------|
| EN       | ALL_QUEUES | MSG      |          |          | RESERVED |       |       |
| R/W      | R/W        | R/W      |          |          | NONE     |       |       |
| 0h       | 0h         | 0h       |          |          | 0h       |       |       |
| 23       | 22         | 21       | 20       | 19       | 18       | 17    | 16    |
| RESERVED | RESERVED   | RESERVED | RESERVED | RESERVED |          |       |       |
| NONE     | NONE       | NONE     | NONE     | NONE     |          |       |       |
| 0h       | 0h         | 0h       | 0h       | 0h       |          |       |       |
| 15       | 14         | 13       | 12       | 11       | 10       | 9     | 8     |
| QUEUE    | QUEUE      | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE | QUEUE |
| R/W      | R/W        | R/W      | R/W      | R/W      |          |       |       |
| 0h       | 0h         | 0h       | 0h       | 0h       |          |       |       |
| 7        | 6          | 5        | 4        | 3        | 2        | 1     | 0     |
| QUEUE    | QUEUE      | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE | QUEUE |
| R/W      | R/W        | R/W      | R/W      | R/W      | R/W      | R/W   | R/W   |
| 0h       | 0h         | 0h       | 0h       | 0h       | 0h       | 0h    | 0h    |

## Table 14-15308. DMASS\_RINGACC\_0\_RINGACC\_GCFG\_TRACE\_CTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                      |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------|
| 31    | EN         | R/W    | 0h      | Trace enable 0 = disable 1 = enable. Reset Source: srst_n                                        |
| 30    | ALL_QUEUES | R/W    | 0h      | Trace everything 0 = only the selected queue 1 = every queue. Reset Source: srst_n               |
| 29    | MSG        | R/W    | 0h      | Trace message data 0 = include only the operation 1 = include message data. Reset Source: srst_n |
| 28:16 | RESERVED   | NONE   | 0h      | Reserved                                                                                         |
| 15:0  | QUEUE      | R/W    | 0h      | Queue number when tracing a single queue. Reset Source: srst_n                                   |

## 14.7.6.2.3 DMASS\_RINGACC\_0\_RINGACC\_GCFG\_OVRFLOW Register

## 14.7.6.2.3.1 DMASS\_RINGACC\_0\_RINGACC\_GCFG\_OVRFLOW Register (Offset = 20h) [reset = 0h]

Overflow Queue Register

Return to Summary Table

## Table 14-15309. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_RINGACC_0 | 4824 0020h         |

Figure 14-7579. DMASS\_RINGACC\_0\_RINGACC\_GCFG\_OVRFLOW Name Register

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
| QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15310. DMASS\_RINGACC\_0\_RINGACC\_GCFG\_OVRFLOW Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                    |
| 15:0  | QUEUE    | R/W    | 0h      | Queue to send overflow messages. A value of 0xffff will disable the overflow function. Reset Source: srst_n |

<!-- image -->

<!-- image -->

## 14.7.6.2.4 DMASS\_RINGACC\_0\_RINGACC\_GCFG\_ERROR\_EVT Register

## 14.7.6.2.4.1 DMASS\_RINGACC\_0\_RINGACC\_GCFG\_ERROR\_EVT Register (Offset = 40h) [reset = FFFFh]

The Error Event Register is an Output Event Steering 'OES' register that specifies the event number used to denote detection of a ring memory transaction bus error.

Return to Summary Table

Table 14-15311. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_RINGACC_0 | 4824 0040h         |

## Figure 14-7580. DMASS\_RINGACC\_0\_RINGACC\_GCFG\_ERROR\_EVT Name Register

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

## Table 14-15312. DMASS\_RINGACC\_0\_RINGACC\_GCFG\_ERROR\_EVT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                               |
|-------|----------|--------|---------|-------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                  |
| 15:0  | EVT      | R/W    | FFFFh   | Event to send when detecting a bus error. |

## 14.7.6.2.5 DMASS\_RINGACC\_0\_RINGACC\_GCFG\_ERROR\_LOG Register

## 14.7.6.2.5.1 DMASS\_RINGACC\_0\_RINGACC\_GCFG\_ERROR\_LOG Register (Offset = 44h) [reset = 0h]

Error Log Register. A read of this register will clear the pending error log event and allow a new error to be captured. It does not clear the contents of this register which are only valid while the error event is pending.

Return to Summary Table

Table 14-15313. Instance Table

| Instance Name    | Physical Address   |
|------------------|--------------------|
| DMASS0_RINGACC_0 | 4824 0044h         |

## Figure 14-7581. DMASS\_RINGACC\_0\_RINGACC\_GCFG\_ERROR\_LOG Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| PUSH     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    | QUEUE    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15314. DMASS\_RINGACC\_0\_RINGACC\_GCFG\_ERROR\_LOG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                             |
|-------|----------|--------|---------|-------------------------------------------------------------------------|
| 31    | PUSH     | R      | 0h      | Bus error was caused by a push. 0 = pop. 1 = push. Reset Source: srst_n |
| 30:16 | RESERVED | NONE   | 0h      | Reserved                                                                |
| 15:0  | QUEUE    | R      | 0h      | Queue that received the bus error. Reset Source: srst_n                 |

<!-- image -->

<!-- image -->

## 14.7.6.2.6 DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_DB\_j Register

## 14.7.6.2.6.1 DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_DB\_j Register (Offset = 10h) [reset = 0h]

The Ring N Doorbell Register is written by software to increment or decrement the number of entries on a Ring. One or more entries as specified by the entry\_cnt field can be added to a ring with a single write operation.

Return to Summary Table

Table 14-15315. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| DMASS0_RINGACC_0 | 4900 0010h + formula |

## Figure 14-7582. DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_DB\_j Name Register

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
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| ENTRY_CNT | ENTRY_CNT | ENTRY_CNT | ENTRY_CNT | ENTRY_CNT | ENTRY_CNT | ENTRY_CNT | ENTRY_CNT |
| NA/W      | NA/W      | NA/W      | NA/W      | NA/W      | NA/W      | NA/W      | NA/W      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-15316. DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_DB\_j Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                        |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                           |
| 7:0   | ENTRY_CNT | NA/W   | 0h      | Signed number of entries by which to increment the ring occupancy. For normal Tx Ring operation, this value should be a positive number. This occ value for the ring is increased by this value each time the doorbell register is written (occ absolute value will increase or decrease based on the sign of the ENTRY_CNT). Reset Source: srst_n |

## 14.7.6.2.7 DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_OCC\_j Register

## 14.7.6.2.7.1 DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_OCC\_j Register (Offset = 18h) [reset = 0h]

The Ring N Occupancy Register can be read by software to determine the total number of valid entries on a ring. The contents of each of these registers are unary ORed in order to create a pending signal for the ring which can be used for triggering hardware operations and/or for generating interrupts to the host.

Return to Summary Table

Table 14-15317. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| DMASS0_RINGACC_0 | 4900 0018h + formula |

Figure 14-7583. DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_OCC\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|          | RESERVED |          |          |          | OCC      |          |          |
|          | NONE     |          |          |          | R/NA     |          |          |
|          | 0h       |          |          |          | 0h       |          |          |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| OCC      | OCC      | OCC      | OCC      | OCC      | OCC      | OCC      | OCC      |
| R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| OCC      | OCC      | OCC      | OCC      | OCC      | OCC      | OCC      | OCC      |
| R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15318. DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_OCC\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                          |
| 20:0  | OCC      | R/NA   | 0h      | Total number of valid entries on the ring. This value is generally intended to be incremented by doorbell pokes from software and is decremented by the DMA engine as entries are completed. Reset Source: srst_n |

<!-- image -->

<!-- image -->

## 14.7.6.2.8 DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_INDX\_j Register

## 14.7.6.2.8.1 DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_INDX\_j Register (Offset = 1Ch) [reset = 0h]

The Ring N Current Index Register can be read by software for debug purposes to determine the current SW read index for the Ring for the channel.

Return to Summary Table

Table 14-15319. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| DMASS0_RINGACC_0 | 4900 001Ch + formula |

## Figure 14-7584. DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_INDX\_j Name Register

| 31         | 30       | 29           | 28       | 27       | 26       | 25       | 24       |
|------------|----------|--------------|----------|----------|----------|----------|----------|
| RESERVED   | RESERVED | RESERVED     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22         | 22       | 22           | 22       | 22       | 22       | 22       | 22       |
| 21         | 21       | 21           | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE | 19       | 18           | 17       | 16       | RESERVED | INDX     | R/NA     |
| 0h         | 0h       | 0h           | 0h       |          | 15       | 15       | 15       |
|            |          |              |          | 14       | 13       | 10       | 8        |
|            |          |              |          | 12       | 11       | 11       | 11       |
|            | 9        | INDX R/NA 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2          | 2        | 2            | 2        | 2        | 2        | 2        | 2        |
| 1          | 1        | 1            | 1        | 1        | 0h       | 0h       | 0h       |

## Table 14-15320. DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_INDX\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                            |
| 19:0  | INDX     | R/NA   | 0h      | Current SW owned read index for the ring. This value is initialized to 0 when the ring is set up and will be incremented by SW each time SW processes a ring entry. When the index is incremented to a value equal to the size field in the Ring Size Register for the ring the index will be reset back to 0. Reset Source: srst_n |

## 14.7.6.2.9 DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_HWOCC\_j Register

## 14.7.6.2.9.1 DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_HWOCC\_j Register (Offset = 20h) [reset = 0h]

The Ring N Hardware Occupancy Register contains the early increment/decrement version of the the total number of valid entries on a ring. The contents of each of these registers are unary ORed in order to create a pending signal for the ring which can be used for triggering hardware operations and/or for generating interrupts to the host.

Return to Summary Table

Table 14-15321. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| DMASS0_RINGACC_0 | 4900 0020h + formula |

Figure 14-7585. DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_HWOCC\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|          | RESERVED |          |          |          | OCC      |          |          |
|          | NONE     |          |          |          | R/NA     |          |          |
|          | 0h       |          |          |          | 0h       |          |          |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| OCC      | OCC      | OCC      | OCC      | OCC      | OCC      | OCC      | OCC      |
| R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| OCC      | OCC      | OCC      | OCC      | OCC      | OCC      | OCC      | OCC      |
| R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     | R/NA     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15322. DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_HWOCC\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                          |
| 20:0  | OCC      | R/NA   | 0h      | Total number of valid entries on the ring. This value is generally intended to be incremented by doorbell pokes from software and is decremented by the DMA engine as entries are completed. Reset Source: srst_n |

<!-- image -->

<!-- image -->

14.7.6.2.10 DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_HWINDX\_j Register

## 14.7.6.2.10.1 DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_HWINDX\_j Register (Offset = 24h) [reset = 0h]

The Ring N Current Index Register can be read by software for debug purposes to determine the current HW read index for the Ring for the channel.

Return to Summary Table

Table 14-15323. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| DMASS0_RINGACC_0 | 4900 0024h + formula |

## Figure 14-7586. DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_HWINDX\_j Name Register

| 31         | 30       | 29           | 28       | 27       | 26       | 25       | 24       |
|------------|----------|--------------|----------|----------|----------|----------|----------|
| RESERVED   | RESERVED | RESERVED     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22         | 22       | 22           | 22       | 22       | 22       | 22       | 22       |
| 21         | 21       | 21           | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE | 19       | 18           | 17       | 16       | RESERVED | INDX     | R/NA     |
| 0h         | 0h       | 0h           | 0h       |          | 15       | 15       | 15       |
|            |          |              |          | 14       | 13       | 10       | 8        |
|            |          |              |          | 12       | 11       | 11       | 11       |
|            | 9        | INDX R/NA 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2          | 2        | 2            | 2        | 2        | 2        | 2        | 2        |
| 1          | 1        | 1            | 1        | 1        | 0h       | 0h       | 0h       |

## Table 14-15324. DMASS\_RINGACC\_0\_RINGACC\_RT\_RINGRT\_HWINDX\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                            |
| 19:0  | INDX     | R/NA   | 0h      | Current HW owned read index for the ring. This value is initialized to 0 when the ring is set up and will be incremented by HW each time HW processes a ring entry. When the index is incremented to a value equal to the size field in the Ring Size Register for the ring the index will be reset back to 0. Reset Source: srst_n |

## 14.7.6.2.11 DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_BA\_LO\_j Register

## 14.7.6.2.11.1 DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_BA\_LO\_j Register (Offset = 40h) [reset = 0h]

The Tx Ring Base Address Lo Register contains the 32 LSBs of the base address for the ring which is used to hand off pending work for the channel from the Host. The base address must be aligned to the element size of the ring, or to double the element size of the ring if the qmode is CREDENTIALS or QM modes. A write to this register will reset the associated ring to clear the occupancies and reset the pointers.

Return to Summary Table

Table 14-15325. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| DMASS0_RINGACC_0 | 4980 0040h + formula |

Figure 14-7587. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_BA\_LO\_j Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO | ADDR_LO |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15326. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_BA\_LO\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                      |
|-------|---------|--------|---------|--------------------------------------------------|
| 31:0  | ADDR_LO | R/W    | 0h      | Tx Ring base address (LSBs) Reset Source: srst_n |

<!-- image -->

<!-- image -->

## 14.7.6.2.12 DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_BA\_HI\_j Register

## 14.7.6.2.12.1 DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_BA\_HI\_j Register (Offset = 44h) [reset = 0h]

The Tx Ring Base Address Hi Register contains the 16 MSBs of the base address for the ring which is used to hand off pending work for the channel from the Host. The base address must be aligned to the element size of the ring, or to double the element size of the ring if the qmode is CREDENTIALS or QM modes. A write to this register will reset the associated ring to clear the occupancies and reset the pointers.

Return to Summary Table

Table 14-15327. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| DMASS0_RINGACC_0 | 4980 0044h + formula |

Figure 14-7588. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_BA\_HI\_j Name Register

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
| ADDR_HI  | ADDR_HI  | ADDR_HI  | ADDR_HI  | ADDR_HI  | ADDR_HI  | ADDR_HI  | ADDR_HI  |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| ADDR_HI  | ADDR_HI  | ADDR_HI  | ADDR_HI  | ADDR_HI  | ADDR_HI  | ADDR_HI  | ADDR_HI  |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15328. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_BA\_HI\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                 |
|-------|----------|--------|---------|-----------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                    |
| 15:0  | ADDR_HI  | R/W    | 0h      | Tx Ring base address (MSBs) |

## 14.7.6.2.13 DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_SIZE\_j Register

## 14.7.6.2.13.1 DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_SIZE\_j Register (Offset = 48h) [reset = 0h]

The Tx Ring Size Register contains the element size and element counts for the ring which is used to hand off pending work for the channel from the Host. A write to this register will reset the associated ring to clear the occupancies and reset the pointers.

Return to Summary Table

Table 14-15329. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| DMASS0_RINGACC_0 | 4980 0048h + formula |

Figure 14-7589. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_SIZE\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26     | 25     | 24     |
|----------|----------|----------|----------|----------|--------|--------|--------|
| QMODE    | QMODE    | RESERVED | RESERVED | RESERVED | ELSIZE | ELSIZE | ELSIZE |
| R/W      | R/W      | NONE     | NONE     | NONE     | R/W    | R/W    | R/W    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h     | 0h     | 0h     |
| 23       | 22       | 21       | 20       | 19       | 18     | 17     | 16     |
| RESERVED | RESERVED | RESERVED | SIZE     | SIZE     | SIZE   | SIZE   | SIZE   |
| NONE     | NONE     | NONE     | R/W      | R/W      | R/W    | R/W    | R/W    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h     | 0h     | 0h     |
| 15       | 14       | 13       | 12       | 11       | 10     | 9      | 8      |
| SIZE     | SIZE     | SIZE     | SIZE     | SIZE     | SIZE   | SIZE   | SIZE   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W    | R/W    | R/W    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h     | 0h     | 0h     |
| 7        | 6        | 5        | 4        | 3        | 2      | 1      | 0      |
| SIZE     | SIZE     | SIZE     | SIZE     | SIZE     | SIZE   | SIZE   | SIZE   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W    | R/W    | R/W    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h     | 0h     | 0h     |

## Table 14-15330. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_SIZE\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | QMODE    | R/W    | 0h      | Defines the mode for this ring or queue. Reset Source: srst_n 1 messaging mode when all operations are through bus accesses, allowing multiple producers or consumers. 2 credentials mode is message mode plus stores credentials with each message, requiring the ring size to be doubled to fit the credentials along with the same number of elements when using the first 2 modes. Any exposed memory should be protected by a firewall from unwanted access. |
| 29:27 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| 26:24 | ELSIZE   | R/W    | 0h      | Ring element size. This field is encoded as follows: 0 = 4 bytes 1 = 8 bytes 2 = 16 bytes 3 = 32 bytes 4 = 64 bytes 5 = 128 bytes 6 = 256 bytes 7 = RESERVED Reset Source: srst_n                                                                                                                                                                                                                                                                                 |
| 23:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

<!-- image -->

<!-- image -->

## Table 14-15330. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_SIZE\_j Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                               |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 19:0  | SIZE    | R/W    | 0h      | Tx Ring element count. This field configures the size of the ring in elements. For rings in CREDENTIALS or QM modes the size must be an even number. Reset Source: srst_n |

## 14.7.6.2.14 DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_EVENT\_j Register

## 14.7.6.2.14.1 DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_EVENT\_j Register (Offset = 4Ch) [reset = FFFFh]

The Ring Event Register is an Output Event Steering 'OES' register that specifies the event number used to denote the occurrence of an up event [empty to not-empty] or a down event [non-empty to empty] for this ring.

Return to Summary Table

Table 14-15331. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| DMASS0_RINGACC_0 | 4980 004Ch + formula |

Figure 14-7590. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_EVENT\_j Name Register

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

## Table 14-15332. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_EVENT\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                       |
| 15:0  | EVT      | R/W    | FFFFh   | Defines the event for this ring or queue. Reset Source: srst_n |

<!-- image -->

<!-- image -->

14.7.6.2.15 DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_ORDERID\_j Register

## 14.7.6.2.15.1 DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_ORDERID\_j Register (Offset = 50h) [reset = 0h]

The Ring OrderID Register contains the bus orderid value for the ring memory access.

Return to Summary Table

Table 14-15333. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| DMASS0_RINGACC_0 | 4980 0050h + formula |

Figure 14-7591. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_ORDERID\_j Name Register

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

## Table 14-15334. DMASS\_RINGACC\_0\_RINGACC\_CFG\_RING\_ORDERID\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                       |
| 4     | REPLACE  | R/W    | 0h      | Indicates to replace the bus orderid value for this ring or queue with the orderid MMR field. This allows control over the orderid value when it must be restricted due to the topology for QoS reasons. 0 = bypass and use the orderid from the source transaction for the destination transaction. 1 = use the orderid MMR field value for the destination transaction. Reset Source: srst_n |
| 3:0   | ORDERID  | R/W    | 0h      | Defines the bus orderid value for this ring or queue. Reset Source: srst_n                                                                                                                                                                                                                                                                                                                     |