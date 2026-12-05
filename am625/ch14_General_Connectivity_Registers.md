<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.1.1.2.111 MCASP\_RFIFOSTS Register

## 14.8.1.1.2.111.1 MCASP\_RFIFOSTS Register (Offset = 100Ch) [reset = 0h]

Return to Summary Table

Table 14-15623. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 100Ch         |
| MCASP1          | 02B1 100Ch         |
| MCASP2          | 02B2 100Ch         |

## Figure 14-7733. MCASP\_RFIFOSTS Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 | RESERVED130 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RLVL        | RLVL        | RLVL        | RLVL        | RLVL        | RLVL        | RLVL        | RLVL        |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15624. MCASP\_RFIFOSTS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                    |
|-------|-------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED130 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                |
| 7:0   | RLVL        | R      | 0h      | Read level [read-only]. Number of 32 bit words currently in the Read FIFO. 40h = 3 to 64 words currently in Read FIFO from 3h to 40h. FFh = Reserved from 41h to FFh. 0 0 words currently in Read FIFO. 1 1 word currently in Read FIFO. 2 2 words currently in Read FIFO. 3 3 to 64 words currently in Read FIFO from 3h to 40h. 65 Reserved from 41h to FFh. |

## 14.8.2 General Connectivity Registers

## 14.8.2.1 GPIO

## GPIO

14.8.2.1.1 GPIO Summaries

## GPIO Summaries

Table 14-15625. GPIO Registers, Base Address=0060 0000h, Length=256

| Offset   | Length                 | Register Name   | GPIO0 Physical Address GPIO1 Physical   | MCU_GPIO0 Physical Address   |
|----------|------------------------|-----------------|-----------------------------------------|------------------------------|
| 0h       | 32                     | GPIO_PID        | 0060 0000h 0060 1000h                   | 0420 1000h                   |
| 4h       | 32 GPIO_PCR            | 0060 0004h      | 0060 1004h                              | 0420 1004h                   |
| 8h       | 32 GPIO_BINTEN         | 0060 0008h      | 0060 1008h                              | 0420 1008h                   |
| 10h      | 32 GPIO_DIR01          | 0060 0010h      | 0060 1010h                              | 0420 1010h                   |
| 14h      | 32 GPIO_OUT_DATA01     | 0060 0014h      | 0060 1014h                              | 0420 1014h                   |
| 18h      | 32 GPIO_SET_DATA01     | 0060 0018h      | 0060 1018h                              | 0420 1018h                   |
| 1Ch      | 32 GPIO_CLR_DATA01     | 0060 001Ch      | 0060 101Ch                              | 0420 101Ch                   |
| 20h      | 32 GPIO_IN_DATA01      | 0060 0020h      | 0060 1020h                              | 0420 1020h                   |
| 24h      | 32 GPIO_SET_RIS_TRIG01 | 0060 0024h      | 0060 1024h                              | 0420 1024h                   |
| 28h      | 32 GPIO_CLR_RIS_TRIG01 | 0060 0028h      | 0060 1028h                              | 0420 1028h                   |
| 2Ch      | 32 GPIO_SET_FAL_TRIG01 | 0060 002Ch      | 0060 102Ch                              | 0420 102Ch                   |
| 30h      | 32 GPIO_CLR_FAL_TRIG01 | 0060 0030h      | 0060 1030h                              | 0420 1030h                   |
| 34h      | 32 GPIO_INTSTAT01      | 0060 0034h      | 0060 1034h                              | 0420 1034h                   |
| 38h      | 32 GPIO_DIR23          | 0060 0038h      | 0060 1038h                              | 0420 1038h                   |
| 3Ch      | 32 GPIO_OUT_DATA23     | 0060 003Ch      | 0060 103Ch                              | 0420 103Ch                   |
| 40h      | 32 GPIO_SET_DATA23     | 0060 0040h      | 0060 1040h                              | 0420 1040h                   |
| 44h      | 32 GPIO_CLR_DATA23     | 0060 0044h      | 0060 1044h                              | 0420 1044h                   |
| 48h      | 32 GPIO_IN_DATA23      | 0060 0048h      | 0060 1048h                              | 0420 1048h                   |
| 4Ch      | 32 GPIO_SET_RIS_TRIG23 | 0060 004Ch      | 0060 104Ch                              | 0420 104Ch                   |
| 50h      | 32 GPIO_CLR_RIS_TRIG23 | 0060 0050h      | 0060 1050h                              | 0420 1050h                   |
| 54h      | 32 GPIO_SET_FAL_TRIG23 | 0060 0054h      | 0060 1054h                              | 0420 1054h                   |
| 58h      | 32 GPIO_CLR_FAL_TRIG23 | 0060 0058h      | 0060 1058h                              | 0420 1058h                   |
| 5Ch      | 32 GPIO_INTSTAT23      | 0060 005Ch      | 0060 105Ch                              | 0420 105Ch                   |
| 60h      | 32 GPIO_DIR45          | 0060 0060h      | 0060 1060h                              | 0420 1060h                   |
| 64h      | 32 GPIO_OUT_DATA45     | 0060 0064h      | 0060 1064h                              | 0420 1064h                   |
| 68h      | 32 GPIO_SET_DATA45     | 0060 0068h      | 0060 1068h                              | 0420 1068h                   |
| 6Ch      | 32 GPIO_CLR_DATA45     | 0060 006Ch      | 0060 106Ch                              | 0420 106Ch                   |
| 70h      | 32 GPIO_IN_DATA45      | 0060 0070h      | 0060 1070h                              | 0420 1070h                   |
| 74h      | 32 GPIO_SET_RIS_TRIG45 | 0060 0074h      | 0060 1074h                              | 0420 1074h                   |
| 78h      | 32 GPIO_CLR_RIS_TRIG45 | 0060 0078h      | 0060 1078h                              | 0420 1078h                   |
| 7Ch      | 32 GPIO_SET_FAL_TRIG45 | 0060 007Ch      | 0060 107Ch                              | 0420 107Ch                   |
| 80h      | 32 GPIO_CLR_FAL_TRIG45 | 0060 0080h      | 0060 1080h                              | 0420 1080h                   |
| 84h      | 32 GPIO_INTSTAT45      | 0060 0084h      | 0060 1084h                              | 0420 1084h                   |
| 88h      | 32 GPIO_DIR67          | 0060 0088h      | 0060 1088h                              | 0420 1088h                   |
| 8Ch      | 32 GPIO_OUT_DATA67     | 0060 008Ch      | 0060 108Ch                              | 0420 108Ch                   |
| 90h      | 32 GPIO_SET_DATA67     | 0060 0090h      | 0060 1090h                              | 0420 1090h                   |
| 94h      | 32 GPIO_CLR_DATA67     | 0060 0094h      | 0060 1094h                              | 0420 1094h                   |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15625. GPIO Registers, Base Address=0060 0000h, Length=256 (continued)

| Offset   |   Length | Register Name       | GPIO0 Physical Address   | GPIO1 Physical Address   | MCU_GPIO0 Physical Address   |
|----------|----------|---------------------|--------------------------|--------------------------|------------------------------|
| 9Ch      |       32 | GPIO_SET_RIS_TRIG67 | 0060 009Ch               | 0060 109Ch               | 0420 109Ch                   |
| A0h      |       32 | GPIO_CLR_RIS_TRIG67 | 0060 00A0h               | 0060 10A0h               | 0420 10A0h                   |
| A4h      |       32 | GPIO_SET_FAL_TRIG67 | 0060 00A4h               | 0060 10A4h               | 0420 10A4h                   |
| A8h      |       32 | GPIO_CLR_FAL_TRIG67 | 0060 00A8h               | 0060 10A8h               | 0420 10A8h                   |
| ACh      |       32 | GPIO_INTSTAT67      | 0060 00ACh               | 0060 10ACh               | 0420 10ACh                   |
| B0h      |       32 | GPIO_DIR8           | 0060 00B0h               | 0060 10B0h               | 0420 10B0h                   |
| B4h      |       32 | GPIO_OUT_DATA8      | 0060 00B4h               | 0060 10B4h               | 0420 10B4h                   |
| B8h      |       32 | GPIO_SET_DATA8      | 0060 00B8h               | 0060 10B8h               | 0420 10B8h                   |
| BCh      |       32 | GPIO_CLR_DATA8      | 0060 00BCh               | 0060 10BCh               | 0420 10BCh                   |
| C0h      |       32 | GPIO_IN_DATA8       | 0060 00C0h               | 0060 10C0h               | 0420 10C0h                   |
| C4h      |       32 | GPIO_SET_RIS_TRIG8  | 0060 00C4h               | 0060 10C4h               | 0420 10C4h                   |
| C8h      |       32 | GPIO_CLR_RIS_TRIG8  | 0060 00C8h               | 0060 10C8h               | 0420 10C8h                   |
| CCh      |       32 | GPIO_SET_FAL_TRIG8  | 0060 00CCh               | 0060 10CCh               | 0420 10CCh                   |
| D0h      |       32 | GPIO_CLR_FAL_TRIG8  | 0060 00D0h               | 0060 10D0h               | 0420 10D0h                   |
| D4h      |       32 | GPIO_INTSTAT8       | 0060 00D4h               | 0060 10D4h               | 0420 10D4h                   |

14.8.2.1.2 GPIO Registers

GPIO Registers

## 14.8.2.1.2.1 GPIO\_PID Register

## 14.8.2.1.2.1.1 GPIO\_PID Register (Offset = 0h) [reset = 44832905h]

GPIO Periperal ID Register

Return to Summary Table

Table 14-15626. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0000h         |
| GPIO1           | 0060 1000h         |
| MCU_GPIO0       | 0420 1000h         |

## Figure 14-7734. GPIO\_PID Name Register

| 31     | 30     | 29       | 28       | 27    | 26    | 25    | 24    |
|--------|--------|----------|----------|-------|-------|-------|-------|
| SCHEME | SCHEME | RESERVED | RESERVED | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R        | R        | R     | R     | R     | R     |
| 1h     | 1h     | 0h       | 0h       | 483h  | 483h  | 483h  | 483h  |
| 23     | 22     | 21       | 20       | 19    | 18    | 17    | 16    |
| FUNC   | FUNC   | FUNC     | FUNC     | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R        | R        | R     | R     | R     | R     |
| 483h   | 483h   | 483h     | 483h     | 483h  | 483h  | 483h  | 483h  |
| 15     | 14     | 13       | 12       | 11    | 10    | 9     | 8     |
|        |        | RTL      |          |       |       | MAJOR |       |
|        |        | R        |          |       |       | R     |       |
|        |        | 5h       |          |       |       | 1h    |       |
| 7      | 6      | 5        | 4        | 3     | 2     | 1     | 0     |
| CUSTOM | CUSTOM | MINOR    | MINOR    | MINOR | MINOR | MINOR | MINOR |
| R      | R      | R        | R        | R     | R     | R     | R     |
| 0h     | 0h     | 5h       | 5h       | 5h    | 5h    | 5h    | 5h    |

## Table 14-15627. GPIO\_PID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                               |
|-------|----------|--------|---------|-----------------------------------------------------------|
| 31:30 | SCHEME   | R      | 1h      | Current scheme Reset Source: mod_g_srst_n                 |
| 29:28 | RESERVED | R      | 0h      | RESERVED                                                  |
| 27:16 | FUNC     | R      | 483h    | Function code assigned to TCP3 Reset Source: mod_g_srst_n |
| 15:11 | RTL      | R      | 5h      | RTL Version R code Reset Source: mod_g_srst_n             |
| 10:8  | MAJOR    | R      | 1h      | Major revision X code Reset Source: mod_g_srst_n          |
| 7:6   | CUSTOM   | R      | 0h      | Custom version code Reset Source: mod_g_srst_n            |
| 5:0   | MINOR    | R      | 5h      | Minor revision Y code Reset Source: mod_g_srst_n          |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.2 GPIO\_PCR Register

## 14.8.2.1.2.2.1 GPIO\_PCR Register (Offset = 4h) [reset = 1h]

Peripheral Control Register

Return to Summary Table

## Table 14-15628. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0004h         |
| GPIO1           | 0060 1004h         |
| MCU_GPIO0       | 0420 1004h         |

## Figure 14-7735. GPIO\_PCR Name Register

| 31               | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|------------------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22               | 22       | 22       | 22       | 22       | 22       | 22       | 22       |
| 21               | 21       | 21       | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE 0h 15 | 19       | 18       | 17       | 16       | RESERVED | 14       | 13       |
| 12               | 12       | 12       | 12       | 12       | 12       | 12       | 12       |
| 11               | 11       | 11       | 11       | 11       | 11       | 11       | 11       |
| 10               | 10       | 10       | 10       | 10       | 10       | 10       | 10       |
| 9 NONE 0h 7      | 8        | RESERVED | 6        | 5        | 4        | 3        | 2        |
| 1                | 1        | 1        | 1        | 1        | 1        | 1        | 1        |
| 0                | 0        | 0        | 0        | 0        | 0        | 0        | 0        |
| RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| FREE             | NONE     | R        | R        | SOFT 0h  | 0h       | 1h       |          |

## Table 14-15629. GPIO\_PCR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                                                                                          |
| 1     | SOFT     | R      | 0h      | Used in conjunction with FREE bit to determine the emulation suspend mode. Reset Source: mod_g_srst_n             |
| 0     | FREE     | R      | 1h      | For GPIO, the FREE bit is fixed at 1, which means GPIO runs free in emulation suspend. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.3 GPIO\_BINTEN Register

## 14.8.2.1.2.3.1 GPIO\_BINTEN Register (Offset = 8h) [reset = 0h]

Bit Interrupt Enable Register

Return to Summary Table

## Table 14-15630. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0008h         |
| GPIO1           | 0060 1008h         |
| MCU_GPIO0       | 0420 1008h         |

## Figure 14-7736. GPIO\_BINTEN Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| EN       | EN       | EN       | EN       | EN       | EN       | EN       | EN       |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| EN       | EN       | EN       | EN       | EN       | EN       | EN       | EN       |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15631. GPIO\_BINTEN Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                    |
|-------|----------|--------|---------|--------------------------------------------------------------------------------|
| 31:16 | RESERVED | R      | 0h      | RESERVED                                                                       |
| 15:0  | EN       | R/W    | 0h      | Per bank interrupt enable. 0 = disable, 1 = enable. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.4 GPIO\_DIR01 Register

## 14.8.2.1.2.4.1 GPIO\_DIR01 Register (Offset = 10h) [reset = FFFFFFFFh]

Direction Register

Return to Summary Table

## Table 14-15632. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0010h         |
| GPIO1           | 0060 1010h         |
| MCU_GPIO0       | 0420 1010h         |

## Figure 14-7737. GPIO\_DIR01 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| DIR1  | DIR1  | DIR1  | DIR1  | DIR1  | DIR1  | DIR1  | DIR1  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| DIR1  | DIR1  | DIR1  | DIR1  | DIR1  | DIR1  | DIR1  | DIR1  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| DIR0  | DIR0  | DIR0  | DIR0  | DIR0  | DIR0  | DIR0  | DIR0  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| DIR0  | DIR0  | DIR0  | DIR0  | DIR0  | DIR0  | DIR0  | DIR0  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |

## Table 14-15633. GPIO\_DIR01 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                      |
|-------|---------|--------|---------|----------------------------------------------------------------------------------|
| 31:16 | DIR1    | R/W    | FFFFh   | Direction of GPIO bank 1 bits, 0 = output, 1 = input. Reset Source: mod_g_srst_n |
| 15:0  | DIR0    | R/W    | FFFFh   | Direction of GPIO bank 0 bits, 0 = output, 1 = input. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.5 GPIO\_OUT\_DATA01 Register

## 14.8.2.1.2.5.1 GPIO\_OUT\_DATA01 Register (Offset = 14h) [reset = 0h]

Output Drive State Register

Return to Summary Table

## Table 14-15634. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0014h         |
| GPIO1           | 0060 1014h         |
| MCU_GPIO0       | 0420 1014h         |

## Figure 14-7738. GPIO\_OUT\_DATA01 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| OUT1 | OUT1 | OUT1 | OUT1 | OUT1 | OUT1 | OUT1 | OUT1 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| OUT1 | OUT1 | OUT1 | OUT1 | OUT1 | OUT1 | OUT1 | OUT1 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| OUT0 | OUT0 | OUT0 | OUT0 | OUT0 | OUT0 | OUT0 | OUT0 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| OUT0 | OUT0 | OUT0 | OUT0 | OUT0 | OUT0 | OUT0 | OUT0 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15635. GPIO\_OUT\_DATA01 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | OUT1    | R/W    | 0h      | Output drive state of GPIO bank 1 bits, does not affect operation when it is configured as input. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | OUT0    | R/W    | 0h      | Output drive state of GPIO bank 0 bits, does not affect operation when it is configured as input. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

## 14.8.2.1.2.6 GPIO\_SET\_DATA01 Register

## 14.8.2.1.2.6.1 GPIO\_SET\_DATA01 Register (Offset = 18h) [reset = 0h]

Set Output Drive State Register

Return to Summary Table

## Table 14-15636. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0018h         |
| GPIO1           | 0060 1018h         |
| MCU_GPIO0       | 0420 1018h         |

## Figure 14-7739. GPIO\_SET\_DATA01 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SET1   | SET1   | SET1   | SET1   | SET1   | SET1   | SET1   | SET1   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| SET1   | SET1   | SET1   | SET1   | SET1   | SET1   | SET1   | SET1   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| SET0   | SET0   | SET0   | SET0   | SET0   | SET0   | SET0   | SET0   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| SET0   | SET0   | SET0   | SET0   | SET0   | SET0   | SET0   | SET0   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15637. GPIO\_SET\_DATA01 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                      |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | SET1    | R/W1TS | 0h      | Writing 1 sets the output drive state of GPIO bank 1 bits. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | SET0    | R/W1TS | 0h      | Writing 1 sets the output drive state of GPIO bank 0 bits. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.7 GPIO\_CLR\_DATA01 Register

## 14.8.2.1.2.7.1 GPIO\_CLR\_DATA01 Register (Offset = 1Ch) [reset = 0h]

Clear Output Drive State Register

Return to Summary Table

## Table 14-15638. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 001Ch         |
| GPIO1           | 0060 101Ch         |
| MCU_GPIO0       | 0420 101Ch         |

## Figure 14-7740. GPIO\_CLR\_DATA01 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| CLR1   | CLR1   | CLR1   | CLR1   | CLR1   | CLR1   | CLR1   | CLR1   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| CLR1   | CLR1   | CLR1   | CLR1   | CLR1   | CLR1   | CLR1   | CLR1   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| CLR0   | CLR0   | CLR0   | CLR0   | CLR0   | CLR0   | CLR0   | CLR0   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CLR0   | CLR0   | CLR0   | CLR0   | CLR0   | CLR0   | CLR0   | CLR0   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15639. GPIO\_CLR\_DATA01 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                            |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31:16 | CLR1    | R/W1TC | 0h      | Writing 1 clears the output drive state of GPIO. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | CLR0    | R/W1TC | 0h      | Writing 1 clears the output drive state of GPIO. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.8 GPIO\_IN\_DATA01 Register

## 14.8.2.1.2.8.1 GPIO\_IN\_DATA01 Register (Offset = 20h) [reset = 0h]

Bank Status Register

Return to Summary Table

## Table 14-15640. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0020h         |
| GPIO1           | 0060 1020h         |
| MCU_GPIO0       | 0420 1020h         |

## Figure 14-7741. GPIO\_IN\_DATA01 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| IN1  | IN1  | IN1  | IN1  | IN1  | IN1  | IN1  | IN1  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| IN1  | IN1  | IN1  | IN1  | IN1  | IN1  | IN1  | IN1  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| IN0  | IN0  | IN0  | IN0  | IN0  | IN0  | IN0  | IN0  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| IN0  | IN0  | IN0  | IN0  | IN0  | IN0  | IN0  | IN0  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15641. GPIO\_IN\_DATA01 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                            |
|-------|---------|--------|---------|--------------------------------------------------------|
| 31:16 | IN1     | R      | 0h      | Status of GPIO bank 1 bits. Reset Source: mod_g_srst_n |
| 15:0  | IN0     | R      | 0h      | Status of GPIO bank 0 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.9 GPIO\_SET\_RIS\_TRIG01 Register

## 14.8.2.1.2.9.1 GPIO\_SET\_RIS\_TRIG01 Register (Offset = 24h) [reset = 0h]

Set Rising Edge Detection Register

Return to Summary Table

## Table 14-15642. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0024h         |
| GPIO1           | 0060 1024h         |
| MCU_GPIO0       | 0420 1024h         |

## Figure 14-7742. GPIO\_SET\_RIS\_TRIG01 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| SETRIS1 | SETRIS1 | SETRIS1 | SETRIS1 | SETRIS1 | SETRIS1 | SETRIS1 | SETRIS1 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| SETRIS1 | SETRIS1 | SETRIS1 | SETRIS1 | SETRIS1 | SETRIS1 | SETRIS1 | SETRIS1 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| SETRIS0 | SETRIS0 | SETRIS0 | SETRIS0 | SETRIS0 | SETRIS0 | SETRIS0 | SETRIS0 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| SETRIS0 | SETRIS0 | SETRIS0 | SETRIS0 | SETRIS0 | SETRIS0 | SETRIS0 | SETRIS0 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15643. GPIO\_SET\_RIS\_TRIG01 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                              |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------|
| 31:16 | SETRIS1 | R/W1TS | 0h      | Writing 1 enables rising edge detection for GPIO bank 1 bits. Reset Source: mod_g_srst_n |
| 15:0  | SETRIS0 | R/W1TS | 0h      | Writing 1 enables rising edge detection for GPIO bank 0 bits. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.10 GPIO\_CLR\_RIS\_TRIG01 Register

## 14.8.2.1.2.10.1 GPIO\_CLR\_RIS\_TRIG01 Register (Offset = 28h) [reset = 0h]

Clear Rising Edge Detection Register

Return to Summary Table

## Table 14-15644. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0028h         |
| GPIO1           | 0060 1028h         |
| MCU_GPIO0       | 0420 1028h         |

## Figure 14-7743. GPIO\_CLR\_RIS\_TRIG01 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| CLRRIS1 | CLRRIS1 | CLRRIS1 | CLRRIS1 | CLRRIS1 | CLRRIS1 | CLRRIS1 | CLRRIS1 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| CLRRIS1 | CLRRIS1 | CLRRIS1 | CLRRIS1 | CLRRIS1 | CLRRIS1 | CLRRIS1 | CLRRIS1 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| CLRRIS0 | CLRRIS0 | CLRRIS0 | CLRRIS0 | CLRRIS0 | CLRRIS0 | CLRRIS0 | CLRRIS0 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| CLRRIS0 | CLRRIS0 | CLRRIS0 | CLRRIS0 | CLRRIS0 | CLRRIS0 | CLRRIS0 | CLRRIS0 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15645. GPIO\_CLR\_RIS\_TRIG01 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                             |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------|
| 31:16 | CLRRIS1 | R/W1TC | 0h      | Writing 1 clears rising edge detection for GPIO bank 1 bits. Reset Source: mod_g_srst_n |
| 15:0  | CLRRIS0 | R/W1TC | 0h      | Writing 1 clears rising edge detection for GPIO bank 0 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.11 GPIO\_SET\_FAL\_TRIG01 Register

## 14.8.2.1.2.11.1 GPIO\_SET\_FAL\_TRIG01 Register (Offset = 2Ch) [reset = 0h]

Set Falling Edge Detection Register

Return to Summary Table

## Table 14-15646. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 002Ch         |
| GPIO1           | 0060 102Ch         |
| MCU_GPIO0       | 0420 102Ch         |

## Figure 14-7744. GPIO\_SET\_FAL\_TRIG01 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| SETFAL1 | SETFAL1 | SETFAL1 | SETFAL1 | SETFAL1 | SETFAL1 | SETFAL1 | SETFAL1 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| SETFAL1 | SETFAL1 | SETFAL1 | SETFAL1 | SETFAL1 | SETFAL1 | SETFAL1 | SETFAL1 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| SETFAL0 | SETFAL0 | SETFAL0 | SETFAL0 | SETFAL0 | SETFAL0 | SETFAL0 | SETFAL0 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| SETFAL0 | SETFAL0 | SETFAL0 | SETFAL0 | SETFAL0 | SETFAL0 | SETFAL0 | SETFAL0 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15647. GPIO\_SET\_FAL\_TRIG01 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
| 31:16 | SETFAL1 | R/W1TS | 0h      | Writing 1 enables falling edge detection for for GPIO bank 1 bits. Reset Source: mod_g_srst_n |
| 15:0  | SETFAL0 | R/W1TS | 0h      | Writing 1 enables falling edge detection for for GPIO bank 0 bits. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.12 GPIO\_CLR\_FAL\_TRIG01 Register

## 14.8.2.1.2.12.1 GPIO\_CLR\_FAL\_TRIG01 Register (Offset = 30h) [reset = 0h]

Clear Falling Edge Detection Register

Return to Summary Table

## Table 14-15648. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0030h         |
| GPIO1           | 0060 1030h         |
| MCU_GPIO0       | 0420 1030h         |

## Figure 14-7745. GPIO\_CLR\_FAL\_TRIG01 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| CLRFAL1 | CLRFAL1 | CLRFAL1 | CLRFAL1 | CLRFAL1 | CLRFAL1 | CLRFAL1 | CLRFAL1 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| CLRFAL1 | CLRFAL1 | CLRFAL1 | CLRFAL1 | CLRFAL1 | CLRFAL1 | CLRFAL1 | CLRFAL1 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| CLRFAL0 | CLRFAL0 | CLRFAL0 | CLRFAL0 | CLRFAL0 | CLRFAL0 | CLRFAL0 | CLRFAL0 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| CLRFAL0 | CLRFAL0 | CLRFAL0 | CLRFAL0 | CLRFAL0 | CLRFAL0 | CLRFAL0 | CLRFAL0 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15649. GPIO\_CLR\_FAL\_TRIG01 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                  |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------|
| 31:16 | CLRFAL1 | R/W1TC | 0h      | Writing 1 clears falling edge detection for for GPIO bank 1 bits. Reset Source: mod_g_srst_n |
| 15:0  | CLRFAL0 | R/W1TC | 0h      | Writing 1 clears falling edge detection for for GPIO bank 0 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.13 GPIO\_INTSTAT01 Register

## 14.8.2.1.2.13.1 GPIO\_INTSTAT01 Register (Offset = 34h) [reset = 0h]

Bank Interrupt Status Register

Return to Summary Table

## Table 14-15650. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0034h         |
| GPIO1           | 0060 1034h         |
| MCU_GPIO0       | 0420 1034h         |

## Figure 14-7746. GPIO\_INTSTAT01 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| STAT1  | STAT1  | STAT1  | STAT1  | STAT1  | STAT1  | STAT1  | STAT1  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| STAT1  | STAT1  | STAT1  | STAT1  | STAT1  | STAT1  | STAT1  | STAT1  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| STAT0  | STAT0  | STAT0  | STAT0  | STAT0  | STAT0  | STAT0  | STAT0  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| STAT0  | STAT0  | STAT0  | STAT0  | STAT0  | STAT0  | STAT0  | STAT0  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15651. GPIO\_INTSTAT01 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | STAT1   | R/W1TC | 0h      | Status of GPIO bank 0 bits interrupt. Reading back 1 = interrupt occurred. 0 = interrupt hasnt occurred since last cleared. Writing 1 clears the corresponding interrupt status. Reset Source: mod_g_srst_n |
| 15:0  | STAT0   | R/W1TC | 0h      | Status of GPIO bank 0 bits interrupt. Reading back 1 = interrupt occurred. 0 = interrupt hasnt occurred since last cleared. Writing 1 clears the corresponding interrupt status. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.14 GPIO\_DIR23 Register

## 14.8.2.1.2.14.1 GPIO\_DIR23 Register (Offset = 38h) [reset = FFFFFFFFh]

Direction Register

Return to Summary Table

## Table 14-15652. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0038h         |
| GPIO1           | 0060 1038h         |
| MCU_GPIO0       | 0420 1038h         |

## Figure 14-7747. GPIO\_DIR23 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| DIR3  | DIR3  | DIR3  | DIR3  | DIR3  | DIR3  | DIR3  | DIR3  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| DIR3  | DIR3  | DIR3  | DIR3  | DIR3  | DIR3  | DIR3  | DIR3  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| DIR2  | DIR2  | DIR2  | DIR2  | DIR2  | DIR2  | DIR2  | DIR2  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| DIR2  | DIR2  | DIR2  | DIR2  | DIR2  | DIR2  | DIR2  | DIR2  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |

## Table 14-15653. GPIO\_DIR23 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                      |
|-------|---------|--------|---------|----------------------------------------------------------------------------------|
| 31:16 | DIR3    | R/W    | FFFFh   | Direction of GPIO bank 3 bits, 0 = output, 1 = input. Reset Source: mod_g_srst_n |
| 15:0  | DIR2    | R/W    | FFFFh   | Direction of GPIO bank 2 bits, 0 = output, 1 = input. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.15 GPIO\_OUT\_DATA23 Register

## 14.8.2.1.2.15.1 GPIO\_OUT\_DATA23 Register (Offset = 3Ch) [reset = 0h]

Output Drive State Register

Return to Summary Table

## Table 14-15654. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 003Ch         |
| GPIO1           | 0060 103Ch         |
| MCU_GPIO0       | 0420 103Ch         |

## Figure 14-7748. GPIO\_OUT\_DATA23 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| OUT3 | OUT3 | OUT3 | OUT3 | OUT3 | OUT3 | OUT3 | OUT3 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| OUT3 | OUT3 | OUT3 | OUT3 | OUT3 | OUT3 | OUT3 | OUT3 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| OUT2 | OUT2 | OUT2 | OUT2 | OUT2 | OUT2 | OUT2 | OUT2 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| OUT2 | OUT2 | OUT2 | OUT2 | OUT2 | OUT2 | OUT2 | OUT2 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15655. GPIO\_OUT\_DATA23 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | OUT3    | R/W    | 0h      | Output drive state of GPIO bank 3 bits, does not affect operation when it is configured as input. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | OUT2    | R/W    | 0h      | Output drive state of GPIO bank 2 bits, does not affect operation when it is configured as input. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.16 GPIO\_SET\_DATA23 Register

## 14.8.2.1.2.16.1 GPIO\_SET\_DATA23 Register (Offset = 40h) [reset = 0h]

Set Output Drive State Register

Return to Summary Table

## Table 14-15656. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0040h         |
| GPIO1           | 0060 1040h         |
| MCU_GPIO0       | 0420 1040h         |

## Figure 14-7749. GPIO\_SET\_DATA23 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SET3   | SET3   | SET3   | SET3   | SET3   | SET3   | SET3   | SET3   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| SET3   | SET3   | SET3   | SET3   | SET3   | SET3   | SET3   | SET3   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| SET2   | SET2   | SET2   | SET2   | SET2   | SET2   | SET2   | SET2   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| SET2   | SET2   | SET2   | SET2   | SET2   | SET2   | SET2   | SET2   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15657. GPIO\_SET\_DATA23 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                      |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | SET3    | R/W1TS | 0h      | Writing 1 sets the output drive state of GPIO bank 3 bits. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | SET2    | R/W1TS | 0h      | Writing 1 sets the output drive state of GPIO bank 2 bits. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.17 GPIO\_CLR\_DATA23 Register

## 14.8.2.1.2.17.1 GPIO\_CLR\_DATA23 Register (Offset = 44h) [reset = 0h]

Clear Output Drive State Register

Return to Summary Table

## Table 14-15658. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0044h         |
| GPIO1           | 0060 1044h         |
| MCU_GPIO0       | 0420 1044h         |

## Figure 14-7750. GPIO\_CLR\_DATA23 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| CLR3   | CLR3   | CLR3   | CLR3   | CLR3   | CLR3   | CLR3   | CLR3   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| CLR3   | CLR3   | CLR3   | CLR3   | CLR3   | CLR3   | CLR3   | CLR3   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| CLR2   | CLR2   | CLR2   | CLR2   | CLR2   | CLR2   | CLR2   | CLR2   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CLR2   | CLR2   | CLR2   | CLR2   | CLR2   | CLR2   | CLR2   | CLR2   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15659. GPIO\_CLR\_DATA23 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                            |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31:16 | CLR3    | R/W1TC | 0h      | Writing 1 clears the output drive state of GPIO. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | CLR2    | R/W1TC | 0h      | Writing 1 clears the output drive state of GPIO. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.18 GPIO\_IN\_DATA23 Register

## 14.8.2.1.2.18.1 GPIO\_IN\_DATA23 Register (Offset = 48h) [reset = 0h]

Bank Status Register

Return to Summary Table

## Table 14-15660. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0048h         |
| GPIO1           | 0060 1048h         |
| MCU_GPIO0       | 0420 1048h         |

## Figure 14-7751. GPIO\_IN\_DATA23 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| IN3  | IN3  | IN3  | IN3  | IN3  | IN3  | IN3  | IN3  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| IN3  | IN3  | IN3  | IN3  | IN3  | IN3  | IN3  | IN3  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| IN2  | IN2  | IN2  | IN2  | IN2  | IN2  | IN2  | IN2  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| IN2  | IN2  | IN2  | IN2  | IN2  | IN2  | IN2  | IN2  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15661. GPIO\_IN\_DATA23 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                            |
|-------|---------|--------|---------|--------------------------------------------------------|
| 31:16 | IN3     | R      | 0h      | Status of GPIO bank 3 bits. Reset Source: mod_g_srst_n |
| 15:0  | IN2     | R      | 0h      | Status of GPIO bank 2 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.19 GPIO\_SET\_RIS\_TRIG23 Register

## 14.8.2.1.2.19.1 GPIO\_SET\_RIS\_TRIG23 Register (Offset = 4Ch) [reset = 0h]

Set Rising Edge Detection Register

Return to Summary Table

## Table 14-15662. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 004Ch         |
| GPIO1           | 0060 104Ch         |
| MCU_GPIO0       | 0420 104Ch         |

## Figure 14-7752. GPIO\_SET\_RIS\_TRIG23 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| SETRIS3 | SETRIS3 | SETRIS3 | SETRIS3 | SETRIS3 | SETRIS3 | SETRIS3 | SETRIS3 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| SETRIS3 | SETRIS3 | SETRIS3 | SETRIS3 | SETRIS3 | SETRIS3 | SETRIS3 | SETRIS3 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| SETRIS2 | SETRIS2 | SETRIS2 | SETRIS2 | SETRIS2 | SETRIS2 | SETRIS2 | SETRIS2 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| SETRIS2 | SETRIS2 | SETRIS2 | SETRIS2 | SETRIS2 | SETRIS2 | SETRIS2 | SETRIS2 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15663. GPIO\_SET\_RIS\_TRIG23 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                              |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------|
| 31:16 | SETRIS3 | R/W1TS | 0h      | Writing 1 enables rising edge detection for GPIO bank 3 bits. Reset Source: mod_g_srst_n |
| 15:0  | SETRIS2 | R/W1TS | 0h      | Writing 1 enables rising edge detection for GPIO bank 2 bits. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.20 GPIO\_CLR\_RIS\_TRIG23 Register

## 14.8.2.1.2.20.1 GPIO\_CLR\_RIS\_TRIG23 Register (Offset = 50h) [reset = 0h]

Clear Rising Edge Detection Register

Return to Summary Table

## Table 14-15664. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0050h         |
| GPIO1           | 0060 1050h         |
| MCU_GPIO0       | 0420 1050h         |

## Figure 14-7753. GPIO\_CLR\_RIS\_TRIG23 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| CLRRIS3 | CLRRIS3 | CLRRIS3 | CLRRIS3 | CLRRIS3 | CLRRIS3 | CLRRIS3 | CLRRIS3 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| CLRRIS3 | CLRRIS3 | CLRRIS3 | CLRRIS3 | CLRRIS3 | CLRRIS3 | CLRRIS3 | CLRRIS3 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| CLRRIS2 | CLRRIS2 | CLRRIS2 | CLRRIS2 | CLRRIS2 | CLRRIS2 | CLRRIS2 | CLRRIS2 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| CLRRIS2 | CLRRIS2 | CLRRIS2 | CLRRIS2 | CLRRIS2 | CLRRIS2 | CLRRIS2 | CLRRIS2 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15665. GPIO\_CLR\_RIS\_TRIG23 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                             |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------|
| 31:16 | CLRRIS3 | R/W1TC | 0h      | Writing 1 clears rising edge detection for GPIO bank 3 bits. Reset Source: mod_g_srst_n |
| 15:0  | CLRRIS2 | R/W1TC | 0h      | Writing 1 clears rising edge detection for GPIO bank 2 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.21 GPIO\_SET\_FAL\_TRIG23 Register

## 14.8.2.1.2.21.1 GPIO\_SET\_FAL\_TRIG23 Register (Offset = 54h) [reset = 0h]

Set Falling Edge Detection Register

Return to Summary Table

## Table 14-15666. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0054h         |
| GPIO1           | 0060 1054h         |
| MCU_GPIO0       | 0420 1054h         |

## Figure 14-7754. GPIO\_SET\_FAL\_TRIG23 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| SETFAL3 | SETFAL3 | SETFAL3 | SETFAL3 | SETFAL3 | SETFAL3 | SETFAL3 | SETFAL3 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| SETFAL3 | SETFAL3 | SETFAL3 | SETFAL3 | SETFAL3 | SETFAL3 | SETFAL3 | SETFAL3 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| SETFAL2 | SETFAL2 | SETFAL2 | SETFAL2 | SETFAL2 | SETFAL2 | SETFAL2 | SETFAL2 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| SETFAL2 | SETFAL2 | SETFAL2 | SETFAL2 | SETFAL2 | SETFAL2 | SETFAL2 | SETFAL2 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15667. GPIO\_SET\_FAL\_TRIG23 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
| 31:16 | SETFAL3 | R/W1TS | 0h      | Writing 1 enables falling edge detection for for GPIO bank 3 bits. Reset Source: mod_g_srst_n |
| 15:0  | SETFAL2 | R/W1TS | 0h      | Writing 1 enables falling edge detection for for GPIO bank 2 bits. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.22 GPIO\_CLR\_FAL\_TRIG23 Register

## 14.8.2.1.2.22.1 GPIO\_CLR\_FAL\_TRIG23 Register (Offset = 58h) [reset = 0h]

Clear Falling Edge Detection Register

Return to Summary Table

## Table 14-15668. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0058h         |
| GPIO1           | 0060 1058h         |
| MCU_GPIO0       | 0420 1058h         |

## Figure 14-7755. GPIO\_CLR\_FAL\_TRIG23 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| CLRFAL3 | CLRFAL3 | CLRFAL3 | CLRFAL3 | CLRFAL3 | CLRFAL3 | CLRFAL3 | CLRFAL3 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| CLRFAL3 | CLRFAL3 | CLRFAL3 | CLRFAL3 | CLRFAL3 | CLRFAL3 | CLRFAL3 | CLRFAL3 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| CLRFAL2 | CLRFAL2 | CLRFAL2 | CLRFAL2 | CLRFAL2 | CLRFAL2 | CLRFAL2 | CLRFAL2 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| CLRFAL2 | CLRFAL2 | CLRFAL2 | CLRFAL2 | CLRFAL2 | CLRFAL2 | CLRFAL2 | CLRFAL2 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15669. GPIO\_CLR\_FAL\_TRIG23 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                  |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------|
| 31:16 | CLRFAL3 | R/W1TC | 0h      | Writing 1 clears falling edge detection for for GPIO bank 3 bits. Reset Source: mod_g_srst_n |
| 15:0  | CLRFAL2 | R/W1TC | 0h      | Writing 1 clears falling edge detection for for GPIO bank 2 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.23 GPIO\_INTSTAT23 Register

## 14.8.2.1.2.23.1 GPIO\_INTSTAT23 Register (Offset = 5Ch) [reset = 0h]

Bank Interrupt Status Register

Return to Summary Table

## Table 14-15670. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 005Ch         |
| GPIO1           | 0060 105Ch         |
| MCU_GPIO0       | 0420 105Ch         |

## Figure 14-7756. GPIO\_INTSTAT23 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| STAT3  | STAT3  | STAT3  | STAT3  | STAT3  | STAT3  | STAT3  | STAT3  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| STAT3  | STAT3  | STAT3  | STAT3  | STAT3  | STAT3  | STAT3  | STAT3  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| STAT2  | STAT2  | STAT2  | STAT2  | STAT2  | STAT2  | STAT2  | STAT2  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| STAT2  | STAT2  | STAT2  | STAT2  | STAT2  | STAT2  | STAT2  | STAT2  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15671. GPIO\_INTSTAT23 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | STAT3   | R/W1TC | 0h      | Status of GPIO bank 2 bits interrupt. Reading back 1 = interrupt occurred. 0 = interrupt hasnt occurred since last cleared. Writing 1 clears the corresponding interrupt status. Reset Source: mod_g_srst_n |
| 15:0  | STAT2   | R/W1TC | 0h      | Status of GPIO bank 2 bits interrupt. Reading back 1 = interrupt occurred. 0 = interrupt hasnt occurred since last cleared. Writing 1 clears the corresponding interrupt status. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.24 GPIO\_DIR45 Register

## 14.8.2.1.2.24.1 GPIO\_DIR45 Register (Offset = 60h) [reset = FFFFFFFFh]

Direction Register

Return to Summary Table

## Table 14-15672. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0060h         |
| GPIO1           | 0060 1060h         |
| MCU_GPIO0       | 0420 1060h         |

## Figure 14-7757. GPIO\_DIR45 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| DIR5  | DIR5  | DIR5  | DIR5  | DIR5  | DIR5  | DIR5  | DIR5  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| DIR5  | DIR5  | DIR5  | DIR5  | DIR5  | DIR5  | DIR5  | DIR5  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| DIR4  | DIR4  | DIR4  | DIR4  | DIR4  | DIR4  | DIR4  | DIR4  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| DIR4  | DIR4  | DIR4  | DIR4  | DIR4  | DIR4  | DIR4  | DIR4  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |

## Table 14-15673. GPIO\_DIR45 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                      |
|-------|---------|--------|---------|----------------------------------------------------------------------------------|
| 31:16 | DIR5    | R/W    | FFFFh   | Direction of GPIO bank 5 bits, 0 = output, 1 = input. Reset Source: mod_g_srst_n |
| 15:0  | DIR4    | R/W    | FFFFh   | Direction of GPIO bank 4 bits, 0 = output, 1 = input. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.25 GPIO\_OUT\_DATA45 Register

## 14.8.2.1.2.25.1 GPIO\_OUT\_DATA45 Register (Offset = 64h) [reset = 0h]

Output Drive State Register

Return to Summary Table

## Table 14-15674. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0064h         |
| GPIO1           | 0060 1064h         |
| MCU_GPIO0       | 0420 1064h         |

## Figure 14-7758. GPIO\_OUT\_DATA45 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| OUT5 | OUT5 | OUT5 | OUT5 | OUT5 | OUT5 | OUT5 | OUT5 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| OUT5 | OUT5 | OUT5 | OUT5 | OUT5 | OUT5 | OUT5 | OUT5 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| OUT4 | OUT4 | OUT4 | OUT4 | OUT4 | OUT4 | OUT4 | OUT4 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| OUT4 | OUT4 | OUT4 | OUT4 | OUT4 | OUT4 | OUT4 | OUT4 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15675. GPIO\_OUT\_DATA45 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | OUT5    | R/W    | 0h      | Output drive state of GPIO bank 5 bits, does not affect operation when it is configured as input. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | OUT4    | R/W    | 0h      | Output drive state of GPIO bank 4 bits, does not affect operation when it is configured as input. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.26 GPIO\_SET\_DATA45 Register

## 14.8.2.1.2.26.1 GPIO\_SET\_DATA45 Register (Offset = 68h) [reset = 0h]

Set Output Drive State Register

Return to Summary Table

## Table 14-15676. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0068h         |
| GPIO1           | 0060 1068h         |
| MCU_GPIO0       | 0420 1068h         |

## Figure 14-7759. GPIO\_SET\_DATA45 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SET5   | SET5   | SET5   | SET5   | SET5   | SET5   | SET5   | SET5   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| SET5   | SET5   | SET5   | SET5   | SET5   | SET5   | SET5   | SET5   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| SET4   | SET4   | SET4   | SET4   | SET4   | SET4   | SET4   | SET4   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| SET4   | SET4   | SET4   | SET4   | SET4   | SET4   | SET4   | SET4   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15677. GPIO\_SET\_DATA45 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                      |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | SET5    | R/W1TS | 0h      | Writing 1 sets the output drive state of GPIO bank 5 bits. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | SET4    | R/W1TS | 0h      | Writing 1 sets the output drive state of GPIO bank 4 bits. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.27 GPIO\_CLR\_DATA45 Register

## 14.8.2.1.2.27.1 GPIO\_CLR\_DATA45 Register (Offset = 6Ch) [reset = 0h]

Clear Output Drive State Register

Return to Summary Table

## Table 14-15678. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 006Ch         |
| GPIO1           | 0060 106Ch         |
| MCU_GPIO0       | 0420 106Ch         |

## Figure 14-7760. GPIO\_CLR\_DATA45 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| CLR5   | CLR5   | CLR5   | CLR5   | CLR5   | CLR5   | CLR5   | CLR5   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| CLR5   | CLR5   | CLR5   | CLR5   | CLR5   | CLR5   | CLR5   | CLR5   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| CLR4   | CLR4   | CLR4   | CLR4   | CLR4   | CLR4   | CLR4   | CLR4   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CLR4   | CLR4   | CLR4   | CLR4   | CLR4   | CLR4   | CLR4   | CLR4   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15679. GPIO\_CLR\_DATA45 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                            |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31:16 | CLR5    | R/W1TC | 0h      | Writing 1 clears the output drive state of GPIO. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | CLR4    | R/W1TC | 0h      | Writing 1 clears the output drive state of GPIO. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.28 GPIO\_IN\_DATA45 Register

## 14.8.2.1.2.28.1 GPIO\_IN\_DATA45 Register (Offset = 70h) [reset = 0h]

Bank Status Register

Return to Summary Table

## Table 14-15680. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0070h         |
| GPIO1           | 0060 1070h         |
| MCU_GPIO0       | 0420 1070h         |

## Figure 14-7761. GPIO\_IN\_DATA45 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| IN5  | IN5  | IN5  | IN5  | IN5  | IN5  | IN5  | IN5  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| IN5  | IN5  | IN5  | IN5  | IN5  | IN5  | IN5  | IN5  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| IN4  | IN4  | IN4  | IN4  | IN4  | IN4  | IN4  | IN4  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| IN4  | IN4  | IN4  | IN4  | IN4  | IN4  | IN4  | IN4  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15681. GPIO\_IN\_DATA45 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                            |
|-------|---------|--------|---------|--------------------------------------------------------|
| 31:16 | IN5     | R      | 0h      | Status of GPIO bank 5 bits. Reset Source: mod_g_srst_n |
| 15:0  | IN4     | R      | 0h      | Status of GPIO bank 4 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.29 GPIO\_SET\_RIS\_TRIG45 Register

## 14.8.2.1.2.29.1 GPIO\_SET\_RIS\_TRIG45 Register (Offset = 74h) [reset = 0h]

Set Rising Edge Detection Register

Return to Summary Table

## Table 14-15682. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0074h         |
| GPIO1           | 0060 1074h         |
| MCU_GPIO0       | 0420 1074h         |

## Figure 14-7762. GPIO\_SET\_RIS\_TRIG45 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| SETRIS5 | SETRIS5 | SETRIS5 | SETRIS5 | SETRIS5 | SETRIS5 | SETRIS5 | SETRIS5 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| SETRIS5 | SETRIS5 | SETRIS5 | SETRIS5 | SETRIS5 | SETRIS5 | SETRIS5 | SETRIS5 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| SETRIS4 | SETRIS4 | SETRIS4 | SETRIS4 | SETRIS4 | SETRIS4 | SETRIS4 | SETRIS4 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| SETRIS4 | SETRIS4 | SETRIS4 | SETRIS4 | SETRIS4 | SETRIS4 | SETRIS4 | SETRIS4 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15683. GPIO\_SET\_RIS\_TRIG45 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                              |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------|
| 31:16 | SETRIS5 | R/W1TS | 0h      | Writing 1 enables rising edge detection for GPIO bank 5 bits. Reset Source: mod_g_srst_n |
| 15:0  | SETRIS4 | R/W1TS | 0h      | Writing 1 enables rising edge detection for GPIO bank 4 bits. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.30 GPIO\_CLR\_RIS\_TRIG45 Register

## 14.8.2.1.2.30.1 GPIO\_CLR\_RIS\_TRIG45 Register (Offset = 78h) [reset = 0h]

Clear Rising Edge Detection Register

Return to Summary Table

## Table 14-15684. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0078h         |
| GPIO1           | 0060 1078h         |
| MCU_GPIO0       | 0420 1078h         |

## Figure 14-7763. GPIO\_CLR\_RIS\_TRIG45 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| CLRRIS5 | CLRRIS5 | CLRRIS5 | CLRRIS5 | CLRRIS5 | CLRRIS5 | CLRRIS5 | CLRRIS5 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| CLRRIS5 | CLRRIS5 | CLRRIS5 | CLRRIS5 | CLRRIS5 | CLRRIS5 | CLRRIS5 | CLRRIS5 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| CLRRIS4 | CLRRIS4 | CLRRIS4 | CLRRIS4 | CLRRIS4 | CLRRIS4 | CLRRIS4 | CLRRIS4 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| CLRRIS4 | CLRRIS4 | CLRRIS4 | CLRRIS4 | CLRRIS4 | CLRRIS4 | CLRRIS4 | CLRRIS4 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15685. GPIO\_CLR\_RIS\_TRIG45 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                             |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------|
| 31:16 | CLRRIS5 | R/W1TC | 0h      | Writing 1 clears rising edge detection for GPIO bank 5 bits. Reset Source: mod_g_srst_n |
| 15:0  | CLRRIS4 | R/W1TC | 0h      | Writing 1 clears rising edge detection for GPIO bank 4 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.31 GPIO\_SET\_FAL\_TRIG45 Register

## 14.8.2.1.2.31.1 GPIO\_SET\_FAL\_TRIG45 Register (Offset = 7Ch) [reset = 0h]

Set Falling Edge Detection Register

Return to Summary Table

## Table 14-15686. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 007Ch         |
| GPIO1           | 0060 107Ch         |
| MCU_GPIO0       | 0420 107Ch         |

## Figure 14-7764. GPIO\_SET\_FAL\_TRIG45 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| SETFAL5 | SETFAL5 | SETFAL5 | SETFAL5 | SETFAL5 | SETFAL5 | SETFAL5 | SETFAL5 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| SETFAL5 | SETFAL5 | SETFAL5 | SETFAL5 | SETFAL5 | SETFAL5 | SETFAL5 | SETFAL5 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| SETFAL4 | SETFAL4 | SETFAL4 | SETFAL4 | SETFAL4 | SETFAL4 | SETFAL4 | SETFAL4 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| SETFAL4 | SETFAL4 | SETFAL4 | SETFAL4 | SETFAL4 | SETFAL4 | SETFAL4 | SETFAL4 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15687. GPIO\_SET\_FAL\_TRIG45 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
| 31:16 | SETFAL5 | R/W1TS | 0h      | Writing 1 enables falling edge detection for for GPIO bank 5 bits. Reset Source: mod_g_srst_n |
| 15:0  | SETFAL4 | R/W1TS | 0h      | Writing 1 enables falling edge detection for for GPIO bank 4 bits. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.32 GPIO\_CLR\_FAL\_TRIG45 Register

## 14.8.2.1.2.32.1 GPIO\_CLR\_FAL\_TRIG45 Register (Offset = 80h) [reset = 0h]

Clear Falling Edge Detection Register

Return to Summary Table

## Table 14-15688. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0080h         |
| GPIO1           | 0060 1080h         |
| MCU_GPIO0       | 0420 1080h         |

## Figure 14-7765. GPIO\_CLR\_FAL\_TRIG45 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| CLRFAL5 | CLRFAL5 | CLRFAL5 | CLRFAL5 | CLRFAL5 | CLRFAL5 | CLRFAL5 | CLRFAL5 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| CLRFAL5 | CLRFAL5 | CLRFAL5 | CLRFAL5 | CLRFAL5 | CLRFAL5 | CLRFAL5 | CLRFAL5 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| CLRFAL4 | CLRFAL4 | CLRFAL4 | CLRFAL4 | CLRFAL4 | CLRFAL4 | CLRFAL4 | CLRFAL4 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| CLRFAL4 | CLRFAL4 | CLRFAL4 | CLRFAL4 | CLRFAL4 | CLRFAL4 | CLRFAL4 | CLRFAL4 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15689. GPIO\_CLR\_FAL\_TRIG45 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                  |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------|
| 31:16 | CLRFAL5 | R/W1TC | 0h      | Writing 1 clears falling edge detection for for GPIO bank 5 bits. Reset Source: mod_g_srst_n |
| 15:0  | CLRFAL4 | R/W1TC | 0h      | Writing 1 clears falling edge detection for for GPIO bank 4 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.33 GPIO\_INTSTAT45 Register

## 14.8.2.1.2.33.1 GPIO\_INTSTAT45 Register (Offset = 84h) [reset = 0h]

Bank Interrupt Status Register

Return to Summary Table

## Table 14-15690. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0084h         |
| GPIO1           | 0060 1084h         |
| MCU_GPIO0       | 0420 1084h         |

## Figure 14-7766. GPIO\_INTSTAT45 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| STAT5  | STAT5  | STAT5  | STAT5  | STAT5  | STAT5  | STAT5  | STAT5  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| STAT5  | STAT5  | STAT5  | STAT5  | STAT5  | STAT5  | STAT5  | STAT5  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| STAT4  | STAT4  | STAT4  | STAT4  | STAT4  | STAT4  | STAT4  | STAT4  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| STAT4  | STAT4  | STAT4  | STAT4  | STAT4  | STAT4  | STAT4  | STAT4  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15691. GPIO\_INTSTAT45 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | STAT5   | R/W1TC | 0h      | Status of GPIO bank 4 bits interrupt. Reading back 1 = interrupt occurred. 0 = interrupt hasnt occurred since last cleared. Writing 1 clears the corresponding interrupt status. Reset Source: mod_g_srst_n |
| 15:0  | STAT4   | R/W1TC | 0h      | Status of GPIO bank 4 bits interrupt. Reading back 1 = interrupt occurred. 0 = interrupt hasnt occurred since last cleared. Writing 1 clears the corresponding interrupt status. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.34 GPIO\_DIR67 Register

## 14.8.2.1.2.34.1 GPIO\_DIR67 Register (Offset = 88h) [reset = FFFFFFFFh]

Direction Register

Return to Summary Table

## Table 14-15692. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0088h         |
| GPIO1           | 0060 1088h         |
| MCU_GPIO0       | 0420 1088h         |

## Figure 14-7767. GPIO\_DIR67 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| DIR7  | DIR7  | DIR7  | DIR7  | DIR7  | DIR7  | DIR7  | DIR7  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| DIR7  | DIR7  | DIR7  | DIR7  | DIR7  | DIR7  | DIR7  | DIR7  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| DIR6  | DIR6  | DIR6  | DIR6  | DIR6  | DIR6  | DIR6  | DIR6  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| DIR6  | DIR6  | DIR6  | DIR6  | DIR6  | DIR6  | DIR6  | DIR6  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh | FFFFh |

## Table 14-15693. GPIO\_DIR67 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                      |
|-------|---------|--------|---------|----------------------------------------------------------------------------------|
| 31:16 | DIR7    | R/W    | FFFFh   | Direction of GPIO bank 7 bits, 0 = output, 1 = input. Reset Source: mod_g_srst_n |
| 15:0  | DIR6    | R/W    | FFFFh   | Direction of GPIO bank 6 bits, 0 = output, 1 = input. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.35 GPIO\_OUT\_DATA67 Register

## 14.8.2.1.2.35.1 GPIO\_OUT\_DATA67 Register (Offset = 8Ch) [reset = 0h]

Output Drive State Register

Return to Summary Table

## Table 14-15694. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 008Ch         |
| GPIO1           | 0060 108Ch         |
| MCU_GPIO0       | 0420 108Ch         |

## Figure 14-7768. GPIO\_OUT\_DATA67 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| OUT7 | OUT7 | OUT7 | OUT7 | OUT7 | OUT7 | OUT7 | OUT7 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| OUT7 | OUT7 | OUT7 | OUT7 | OUT7 | OUT7 | OUT7 | OUT7 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| OUT6 | OUT6 | OUT6 | OUT6 | OUT6 | OUT6 | OUT6 | OUT6 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| OUT6 | OUT6 | OUT6 | OUT6 | OUT6 | OUT6 | OUT6 | OUT6 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15695. GPIO\_OUT\_DATA67 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | OUT7    | R/W    | 0h      | Output drive state of GPIO bank 7 bits, does not affect operation when it is configured as input. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | OUT6    | R/W    | 0h      | Output drive state of GPIO bank 6 bits, does not affect operation when it is configured as input. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.36 GPIO\_SET\_DATA67 Register

## 14.8.2.1.2.36.1 GPIO\_SET\_DATA67 Register (Offset = 90h) [reset = 0h]

Set Output Drive State Register

Return to Summary Table

## Table 14-15696. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0090h         |
| GPIO1           | 0060 1090h         |
| MCU_GPIO0       | 0420 1090h         |

## Figure 14-7769. GPIO\_SET\_DATA67 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SET7   | SET7   | SET7   | SET7   | SET7   | SET7   | SET7   | SET7   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| SET7   | SET7   | SET7   | SET7   | SET7   | SET7   | SET7   | SET7   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| SET6   | SET6   | SET6   | SET6   | SET6   | SET6   | SET6   | SET6   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| SET6   | SET6   | SET6   | SET6   | SET6   | SET6   | SET6   | SET6   |
| R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS | R/W1TS |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15697. GPIO\_SET\_DATA67 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                      |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | SET7    | R/W1TS | 0h      | Writing 1 sets the output drive state of GPIO bank 7 bits. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | SET6    | R/W1TS | 0h      | Writing 1 sets the output drive state of GPIO bank 6 bits. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.37 GPIO\_CLR\_DATA67 Register

## 14.8.2.1.2.37.1 GPIO\_CLR\_DATA67 Register (Offset = 94h) [reset = 0h]

Clear Output Drive State Register

Return to Summary Table

## Table 14-15698. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0094h         |
| GPIO1           | 0060 1094h         |
| MCU_GPIO0       | 0420 1094h         |

## Figure 14-7770. GPIO\_CLR\_DATA67 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| CLR7   | CLR7   | CLR7   | CLR7   | CLR7   | CLR7   | CLR7   | CLR7   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| CLR7   | CLR7   | CLR7   | CLR7   | CLR7   | CLR7   | CLR7   | CLR7   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| CLR6   | CLR6   | CLR6   | CLR6   | CLR6   | CLR6   | CLR6   | CLR6   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CLR6   | CLR6   | CLR6   | CLR6   | CLR6   | CLR6   | CLR6   | CLR6   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15699. GPIO\_CLR\_DATA67 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                            |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31:16 | CLR7    | R/W1TC | 0h      | Writing 1 clears the output drive state of GPIO. Reading it returns the output drive state. Reset Source: mod_g_srst_n |
| 15:0  | CLR6    | R/W1TC | 0h      | Writing 1 clears the output drive state of GPIO. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.38 GPIO\_IN\_DATA67 Register

## 14.8.2.1.2.38.1 GPIO\_IN\_DATA67 Register (Offset = 98h) [reset = 0h]

Bank Status Register

Return to Summary Table

## Table 14-15700. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 0098h         |
| GPIO1           | 0060 1098h         |
| MCU_GPIO0       | 0420 1098h         |

## Figure 14-7771. GPIO\_IN\_DATA67 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| IN7  | IN7  | IN7  | IN7  | IN7  | IN7  | IN7  | IN7  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| IN7  | IN7  | IN7  | IN7  | IN7  | IN7  | IN7  | IN7  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| IN6  | IN6  | IN6  | IN6  | IN6  | IN6  | IN6  | IN6  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| IN6  | IN6  | IN6  | IN6  | IN6  | IN6  | IN6  | IN6  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15701. GPIO\_IN\_DATA67 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                            |
|-------|---------|--------|---------|--------------------------------------------------------|
| 31:16 | IN7     | R      | 0h      | Status of GPIO bank 7 bits. Reset Source: mod_g_srst_n |
| 15:0  | IN6     | R      | 0h      | Status of GPIO bank 6 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.39 GPIO\_SET\_RIS\_TRIG67 Register

## 14.8.2.1.2.39.1 GPIO\_SET\_RIS\_TRIG67 Register (Offset = 9Ch) [reset = 0h]

Set Rising Edge Detection Register

Return to Summary Table

## Table 14-15702. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 009Ch         |
| GPIO1           | 0060 109Ch         |
| MCU_GPIO0       | 0420 109Ch         |

## Figure 14-7772. GPIO\_SET\_RIS\_TRIG67 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| SETRIS7 | SETRIS7 | SETRIS7 | SETRIS7 | SETRIS7 | SETRIS7 | SETRIS7 | SETRIS7 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| SETRIS7 | SETRIS7 | SETRIS7 | SETRIS7 | SETRIS7 | SETRIS7 | SETRIS7 | SETRIS7 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| SETRIS6 | SETRIS6 | SETRIS6 | SETRIS6 | SETRIS6 | SETRIS6 | SETRIS6 | SETRIS6 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| SETRIS6 | SETRIS6 | SETRIS6 | SETRIS6 | SETRIS6 | SETRIS6 | SETRIS6 | SETRIS6 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15703. GPIO\_SET\_RIS\_TRIG67 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                              |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------|
| 31:16 | SETRIS7 | R/W1TS | 0h      | Writing 1 enables rising edge detection for GPIO bank 7 bits. Reset Source: mod_g_srst_n |
| 15:0  | SETRIS6 | R/W1TS | 0h      | Writing 1 enables rising edge detection for GPIO bank 6 bits. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.40 GPIO\_CLR\_RIS\_TRIG67 Register

## 14.8.2.1.2.40.1 GPIO\_CLR\_RIS\_TRIG67 Register (Offset = A0h) [reset = 0h]

Clear Rising Edge Detection Register

Return to Summary Table

## Table 14-15704. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00A0h         |
| GPIO1           | 0060 10A0h         |
| MCU_GPIO0       | 0420 10A0h         |

## Figure 14-7773. GPIO\_CLR\_RIS\_TRIG67 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| CLRRIS7 | CLRRIS7 | CLRRIS7 | CLRRIS7 | CLRRIS7 | CLRRIS7 | CLRRIS7 | CLRRIS7 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| CLRRIS7 | CLRRIS7 | CLRRIS7 | CLRRIS7 | CLRRIS7 | CLRRIS7 | CLRRIS7 | CLRRIS7 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| CLRRIS6 | CLRRIS6 | CLRRIS6 | CLRRIS6 | CLRRIS6 | CLRRIS6 | CLRRIS6 | CLRRIS6 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| CLRRIS6 | CLRRIS6 | CLRRIS6 | CLRRIS6 | CLRRIS6 | CLRRIS6 | CLRRIS6 | CLRRIS6 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15705. GPIO\_CLR\_RIS\_TRIG67 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                             |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------|
| 31:16 | CLRRIS7 | R/W1TC | 0h      | Writing 1 clears rising edge detection for GPIO bank 7 bits. Reset Source: mod_g_srst_n |
| 15:0  | CLRRIS6 | R/W1TC | 0h      | Writing 1 clears rising edge detection for GPIO bank 6 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.41 GPIO\_SET\_FAL\_TRIG67 Register

## 14.8.2.1.2.41.1 GPIO\_SET\_FAL\_TRIG67 Register (Offset = A4h) [reset = 0h]

Set Falling Edge Detection Register

Return to Summary Table

## Table 14-15706. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00A4h         |
| GPIO1           | 0060 10A4h         |
| MCU_GPIO0       | 0420 10A4h         |

## Figure 14-7774. GPIO\_SET\_FAL\_TRIG67 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| SETFAL7 | SETFAL7 | SETFAL7 | SETFAL7 | SETFAL7 | SETFAL7 | SETFAL7 | SETFAL7 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| SETFAL7 | SETFAL7 | SETFAL7 | SETFAL7 | SETFAL7 | SETFAL7 | SETFAL7 | SETFAL7 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| SETFAL6 | SETFAL6 | SETFAL6 | SETFAL6 | SETFAL6 | SETFAL6 | SETFAL6 | SETFAL6 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| SETFAL6 | SETFAL6 | SETFAL6 | SETFAL6 | SETFAL6 | SETFAL6 | SETFAL6 | SETFAL6 |
| R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  | R/W1TS  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15707. GPIO\_SET\_FAL\_TRIG67 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
| 31:16 | SETFAL7 | R/W1TS | 0h      | Writing 1 enables falling edge detection for for GPIO bank 7 bits. Reset Source: mod_g_srst_n |
| 15:0  | SETFAL6 | R/W1TS | 0h      | Writing 1 enables falling edge detection for for GPIO bank 6 bits. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.42 GPIO\_CLR\_FAL\_TRIG67 Register

## 14.8.2.1.2.42.1 GPIO\_CLR\_FAL\_TRIG67 Register (Offset = A8h) [reset = 0h]

Clear Falling Edge Detection Register

Return to Summary Table

## Table 14-15708. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00A8h         |
| GPIO1           | 0060 10A8h         |
| MCU_GPIO0       | 0420 10A8h         |

## Figure 14-7775. GPIO\_CLR\_FAL\_TRIG67 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| CLRFAL7 | CLRFAL7 | CLRFAL7 | CLRFAL7 | CLRFAL7 | CLRFAL7 | CLRFAL7 | CLRFAL7 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| CLRFAL7 | CLRFAL7 | CLRFAL7 | CLRFAL7 | CLRFAL7 | CLRFAL7 | CLRFAL7 | CLRFAL7 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| CLRFAL6 | CLRFAL6 | CLRFAL6 | CLRFAL6 | CLRFAL6 | CLRFAL6 | CLRFAL6 | CLRFAL6 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| CLRFAL6 | CLRFAL6 | CLRFAL6 | CLRFAL6 | CLRFAL6 | CLRFAL6 | CLRFAL6 | CLRFAL6 |
| R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  | R/W1TC  |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15709. GPIO\_CLR\_FAL\_TRIG67 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                  |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------|
| 31:16 | CLRFAL7 | R/W1TC | 0h      | Writing 1 clears falling edge detection for for GPIO bank 7 bits. Reset Source: mod_g_srst_n |
| 15:0  | CLRFAL6 | R/W1TC | 0h      | Writing 1 clears falling edge detection for for GPIO bank 6 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.43 GPIO\_INTSTAT67 Register

## 14.8.2.1.2.43.1 GPIO\_INTSTAT67 Register (Offset = ACh) [reset = 0h]

Bank Interrupt Status Register

Return to Summary Table

## Table 14-15710. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00ACh         |
| GPIO1           | 0060 10ACh         |
| MCU_GPIO0       | 0420 10ACh         |

## Figure 14-7776. GPIO\_INTSTAT67 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| STAT7  | STAT7  | STAT7  | STAT7  | STAT7  | STAT7  | STAT7  | STAT7  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| STAT7  | STAT7  | STAT7  | STAT7  | STAT7  | STAT7  | STAT7  | STAT7  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| STAT6  | STAT6  | STAT6  | STAT6  | STAT6  | STAT6  | STAT6  | STAT6  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| STAT6  | STAT6  | STAT6  | STAT6  | STAT6  | STAT6  | STAT6  | STAT6  |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-15711. GPIO\_INTSTAT67 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | STAT7   | R/W1TC | 0h      | Status of GPIO bank 6 bits interrupt. Reading back 1 = interrupt occurred. 0 = interrupt hasnt occurred since last cleared. Writing 1 clears the corresponding interrupt status. Reset Source: mod_g_srst_n |
| 15:0  | STAT6   | R/W1TC | 0h      | Status of GPIO bank 6 bits interrupt. Reading back 1 = interrupt occurred. 0 = interrupt hasnt occurred since last cleared. Writing 1 clears the corresponding interrupt status. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.44 GPIO\_DIR8 Register

## 14.8.2.1.2.44.1 GPIO\_DIR8 Register (Offset = B0h) [reset = FFFFFFFFh]

Direction Register

Return to Summary Table

## Table 14-15712. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00B0h         |
| GPIO1           | 0060 10B0h         |
| MCU_GPIO0       | 0420 10B0h         |

## Figure 14-7777. GPIO\_DIR8 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| DIR8     | DIR8     | DIR8     | DIR8     | DIR8     | DIR8     | DIR8     | DIR8     |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| DIR8     | DIR8     | DIR8     | DIR8     | DIR8     | DIR8     | DIR8     | DIR8     |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |

## Table 14-15713. GPIO\_DIR8 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                      |
|-------|----------|--------|---------|----------------------------------------------------------------------------------|
| 31:16 | RESERVED | R      | FFFFh   | RESERVED                                                                         |
| 15:0  | DIR8     | R/W    | FFFFh   | Direction of GPIO bank 8 bits, 0 = output, 1 = input. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.45 GPIO\_OUT\_DATA8 Register

## 14.8.2.1.2.45.1 GPIO\_OUT\_DATA8 Register (Offset = B4h) [reset = 0h]

Output Drive State Register

Return to Summary Table

## Table 14-15714. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00B4h         |
| GPIO1           | 0060 10B4h         |
| MCU_GPIO0       | 0420 10B4h         |

## Figure 14-7778. GPIO\_OUT\_DATA8 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| OUT8     | OUT8     | OUT8     | OUT8     | OUT8     | OUT8     | OUT8     | OUT8     |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| OUT8     | OUT8     | OUT8     | OUT8     | OUT8     | OUT8     | OUT8     | OUT8     |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15715. GPIO\_OUT\_DATA8 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                             |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | R      | 0h      | RESERVED                                                                                                                                                                |
| 15:0  | OUT8     | R/W    | 0h      | Output drive state of GPIO bank 8 bits, does not affect operation when it is configured as input. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

## 14.8.2.1.2.46 GPIO\_SET\_DATA8 Register

## 14.8.2.1.2.46.1 GPIO\_SET\_DATA8 Register (Offset = B8h) [reset = 0h]

Set Output Drive State Register

Return to Summary Table

## Table 14-15716. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00B8h         |
| GPIO1           | 0060 10B8h         |
| MCU_GPIO0       | 0420 10B8h         |

## Figure 14-7779. GPIO\_SET\_DATA8 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| SET8     | SET8     | SET8     | SET8     | SET8     | SET8     | SET8     | SET8     |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| SET8     | SET8     | SET8     | SET8     | SET8     | SET8     | SET8     | SET8     |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15717. GPIO\_SET\_DATA8 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                      |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | R      | 0h      | RESERVED                                                                                                                         |
| 15:0  | SET8     | R/W1TS | 0h      | Writing 1 sets the output drive state of GPIO bank 8 bits. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.47 GPIO\_CLR\_DATA8 Register

## 14.8.2.1.2.47.1 GPIO\_CLR\_DATA8 Register (Offset = BCh) [reset = 0h]

Clear Output Drive State Register

Return to Summary Table

## Table 14-15718. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00BCh         |
| GPIO1           | 0060 10BCh         |
| MCU_GPIO0       | 0420 10BCh         |

## Figure 14-7780. GPIO\_CLR\_DATA8 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLR8     | CLR8     | CLR8     | CLR8     | CLR8     | CLR8     | CLR8     | CLR8     |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CLR8     | CLR8     | CLR8     | CLR8     | CLR8     | CLR8     | CLR8     | CLR8     |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15719. GPIO\_CLR\_DATA8 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                            |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | R      | 0h      | RESERVED                                                                                                               |
| 15:0  | CLR8     | R/W1TC | 0h      | Writing 1 clears the output drive state of GPIO. Reading it returns the output drive state. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.48 GPIO\_IN\_DATA8 Register

## 14.8.2.1.2.48.1 GPIO\_IN\_DATA8 Register (Offset = C0h) [reset = 0h]

Bank Status Register

Return to Summary Table

## Table 14-15720. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00C0h         |
| GPIO1           | 0060 10C0h         |
| MCU_GPIO0       | 0420 10C0h         |

## Figure 14-7781. GPIO\_IN\_DATA8 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| IN8      | IN8      | IN8      | IN8      | IN8      | IN8      | IN8      | IN8      |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| IN8      | IN8      | IN8      | IN8      | IN8      | IN8      | IN8      | IN8      |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15721. GPIO\_IN\_DATA8 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                            |
|-------|----------|--------|---------|--------------------------------------------------------|
| 31:16 | RESERVED | R      | 0h      | RESERVED                                               |
| 15:0  | IN8      | R      | 0h      | Status of GPIO bank 8 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.49 GPIO\_SET\_RIS\_TRIG8 Register

## 14.8.2.1.2.49.1 GPIO\_SET\_RIS\_TRIG8 Register (Offset = C4h) [reset = 0h]

Set Rising Edge Detection Register

Return to Summary Table

## Table 14-15722. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00C4h         |
| GPIO1           | 0060 10C4h         |
| MCU_GPIO0       | 0420 10C4h         |

## Figure 14-7782. GPIO\_SET\_RIS\_TRIG8 Name Register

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
| SETRIS8  | SETRIS8  | SETRIS8  | SETRIS8  | SETRIS8  | SETRIS8  | SETRIS8  | SETRIS8  |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| SETRIS8  | SETRIS8  | SETRIS8  | SETRIS8  | SETRIS8  | SETRIS8  | SETRIS8  | SETRIS8  |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15723. GPIO\_SET\_RIS\_TRIG8 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                              |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                 |
| 15:0  | SETRIS8  | R/W1TS | 0h      | Writing 1 enables rising edge detection for GPIO bank 8 bits. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.2.1.2.50 GPIO\_CLR\_RIS\_TRIG8 Register

## 14.8.2.1.2.50.1 GPIO\_CLR\_RIS\_TRIG8 Register (Offset = C8h) [reset = 0h]

Clear Rising Edge Detection Register

Return to Summary Table

## Table 14-15724. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00C8h         |
| GPIO1           | 0060 10C8h         |
| MCU_GPIO0       | 0420 10C8h         |

## Figure 14-7783. GPIO\_CLR\_RIS\_TRIG8 Name Register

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
| CLRRIS8  | CLRRIS8  | CLRRIS8  | CLRRIS8  | CLRRIS8  | CLRRIS8  | CLRRIS8  | CLRRIS8  |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CLRRIS8  | CLRRIS8  | CLRRIS8  | CLRRIS8  | CLRRIS8  | CLRRIS8  | CLRRIS8  | CLRRIS8  |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15725. GPIO\_CLR\_RIS\_TRIG8 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                |
| 15:0  | CLRRIS8  | R/W1TC | 0h      | Writing 1 clears rising edge detection for GPIO bank 8 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.51 GPIO\_SET\_FAL\_TRIG8 Register

## 14.8.2.1.2.51.1 GPIO\_SET\_FAL\_TRIG8 Register (Offset = CCh) [reset = 0h]

Set Falling Edge Detection Register

Return to Summary Table

## Table 14-15726. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00CCh         |
| GPIO1           | 0060 10CCh         |
| MCU_GPIO0       | 0420 10CCh         |

## Figure 14-7784. GPIO\_SET\_FAL\_TRIG8 Name Register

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
| SETFAL8  | SETFAL8  | SETFAL8  | SETFAL8  | SETFAL8  | SETFAL8  | SETFAL8  | SETFAL8  |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| SETFAL8  | SETFAL8  | SETFAL8  | SETFAL8  | SETFAL8  | SETFAL8  | SETFAL8  | SETFAL8  |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15727. GPIO\_SET\_FAL\_TRIG8 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                   |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                      |
| 15:0  | SETFAL8  | R/W1TS | 0h      | Writing 1 enables falling edge detection for for GPIO bank 8 bits. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.1.2.52 GPIO\_CLR\_FAL\_TRIG8 Register

## 14.8.2.1.2.52.1 GPIO\_CLR\_FAL\_TRIG8 Register (Offset = D0h) [reset = 0h]

Clear Falling Edge Detection Register

Return to Summary Table

## Table 14-15728. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00D0h         |
| GPIO1           | 0060 10D0h         |
| MCU_GPIO0       | 0420 10D0h         |

## Figure 14-7785. GPIO\_CLR\_FAL\_TRIG8 Name Register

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
| CLRFAL8  | CLRFAL8  | CLRFAL8  | CLRFAL8  | CLRFAL8  | CLRFAL8  | CLRFAL8  | CLRFAL8  |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CLRFAL8  | CLRFAL8  | CLRFAL8  | CLRFAL8  | CLRFAL8  | CLRFAL8  | CLRFAL8  | CLRFAL8  |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15729. GPIO\_CLR\_FAL\_TRIG8 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                  |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                     |
| 15:0  | CLRFAL8  | R/W1TC | 0h      | Writing 1 clears falling edge detection for for GPIO bank 8 bits. Reset Source: mod_g_srst_n |

## 14.8.2.1.2.53 GPIO\_INTSTAT8 Register

## 14.8.2.1.2.53.1 GPIO\_INTSTAT8 Register (Offset = D4h) [reset = 0h]

Bank Interrupt Status Register

Return to Summary Table

## Table 14-15730. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| GPIO0           | 0060 00D4h         |
| GPIO1           | 0060 10D4h         |
| MCU_GPIO0       | 0420 10D4h         |

## Figure 14-7786. GPIO\_INTSTAT8 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| STAT8    | STAT8    | STAT8    | STAT8    | STAT8    | STAT8    | STAT8    | STAT8    |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| STAT8    | STAT8    | STAT8    | STAT8    | STAT8    | STAT8    | STAT8    | STAT8    |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15731. GPIO\_INTSTAT8 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | R      | 0h      | RESERVED                                                                                                                                                                                                    |
| 15:0  | STAT8    | R/W1TC | 0h      | Status of GPIO bank 8 bits interrupt. Reading back 1 = interrupt occurred. 0 = interrupt hasnt occurred since last cleared. Writing 1 clears the corresponding interrupt status. Reset Source: mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2 I2C

I2C

14.8.2.2.1 I2C Summaries

## I2C Summaries

Table 14-15732. I2C Registers, Base Address=2000 0000h, Length=256

| Offset   |   Length | Register Name       | I2C0 Physical Address   | I2C1 Physical Address   | I2C2 Physical Address   |
|----------|----------|---------------------|-------------------------|-------------------------|-------------------------|
| 0h       |       32 | I2C_REVNB_LO        | 2000 0000h              | 2001 0000h              | 2002 0000h              |
| 4h       |       32 | I2C_REVNB_HI        | 2000 0004h              | 2001 0004h              | 2002 0004h              |
| 10h      |       32 | I2C_SYSC            | 2000 0010h              | 2001 0010h              | 2002 0010h              |
| 20h      |       32 | I2C_EOI             | 2000 0020h              | 2001 0020h              | 2002 0020h              |
| 24h      |       32 | I2C_IRQSTATUS_RAW   | 2000 0024h              | 2001 0024h              | 2002 0024h              |
| 28h      |       32 | I2C_IRQSTATUS       | 2000 0028h              | 2001 0028h              | 2002 0028h              |
| 2Ch      |       32 | I2C_IRQENABLE_SET   | 2000 002Ch              | 2001 002Ch              | 2002 002Ch              |
| 30h      |       32 | I2C_IRQENABLE_CLR   | 2000 0030h              | 2001 0030h              | 2002 0030h              |
| 34h      |       32 | I2C_WE              | 2000 0034h              | 2001 0034h              | 2002 0034h              |
| 38h      |       32 | I2C_DMARXENABLE_SET | 2000 0038h              | 2001 0038h              | 2002 0038h              |
| 3Ch      |       32 | I2C_DMATXENABLE_SET | 2000 003Ch              | 2001 003Ch              | 2002 003Ch              |
| 40h      |       32 | I2C_DMARXENABLE_CLR | 2000 0040h              | 2001 0040h              | 2002 0040h              |
| 44h      |       32 | I2C_DMATXENABLE_CLR | 2000 0044h              | 2001 0044h              | 2002 0044h              |
| 48h      |       32 | I2C_DMARXWAKE_EN    | 2000 0048h              | 2001 0048h              | 2002 0048h              |
| 4Ch      |       32 | I2C_DMATXWAKE_EN    | 2000 004Ch              | 2001 004Ch              | 2002 004Ch              |
| 84h      |       32 | I2C_IE              | 2000 0084h              | 2001 0084h              | 2002 0084h              |
| 88h      |       32 | I2C_STAT            | 2000 0088h              | 2001 0088h              | 2002 0088h              |
| 90h      |       32 | I2C_SYSS            | 2000 0090h              | 2001 0090h              | 2002 0090h              |
| 94h      |       32 | I2C_BUF             | 2000 0094h              | 2001 0094h              | 2002 0094h              |
| 98h      |       32 | I2C_CNT             | 2000 0098h              | 2001 0098h              | 2002 0098h              |
| 9Ch      |       32 | I2C_DATA            | 2000 009Ch              | 2001 009Ch              | 2002 009Ch              |
| A4h      |       32 | I2C_CON             | 2000 00A4h              | 2001 00A4h              | 2002 00A4h              |
| A8h      |       32 | I2C_OA              | 2000 00A8h              | 2001 00A8h              | 2002 00A8h              |
| ACh      |       32 | I2C_SA              | 2000 00ACh              | 2001 00ACh              | 2002 00ACh              |
| B0h      |       32 | I2C_PSC             | 2000 00B0h              | 2001 00B0h              | 2002 00B0h              |
| B4h      |       32 | I2C_SCLL            | 2000 00B4h              | 2001 00B4h              | 2002 00B4h              |
| B8h      |       32 | I2C_SCLH            | 2000 00B8h              | 2001 00B8h              | 2002 00B8h              |
| BCh      |       32 | I2C_SYSTEST         | 2000 00BCh              | 2001 00BCh              | 2002 00BCh              |
| C0h      |       32 | I2C_BUFSTAT         | 2000 00C0h              | 2001 00C0h              | 2002 00C0h              |
| C4h      |       32 | I2C_OA1             | 2000 00C4h              | 2001 00C4h              | 2002 00C4h              |
| C8h      |       32 | I2C_OA2             | 2000 00C8h              | 2001 00C8h              | 2002 00C8h              |
| CCh      |       32 | I2C_OA3             | 2000 00CCh              | 2001 00CCh              | 2002 00CCh              |
| D0h      |       32 | I2C_ACTOA           | 2000 00D0h              | 2001 00D0h              | 2002 00D0h              |
| D4h      |       32 | I2C_SBLOCK          | 2000 00D4h              | 2001 00D4h              | 2002 00D4h              |

<!-- image -->

## Table 14-15733. I2C Registers, Base Address=2000 0000h, Length=256

| Offset   |   Length | Register Name       | I2C3 Physical Address   | MCU_I2C0 Physical Address   | WKUP_I2C0 Physical Address   |
|----------|----------|---------------------|-------------------------|-----------------------------|------------------------------|
| 0h       |       32 | I2C_REVNB_LO        | 2003 0000h              | 0490 0000h                  | 2B20 0000h                   |
| 4h       |       32 | I2C_REVNB_HI        | 2003 0004h              | 0490 0004h                  | 2B20 0004h                   |
| 10h      |       32 | I2C_SYSC            | 2003 0010h              | 0490 0010h                  | 2B20 0010h                   |
| 20h      |       32 | I2C_EOI             | 2003 0020h              | 0490 0020h                  | 2B20 0020h                   |
| 24h      |       32 | I2C_IRQSTATUS_RAW   | 2003 0024h              | 0490 0024h                  | 2B20 0024h                   |
| 28h      |       32 | I2C_IRQSTATUS       | 2003 0028h              | 0490 0028h                  | 2B20 0028h                   |
| 2Ch      |       32 | I2C_IRQENABLE_SET   | 2003 002Ch              | 0490 002Ch                  | 2B20 002Ch                   |
| 30h      |       32 | I2C_IRQENABLE_CLR   | 2003 0030h              | 0490 0030h                  | 2B20 0030h                   |
| 34h      |       32 | I2C_WE              | 2003 0034h              | 0490 0034h                  | 2B20 0034h                   |
| 38h      |       32 | I2C_DMARXENABLE_SET | 2003 0038h              | 0490 0038h                  | 2B20 0038h                   |
| 3Ch      |       32 | I2C_DMATXENABLE_SET | 2003 003Ch              | 0490 003Ch                  | 2B20 003Ch                   |
| 40h      |       32 | I2C_DMARXENABLE_CLR | 2003 0040h              | 0490 0040h                  | 2B20 0040h                   |
| 44h      |       32 | I2C_DMATXENABLE_CLR | 2003 0044h              | 0490 0044h                  | 2B20 0044h                   |
| 48h      |       32 | I2C_DMARXWAKE_EN    | 2003 0048h              | 0490 0048h                  | 2B20 0048h                   |
| 4Ch      |       32 | I2C_DMATXWAKE_EN    | 2003 004Ch              | 0490 004Ch                  | 2B20 004Ch                   |
| 84h      |       32 | I2C_IE              | 2003 0084h              | 0490 0084h                  | 2B20 0084h                   |
| 88h      |       32 | I2C_STAT            | 2003 0088h              | 0490 0088h                  | 2B20 0088h                   |
| 90h      |       32 | I2C_SYSS            | 2003 0090h              | 0490 0090h                  | 2B20 0090h                   |
| 94h      |       32 | I2C_BUF             | 2003 0094h              | 0490 0094h                  | 2B20 0094h                   |
| 98h      |       32 | I2C_CNT             | 2003 0098h              | 0490 0098h                  | 2B20 0098h                   |
| 9Ch      |       32 | I2C_DATA            | 2003 009Ch              | 0490 009Ch                  | 2B20 009Ch                   |
| A4h      |       32 | I2C_CON             | 2003 00A4h              | 0490 00A4h                  | 2B20 00A4h                   |
| A8h      |       32 | I2C_OA              | 2003 00A8h              | 0490 00A8h                  | 2B20 00A8h                   |
| ACh      |       32 | I2C_SA              | 2003 00ACh              | 0490 00ACh                  | 2B20 00ACh                   |
| B0h      |       32 | I2C_PSC             | 2003 00B0h              | 0490 00B0h                  | 2B20 00B0h                   |
| B4h      |       32 | I2C_SCLL            | 2003 00B4h              | 0490 00B4h                  | 2B20 00B4h                   |
| B8h      |       32 | I2C_SCLH            | 2003 00B8h              | 0490 00B8h                  | 2B20 00B8h                   |
| BCh      |       32 | I2C_SYSTEST         | 2003 00BCh              | 0490 00BCh                  | 2B20 00BCh                   |
| C0h      |       32 | I2C_BUFSTAT         | 2003 00C0h              | 0490 00C0h                  | 2B20 00C0h                   |
| C4h      |       32 | I2C_OA1             | 2003 00C4h              | 0490 00C4h                  | 2B20 00C4h                   |
| C8h      |       32 | I2C_OA2             | 2003 00C8h              | 0490 00C8h                  | 2B20 00C8h                   |
| CCh      |       32 | I2C_OA3             | 2003 00CCh              | 0490 00CCh                  | 2B20 00CCh                   |
| D0h      |       32 | I2C_ACTOA           | 2003 00D0h              | 0490 00D0h                  | 2B20 00D0h                   |
| D4h      |       32 | I2C_SBLOCK          | 2003 00D4h              | 0490 00D4h                  | 2B20 00D4h                   |

14.8.2.2.2 I2C Registers

I2C Registers

<!-- image -->

## 14.8.2.2.2.1 I2C\_REVNB\_LO Register

## 14.8.2.2.2.1.1 I2C\_REVNB\_LO Register (Offset = 0h) [reset = 80Ch]

Revision Number register (Low)

Return to Summary Table

## Table 14-15734. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0000h         |
| I2C1            | 2001 0000h         |
| I2C2            | 2002 0000h         |
| I2C3            | 2003 0000h         |
| MCU_I2C0        | 0490 0000h         |
| WKUP_I2C0       | 2B20 0000h         |

## Figure 14-7787. I2C\_REVNB\_LO Name Register

| 31       | 30       | 29       | 28       | 27       | 26               | 25       | 24       |
|----------|----------|----------|----------|----------|------------------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         | RESERVED | RESERVED |
| 22       | 22       | 22       | 22       | 22       | 22               | 22       | 22       |
| 21       | 21       | 21       | 21       | 21       | 21               | 21       | 21       |
| 23 20    | 19       | 18       | 17       | 16       | RESERVED NONE 0h | 14       | 13       |
| 12       | 12       | 12       | 12       | 12       | 12               | 12       | 12       |
| 11       | 11       | 11       | 11       | 11       | 11               | 11       | 11       |
| 10       | 10       | 10       | 10       | 10       | 10               | 10       | 10       |
| 15 9     | 8        | RTL      | MAJOR    |          | R                | R        |          |
| 1h 0h    | 1h 0h    | 1h 0h    | 1h 0h    | 1h 0h    |                  |          |          |
| 7 6 5 3  | 7 6 5 3  | 7 6 5 3  | 7 6 5 3  | 1        | 2                | 4        |          |
|          |          |          |          |          |                  | 0        | MINOR    |
| 0h Ch    |          |          |          |          |                  |          |          |

## Table 14-15735. I2C\_REVNB\_LO Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                              |
| 15:11 | RTL      | R      | 1h      | RTL version This field changes on bug fix, and resets to                                                                                              |
| 10:8  | MAJOR    | R      | 0h      | Major Revision This field changes when there is a major feature change This field does not change due to bug fix, or minor feature change             |
| 7:6   | CUSTOM   | R      | 0h      | Indicates a special version for a particular device Consequence of use may avoid use of standard Chip Support Library [CSL] / Drivers 0 if non-custom |
| 5:0   | MINOR    | R      | Ch      | Minor Revision This field changes when features are scaled up or down This field does not change due to bug fix, or major feature change              |

## 14.8.2.2.2.2 I2C\_REVNB\_HI Register

## 14.8.2.2.2.2.1 I2C\_REVNB\_HI Register (Offset = 4h) [reset = 5040h]

Revision Number register (High)

Return to Summary Table

## Table 14-15736. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0004h         |
| I2C1            | 2001 0004h         |
| I2C2            | 2002 0004h         |
| I2C3            | 2003 0004h         |
| MCU_I2C0        | 0490 0004h         |
| WKUP_I2C0       | 2B20 0004h         |

## Figure 14-7788. I2C\_REVNB\_HI Name Register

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
| SCHEME   | SCHEME   |          | RESERVED |          | FUNC     |          |          |
| R        | R        |          | R        |          | R        |          |          |
| 1h       | 1h       |          | 1h       |          | 40h      |          |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| FUNC     | FUNC     | FUNC     | FUNC     | FUNC     | FUNC     | FUNC     | FUNC     |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      |

## Table 14-15737. I2C\_REVNB\_HI Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                              |
| 15:14 | SCHEME   | R      | 1h      | Used to distinguish between old Scheme and current Spare bit to encode future schemes |
| 13:12 | RESERVED | R      | 1h      | Reads return 0x1                                                                      |
| 11:0  | FUNC     | R      | 40h     | Function: Indicates a software compatible module family                               |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.3 I2C\_SYSC Register

## 14.8.2.2.2.3.1 I2C\_SYSC Register (Offset = 10h) [reset = 1h]

System Configuration register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0010h         |
| I2C1            | 2001 0010h         |
| I2C2            | 2002 0010h         |
| I2C3            | 2003 0010h         |
| MCU_I2C0        | 0490 0010h         |
| WKUP_I2C0       | 2B20 0010h         |

## Table 14-15738. Instance Table

## Figure 14-7789. I2C\_SYSC Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25          | 24          |
|-----------|-----------|-----------|-----------|-----------|-----------|-------------|-------------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED    | RESERVED    |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE        | NONE        |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h          | 0h          |
| 23        | 22        | 21        | 20        | 19        | 18        | 17          | 16          |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED    | RESERVED    |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE        | NONE        |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h          | 0h          |
| 15        | 14        | 13        | 12        | 11        | 10        | 9           | 8           |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | CLKACTIVITY | CLKACTIVITY |
| R         | R         | R         | R         | R         | R         | R/W         | R/W         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h          | 0h          |
| 7         | 6         | 5         | 4         | 3         | 2         | 1           | 0           |
|           | RESERVED  |           | IDLEMODE  | IDLEMODE  | ENAWAKEUP | SRST        | AUTOIDLE    |
|           | R         |           | R/W       | R/W       | R/W       | R/W         | R/W         |
|           | 0h        |           | 0h        | 0h        | 0h        | 0h          | 1h          |

## Table 14-15739. I2C\_SYSC Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                   |
|-------|-------------|--------|---------|-------------------------------|
| 31:16 | RESERVED    | NONE   | 0h      | Reserved                      |
| 15:10 | RESERVED1   | R      | 0h      | Reserved                      |
| 9:8   | CLKACTIVITY | R/W    | 0h      | Clock Activity selection bits |
| 7:5   | RESERVED    | R      | 0h      | Reads return 0                |
| 4:3   | IDLEMODE    | R/W    | 0h      | Idle Mode selection bits      |
| 2     | ENAWAKEUP   | R/W    | 0h      | Enable Wakeup control bit     |
| 1     | SRST        | R/W    | 0h      | SoftReset bit                 |
| 0     | AUTOIDLE    | R/W    | 1h      | Autoidle bit                  |

## 14.8.2.2.2.4 I2C\_EOI Register

## 14.8.2.2.2.4.1 I2C\_EOI Register (Offset = 20h) [reset = 0h]

End Of Interrupt number specification

Return to Summary Table

## Table 14-15740. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0020h         |
| I2C1            | 2001 0020h         |
| I2C2            | 2002 0020h         |
| I2C3            | 2003 0020h         |
| MCU_I2C0        | 0490 0020h         |
| WKUP_I2C0       | 2B20 0020h         |

## Figure 14-7790. I2C\_EOI Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24          |
|----------|----------|----------|----------|----------|----------|----------|-------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h          |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h          |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED    |
| R        | R        | R        | R        | R        | R        | R        | R           |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | LINE_NUMBER |
| R        | R        | R        | R        | R        | R        | R        | W           |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h          |

## Table 14-15741. I2C\_EOI Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                              |
|-------|-------------|--------|---------|--------------------------------------------------------------------------|
| 31:16 | RESERVED    | NONE   | 0h      | Reserved                                                                 |
| 15:1  | RESERVED    | R      | 0h      | Reserved                                                                 |
| 0     | LINE_NUMBER | W      | 0h      | Software End Of Interrupt [EOI] control Write number of interrupt output |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.5 I2C\_IRQSTATUS\_RAW Register

## 14.8.2.2.2.5.1 I2C\_IRQSTATUS\_RAW Register (Offset = 24h) [reset = 0h]

Per-event raw interrupt status vector

Return to Summary Table

## Table 14-15742. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0024h         |
| I2C1            | 2001 0024h         |
| I2C2            | 2002 0024h         |
| I2C3            | 2003 0024h         |
| MCU_I2C0        | 0490 0024h         |
| WKUP_I2C0       | 2B20 0024h         |

## Figure 14-7791. I2C\_IRQSTATUS\_RAW Name Register

| 31          | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE        | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23          | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE        | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15          | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED_11 | XDR      | RDR      | BB       | ROVR     | XUDF     | AAS      | BF       |
| R/W         | R/W      | R/W      | R        | R/W      | R/W      | R/W      | R/W      |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7           | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| AERR        | STC      | GC       | XRDY     | RRDY     | ARDY     | NACK     | AL       |
| R/W         | R/W      | R/W1C    | R/W1C    | R/W1C    | R/W1C    | R/W1C    | R/W      |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15743. I2C\_IRQSTATUS\_RAW Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                      |
|-------|-------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                         |
| 15    | RESERVED_11 | R/W    | 0h      | Write 0s for future compatibility Read returns 0                                                                                 |
| 14    | XDR         | R/W    | 0h      | Transmit draining IRQ status                                                                                                     |
| 13    | RDR         | R/W    | 0h      | Receive draining IRQ status                                                                                                      |
| 12    | BB          | R      | 0h      | Bus busy statusWriting into this bit has no effect                                                                               |
| 11    | ROVR        | R/W    | 0h      | Receive overrun statusWriting into this bit has no effect                                                                        |
| 10    | XUDF        | R/W    | 0h      | Transmit underflow statusWriting into this bit has no effect                                                                     |
| 9     | AAS         | R/W    | 0h      | Address recognized as target IRQ status                                                                                          |
| 8     | BF          | R/W    | 0h      | Bus Free IRQ status                                                                                                              |
| 7     | AERR        | R/W    | 0h      | Access Error IRQ status                                                                                                          |
| 6     | STC         | R/W    | 0h      | Start Condition IRQ status                                                                                                       |
| 5     | GC          | R/W1C  | 0h      | General call IRQ status Set to '1' by core when General call address detected and interrupt signaled to MPUSS Write '1' to clear |

<!-- image -->

## Table 14-15743. I2C\_IRQSTATUS\_RAW Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     4 | XRDY    | R/W1C  | 0h      | Transmit data ready IRQ status Set to '1' by core when transmitter and when new data is requested When set to '1' by core, an interrupt is signaled to MPUSS Write '1' to clear                          |
|     3 | RRDY    | R/W1C  | 0h      | Receive data ready IRQ status Set to '1' by core when receiver mode, a new data is able to be read When set to '1' by core, an interrupt is signaled to MPUSS Write '1' to clear                         |
|     2 | ARDY    | R/W1C  | 0h      | Register access ready IRQ status When set to '1' it indicates that previous access has been performed and registers are ready to be accessed again An interrupt is signaled to MPUSS Write '1' to clear  |
|     1 | NACK    | R/W1C  | 0h      | No acknowledgement IRQ status Bit is set when No Acknowledge has been received, an interrupt is signaled to MPUSS Write '1' to clear this bit                                                            |
|     0 | AL      | R/W    | 0h      | Arbitration lost IRQ status This bit is automatically set by the hardware when it loses the Arbitration in controller transmit mode, an interrupt is signaled to MPUSS During reads, it always returns 0 |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.6 I2C\_IRQSTATUS Register

## 14.8.2.2.2.6.1 I2C\_IRQSTATUS Register (Offset = 28h) [reset = 0h]

Per-event enabled interrupt status vector

Return to Summary Table

## Table 14-15744. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0028h         |
| I2C1            | 2001 0028h         |
| I2C2            | 2002 0028h         |
| I2C3            | 2003 0028h         |
| MCU_I2C0        | 0490 0028h         |
| WKUP_I2C0       | 2B20 0028h         |

## Figure 14-7792. I2C\_IRQSTATUS Name Register

| 31          | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE        | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23          | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE        | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15          | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED_11 | XDR      | RDR      | BB       | ROVR     | XUDF     | AAS      | BF       |
| R/W         | R/W      | R/W      | R        | R/W      | R/W      | R/W      | R/W      |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7           | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| AERR        | STC      | GC       | XRDY     | RRDY     | ARDY     | NACK     | AL       |
| R/W         | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15745. I2C\_IRQSTATUS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                              |
|-------|-------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                 |
| 15    | RESERVED_11 | R/W    | 0h      | Write 0s for future compatibility Read returns 0                                                                                         |
| 14    | XDR         | R/W    | 0h      | Transmit draining IRQ enabled status                                                                                                     |
| 13    | RDR         | R/W    | 0h      | Receive draining IRQ enabled status                                                                                                      |
| 12    | BB          | R      | 0h      | Bus busy enabled statusWriting into this bit has no effect                                                                               |
| 11    | ROVR        | R/W    | 0h      | Receive overrun enabled statusWriting into this bit has no effect                                                                        |
| 10    | XUDF        | R/W    | 0h      | Transmit underflow enabled statusWriting into this bit has no effect                                                                     |
| 9     | AAS         | R/W    | 0h      | Address recognized as target IRQ enabled status                                                                                          |
| 8     | BF          | R/W    | 0h      | Bus Free IRQ enabled status                                                                                                              |
| 7     | AERR        | R/W    | 0h      | Access Error IRQ enabled status                                                                                                          |
| 6     | STC         | R/W    | 0h      | Start Condition IRQ enabled status                                                                                                       |
| 5     | GC          | R/W    | 0h      | General call IRQ enabled status Set to '1' by core when General call address detected and interrupt signaled to MPUSS Write '1' to clear |

<!-- image -->

## Table 14-15745. I2C\_IRQSTATUS Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                      |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     4 | XRDY    | R/W    | 0h      | Transmit data ready IRQ enabled status Set to '1' by core when transmitter and when new data is requested When set to '1' by core, an interrupt is signaled to MPUSS Write '1' to clear                          |
|     3 | RRDY    | R/W    | 0h      | Receive data ready IRQ enabled status Set to '1' by core when receiver mode, a new data is able to be read When set to '1' by core, an interrupt is signaled to MPUSS Write '1' to clear                         |
|     2 | ARDY    | R/W    | 0h      | Register access ready IRQ enabled status When set to '1' it indicates that previous access has been performed and registers are ready to be accessed again An interrupt is signaled to MPUSS Write '1' to clear  |
|     1 | NACK    | R/W    | 0h      | No acknowledgement IRQ enabled status Bit is set when No Acknowledge has been received, an interrupt is signaled to MPUSS Write '1' to clear this bit                                                            |
|     0 | AL      | R/W    | 0h      | Arbitration lost IRQ enabled status This bit is automatically set by the hardware when it loses the Arbitration in controller transmit mode, an interrupt is signaled to MPUSS During reads, it always returns 0 |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.7 I2C\_IRQENABLE\_SET Register

## 14.8.2.2.2.7.1 I2C\_IRQENABLE\_SET Register (Offset = 2Ch) [reset = 0h]

Per-event interrupt enable bit vector.

Return to Summary Table

## Table 14-15746. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 002Ch         |
| I2C1            | 2001 002Ch         |
| I2C2            | 2002 002Ch         |
| I2C3            | 2003 002Ch         |
| MCU_I2C0        | 0490 002Ch         |
| WKUP_I2C0       | 2B20 002Ch         |

## Figure 14-7793. I2C\_IRQENABLE\_SET Name Register

| 31         | 30       | 29       | 28        | 27       | 26       | 25       | 24       |
|------------|----------|----------|-----------|----------|----------|----------|----------|
| RESERVED   | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE       | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 23         | 22       | 21       | 20        | 19       | 18       | 17       | 16       |
| RESERVED   | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE       | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 15         | 14       | 13       | 12        | 11       | 10       | 9        | 8        |
| RESERVED_5 | XDR_IE   | RDR_IE   | RESERVED1 | ROVR     | XUDF     | ASS_IE   | BF_IE    |
| R/W        | R/W      | R/W      | R         | R/W      | R/W      | R/W      | R/W      |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 7          | 6        | 5        | 4         | 3        | 2        | 1        | 0        |
| AERR_IE    | STC_IE   | GC_IE    | XRDY_IE   | RRDY_IE  | ARDY_IE  | NACK_IE  | AL_IE    |
| R/W        | R/W      | R/W      | R/W       | R/W      | R/W      | R/W      | R/W      |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |

## Table 14-15747. I2C\_IRQENABLE\_SET Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                            |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED   | NONE   | 0h      | Reserved                                                                                               |
| 15    | RESERVED_5 | R/W    | 0h      | Write 0s for future compatibility Read returns 0                                                       |
| 14    | XDR_IE     | R/W    | 0h      | Transmit Draining interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[XDR]   |
| 13    | RDR_IE     | R/W    | 0h      | Receive Draining interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[RDR]    |
| 12    | RESERVED1  | R      | 0h      | reserved                                                                                               |
| 11    | ROVR       | R/W    | 0h      | Receive overrun enable set                                                                             |
| 10    | XUDF       | R/W    | 0h      | Transmit underflow enable set                                                                          |
| 9     | ASS_IE     | R/W    | 0h      | Addressed as Target interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[AAS] |
| 8     | BF_IE      | R/W    | 0h      | Bus Free interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[BF]             |
| 7     | AERR_IE    | R/W    | 0h      | Access Error interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[AERR]       |

<!-- image -->

## Table 14-15747. I2C\_IRQENABLE\_SET Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                               |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------|
|     6 | STC_IE  | R/W    | 0h      | Start Condition interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[STC]        |
|     5 | GC_IE   | R/W    | 0h      | General call Interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[GC]            |
|     4 | XRDY_IE | R/W    | 0h      | Transmit data ready interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[XRDY]   |
|     3 | RRDY_IE | R/W    | 0h      | Receive data ready interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[RRDY]    |
|     2 | ARDY_IE | R/W    | 0h      | Register access ready interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[ARDY] |
|     1 | NACK_IE | R/W    | 0h      | No acknowledgement interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[NACK]    |
|     0 | AL_IE   | R/W    | 0h      | Arbitration lost interrupt enable set Mask or unmask the interrupt signaled by bit in I2C_STAT[AL]        |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.8 I2C\_IRQENABLE\_CLR Register

## 14.8.2.2.2.8.1 I2C\_IRQENABLE\_CLR Register (Offset = 30h) [reset = 0h]

Per-event interrupt clear bit vector.

Return to Summary Table

## Table 14-15748. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0030h         |
| I2C1            | 2001 0030h         |
| I2C2            | 2002 0030h         |
| I2C3            | 2003 0030h         |
| MCU_I2C0        | 0490 0030h         |
| WKUP_I2C0       | 2B20 0030h         |

## Figure 14-7794. I2C\_IRQENABLE\_CLR Name Register

| 31         | 30       | 29       | 28        | 27       | 26       | 25       | 24       |
|------------|----------|----------|-----------|----------|----------|----------|----------|
| RESERVED   | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE       | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 23         | 22       | 21       | 20        | 19       | 18       | 17       | 16       |
| RESERVED   | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE       | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 15         | 14       | 13       | 12        | 11       | 10       | 9        | 8        |
| RESERVED_5 | XDR_IE   | RDR_IE   | RESERVED1 | ROVR     | XUDF     | ASS_IE   | BF_IE    |
| R/W        | R/W      | R/W      | R         | R/W      | R/W      | R/W      | R/W      |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 7          | 6        | 5        | 4         | 3        | 2        | 1        | 0        |
| AERR_IE    | STC_IE   | GC_IE    | XRDY_IE   | RRDY_IE  | ARDY_IE  | NACK_IE  | AL_IE    |
| R/W        | R/W      | R/W      | R/W       | R/W      | R/W      | R/W      | R/W      |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |

## Table 14-15749. I2C\_IRQENABLE\_CLR Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED   | NONE   | 0h      | Reserved                                                                                                 |
| 15    | RESERVED_5 | R/W    | 0h      | Write 0s for future compatibility Read returns 0                                                         |
| 14    | XDR_IE     | R/W    | 0h      | Transmit Draining interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[XDR]   |
| 13    | RDR_IE     | R/W    | 0h      | Receive Draining interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[RDR]    |
| 12    | RESERVED1  | R      | 0h      | reserved                                                                                                 |
| 11    | ROVR       | R/W    | 0h      | Receive overrun enable clear                                                                             |
| 10    | XUDF       | R/W    | 0h      | Transmit underflow enable clear                                                                          |
| 9     | ASS_IE     | R/W    | 0h      | Addressed as Target interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[AAS] |
| 8     | BF_IE      | R/W    | 0h      | Bus Free interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[BF]             |
| 7     | AERR_IE    | R/W    | 0h      | Access Error interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[AERR]       |

<!-- image -->

## Table 14-15749. I2C\_IRQENABLE\_CLR Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------|
|     6 | STC_IE  | R/W    | 0h      | Start Condition interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[STC]        |
|     5 | GC_IE   | R/W    | 0h      | General call Interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[GC]            |
|     4 | XRDY_IE | R/W    | 0h      | Transmit data ready interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[XRDY]   |
|     3 | RRDY_IE | R/W    | 0h      | Receive data ready interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[RRDY]    |
|     2 | ARDY_IE | R/W    | 0h      | Register access ready interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[ARDY] |
|     1 | NACK_IE | R/W    | 0h      | No acknowledgement interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[NACK]    |
|     0 | AL_IE   | R/W    | 0h      | Arbitration lost interrupt enable clear Mask or unmask the interrupt signaled by bit in I2C_STAT[AL]        |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.2.2.2.9 I2C\_WE Register

## 14.8.2.2.2.9.1 I2C\_WE Register (Offset = 34h) [reset = 0h]

I2C wakeup enable vector (legacy).

Return to Summary Table

## Table 14-15750. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0034h         |
| I2C1            | 2001 0034h         |
| I2C2            | 2002 0034h         |
| I2C3            | 2003 0034h         |
| MCU_I2C0        | 0490 0034h         |
| WKUP_I2C0       | 2B20 0034h         |

## Figure 14-7795. I2C\_WE Name Register

| 31        | 30       | 29       | 28        | 27       | 26       | 25       | 24       |
|-----------|----------|----------|-----------|----------|----------|----------|----------|
| RESERVED  | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20        | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12        | 11       | 10       | 9        | 8        |
| RESERVED  | XDR      | RDR      | RESERVED3 | ROVR     | XUDF     | AAS      | BF       |
| R         | R/W      | R/W      | R         | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4         | 3        | 2        | 1        | 0        |
| RESERVED2 | STC      | GC       | RESERVED1 | DRDY     | ARDY     | NACK     | AL       |
| R         | R/W      | R/W      | R         | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |

## Table 14-15751. I2C\_WE Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                      |
|-------|-----------|--------|---------|----------------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                         |
| 15    | RESERVED  | R      | 0h      | Reserved                         |
| 14    | XDR       | R/W    | 0h      | Transmit Draining wakeup set     |
| 13    | RDR       | R/W    | 0h      | Receive Draining wakeup set      |
| 12    | RESERVED3 | R      | 0h      | Reserved                         |
| 11    | ROVR      | R/W    | 0h      | Receive overrun wakeup set       |
| 10    | XUDF      | R/W    | 0h      | Transmit underflow wakeup set    |
| 9     | AAS       | R/W    | 0h      | Address as target IRQ wakeup set |
| 8     | BF        | R/W    | 0h      | Bus Free IRQ wakeup set          |
| 7     | RESERVED2 | R      | 0h      | Reserved                         |
| 6     | STC       | R/W    | 0h      | Start Condition IRQ wakeup set   |
| 5     | GC        | R/W    | 0h      | General call IRQ wakeup set      |
| 4     | RESERVED1 | R      | 0h      | Reserved                         |

## Table 14-15751. I2C\_WE Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                |
|-------|---------|--------|---------|--------------------------------------------|
|     3 | DRDY    | R/W    | 0h      | Receive/Transmit data ready IRQ wakeup set |
|     2 | ARDY    | R/W    | 0h      | Register access ready IRQ wakeup set       |
|     1 | NACK    | R/W    | 0h      | No acknowledgment IRQ wakeup set           |
|     0 | AL      | R/W    | 0h      | Arbitration lost IRQ wakeup set            |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.10 I2C\_DMARXENABLE\_SET Register

## 14.8.2.2.2.10.1 I2C\_DMARXENABLE\_SET Register (Offset = 38h) [reset = 0h]

Per-event DMA RX enable set.

Return to Summary Table

## Table 14-15752. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0038h         |
| I2C1            | 2001 0038h         |
| I2C2            | 2002 0038h         |
| I2C3            | 2003 0038h         |
| MCU_I2C0        | 0490 0038h         |
| WKUP_I2C0       | 2B20 0038h         |

## Figure 14-7796. I2C\_DMARXENABLE\_SET Name Register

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
| R        | R        | R        | R        | R        | R        | R        | R                 |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | DMARX_ENAB LE_SET |
| R        | R        | R        | R        | R        | R        | R        | R/W               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |

## Table 14-15753. I2C\_DMARXENABLE\_SET Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                    |
|-------|------------------|--------|---------|--------------------------------|
| 31:16 | RESERVED         | NONE   | 0h      | Reserved                       |
| 15:1  | RESERVED         | R      | 0h      | Reserved                       |
| 0     | DMARX_ENABLE_SET | R/W    | 0h      | Receive DMA channel enable set |

## 14.8.2.2.2.11 I2C\_DMATXENABLE\_SET Register

## 14.8.2.2.2.11.1 I2C\_DMATXENABLE\_SET Register (Offset = 3Ch) [reset = 0h]

Per-event DMA TX enable set.

Return to Summary Table

## Table 14-15754. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 003Ch         |
| I2C1            | 2001 003Ch         |
| I2C2            | 2002 003Ch         |
| I2C3            | 2003 003Ch         |
| MCU_I2C0        | 0490 003Ch         |
| WKUP_I2C0       | 2B20 003Ch         |

## Figure 14-7797. I2C\_DMATXENABLE\_SET Name Register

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
| R        | R        | R        | R        | R        | R        | R        | R                 |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | DMATX_ENAB LE_SET |
| R        | R        | R        | R        | R        | R        | R        | R/W               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |

## Table 14-15755. I2C\_DMATXENABLE\_SET Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                     |
|-------|------------------|--------|---------|---------------------------------|
| 31:16 | RESERVED         | NONE   | 0h      | Reserved                        |
| 15:1  | RESERVED         | R      | 0h      | Reserved                        |
| 0     | DMATX_ENABLE_SET | R/W    | 0h      | Transmit DMA channel enable set |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.12 I2C\_DMARXENABLE\_CLR Register

## 14.8.2.2.2.12.1 I2C\_DMARXENABLE\_CLR Register (Offset = 40h) [reset = 0h]

Per-event DMA RX enable clear.

Return to Summary Table

## Table 14-15756. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0040h         |
| I2C1            | 2001 0040h         |
| I2C2            | 2002 0040h         |
| I2C3            | 2003 0040h         |
| MCU_I2C0        | 0490 0040h         |
| WKUP_I2C0       | 2B20 0040h         |

## Figure 14-7798. I2C\_DMARXENABLE\_CLR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24                  |
|----------|----------|----------|----------|----------|----------|----------|---------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED            |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                  |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED            |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                  |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                   |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED            |
| R        | R        | R        | R        | R        | R        | R        | R                   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                  |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                   |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | DMARX_ENAB LE_CLEAR |
| R        | R        | R        | R        | R        | R        | R        | R/W1C               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                  |

## Table 14-15757. I2C\_DMARXENABLE\_CLR Register Field Descriptions

| Bit   | Field               | Type   | Reset   | Description                      |
|-------|---------------------|--------|---------|----------------------------------|
| 31:16 | RESERVED            | NONE   | 0h      | Reserved                         |
| 15:1  | RESERVED            | R      | 0h      | Reserved                         |
| 0     | DMARX_ENABLE_CLEA R | R/W1C  | 0h      | Receive DMA channel enable clear |

## 14.8.2.2.2.13 I2C\_DMATXENABLE\_CLR Register

## 14.8.2.2.2.13.1 I2C\_DMATXENABLE\_CLR Register (Offset = 44h) [reset = 0h]

Per-event DMA TX enable clear.

Return to Summary Table

## Table 14-15758. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0044h         |
| I2C1            | 2001 0044h         |
| I2C2            | 2002 0044h         |
| I2C3            | 2003 0044h         |
| MCU_I2C0        | 0490 0044h         |
| WKUP_I2C0       | 2B20 0044h         |

## Figure 14-7799. I2C\_DMATXENABLE\_CLR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24                  |
|----------|----------|----------|----------|----------|----------|----------|---------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED            |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                  |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED            |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                  |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                   |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED            |
| R        | R        | R        | R        | R        | R        | R        | R                   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                  |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                   |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | DMATX_ENAB LE_CLEAR |
| R        | R        | R        | R        | R        | R        | R        | R/W1C               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                  |

## Table 14-15759. I2C\_DMATXENABLE\_CLR Register Field Descriptions

| Bit   | Field              | Type   | Reset   | Description                       |
|-------|--------------------|--------|---------|-----------------------------------|
| 31:16 | RESERVED           | NONE   | 0h      | Reserved                          |
| 15:1  | RESERVED           | R      | 0h      | Reserved                          |
| 0     | DMATX_ENABLE_CLEAR | R/W1C  | 0h      | Transmit DMA channel enable clear |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.14 I2C\_DMARXWAKE\_EN Register

## 14.8.2.2.2.14.1 I2C\_DMARXWAKE\_EN Register (Offset = 48h) [reset = 0h]

Per-event DMA RX wakeup enable.

Return to Summary Table

## Table 14-15760. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0048h         |
| I2C1            | 2001 0048h         |
| I2C2            | 2002 0048h         |
| I2C3            | 2003 0048h         |
| MCU_I2C0        | 0490 0048h         |
| WKUP_I2C0       | 2B20 0048h         |

## Figure 14-7800. I2C\_DMARXWAKE\_EN Name Register

| 31        | 30       | 29       | 28        | 27       | 26       | 25       | 24       |
|-----------|----------|----------|-----------|----------|----------|----------|----------|
| RESERVED  | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20        | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12        | 11       | 10       | 9        | 8        |
| RESERVED  | XDR      | RDR      | RESERVED3 | ROVR     | XUDF     | AAS      | BF       |
| R         | R/W      | R/W      | R         | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4         | 3        | 2        | 1        | 0        |
| RESERVED2 | STC      | GC       | RESERVED1 | DRDY     | ARDY     | NACK     | AL       |
| R         | R/W      | R/W      | R         | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |

## Table 14-15761. I2C\_DMARXWAKE\_EN Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                      |
|-------|-----------|--------|---------|----------------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                         |
| 15    | RESERVED  | R      | 0h      | Reserved                         |
| 14    | XDR       | R/W    | 0h      | Transmit Draining wakeup set     |
| 13    | RDR       | R/W    | 0h      | Receive Draining wakeup set      |
| 12    | RESERVED3 | R      | 0h      | Reserved                         |
| 11    | ROVR      | R/W    | 0h      | Receive overrun wakeup set       |
| 10    | XUDF      | R/W    | 0h      | Transmit underflow wakeup set    |
| 9     | AAS       | R/W    | 0h      | Address as target IRQ wakeup set |
| 8     | BF        | R/W    | 0h      | Bus Free IRQ wakeup set          |
| 7     | RESERVED2 | R      | 0h      | Reserved                         |
| 6     | STC       | R/W    | 0h      | Start Condition IRQ wakeup set   |
| 5     | GC        | R/W    | 0h      | General call IRQ wakeup set      |
| 4     | RESERVED1 | R      | 0h      | Reserved                         |

<!-- image -->

## Table 14-15761. I2C\_DMARXWAKE\_EN Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                |
|-------|---------|--------|---------|--------------------------------------------|
|     3 | DRDY    | R/W    | 0h      | Receive/Transmit data ready IRQ wakeup set |
|     2 | ARDY    | R/W    | 0h      | Register access ready IRQ wakeup set       |
|     1 | NACK    | R/W    | 0h      | No acknowledgment IRQ wakeup set           |
|     0 | AL      | R/W    | 0h      | Arbitration lost IRQ wakeup set            |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.15 I2C\_DMATXWAKE\_EN Register

## 14.8.2.2.2.15.1 I2C\_DMATXWAKE\_EN Register (Offset = 4Ch) [reset = 0h]

Per-event DMA TX wakeup enable.

Return to Summary Table

## Table 14-15762. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 004Ch         |
| I2C1            | 2001 004Ch         |
| I2C2            | 2002 004Ch         |
| I2C3            | 2003 004Ch         |
| MCU_I2C0        | 0490 004Ch         |
| WKUP_I2C0       | 2B20 004Ch         |

## Figure 14-7801. I2C\_DMATXWAKE\_EN Name Register

| 31        | 30       | 29       | 28        | 27       | 26       | 25       | 24       |
|-----------|----------|----------|-----------|----------|----------|----------|----------|
| RESERVED  | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20        | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12        | 11       | 10       | 9        | 8        |
| RESERVED  | XDR      | RDR      | RESERVED3 | ROVR     | XUDF     | AAS      | BF       |
| R         | R/W      | R/W      | R         | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4         | 3        | 2        | 1        | 0        |
| RESERVED2 | STC      | GC       | RESERVED1 | DRDY     | ARDY     | NACK     | AL       |
| R         | R/W      | R/W      | R         | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |

## Table 14-15763. I2C\_DMATXWAKE\_EN Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                      |
|-------|-----------|--------|---------|----------------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                         |
| 15    | RESERVED  | R      | 0h      | Reserved                         |
| 14    | XDR       | R/W    | 0h      | Transmit Draining wakeup set     |
| 13    | RDR       | R/W    | 0h      | Receive Draining wakeup set      |
| 12    | RESERVED3 | R      | 0h      | Reserved                         |
| 11    | ROVR      | R/W    | 0h      | Receive overrun wakeup set       |
| 10    | XUDF      | R/W    | 0h      | Transmit underflow wakeup set    |
| 9     | AAS       | R/W    | 0h      | Address as target IRQ wakeup set |
| 8     | BF        | R/W    | 0h      | Bus Free IRQ wakeup set          |
| 7     | RESERVED2 | R      | 0h      | Reserved                         |
| 6     | STC       | R/W    | 0h      | Start Condition IRQ wakeup set   |
| 5     | GC        | R/W    | 0h      | General call IRQ wakeup set      |
| 4     | RESERVED1 | R      | 0h      | Reserved                         |

<!-- image -->

## Table 14-15763. I2C\_DMATXWAKE\_EN Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                |
|-------|---------|--------|---------|--------------------------------------------|
|     3 | DRDY    | R/W    | 0h      | Receive/Transmit data ready IRQ wakeup set |
|     2 | ARDY    | R/W    | 0h      | Register access ready IRQ wakeup set       |
|     1 | NACK    | R/W    | 0h      | No acknowledgment IRQ wakeup set           |
|     0 | AL      | R/W    | 0h      | Arbitration lost IRQ wakeup set            |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.2.2.2.16 I2C\_IE Register

## 14.8.2.2.2.16.1 I2C\_IE Register (Offset = 84h) [reset = 0h]

I2C interrupt enable vector (legacy).

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0084h         |
| I2C1            | 2001 0084h         |
| I2C2            | 2002 0084h         |
| I2C3            | 2003 0084h         |
| MCU_I2C0        | 0490 0084h         |
| WKUP_I2C0       | 2B20 0084h         |

## Table 14-15764. Instance Table

## Figure 14-7802. I2C\_IE Name Register

| 31         | 30       | 29       | 28        | 27       | 26       | 25       | 24       |
|------------|----------|----------|-----------|----------|----------|----------|----------|
| RESERVED   | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE       | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 23         | 22       | 21       | 20        | 19       | 18       | 17       | 16       |
| RESERVED   | RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE       | NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 15         | 14       | 13       | 12        | 11       | 10       | 9        | 8        |
| RESERVED_5 | XDR_IE   | RDR_IE   | RESERVED1 | ROVR     | XUDF     | ASS_IE   | BF_IE    |
| R/W        | R/W      | R/W      | R         | R/W      | R/W      | R/W      | R/W      |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |
| 7          | 6        | 5        | 4         | 3        | 2        | 1        | 0        |
| AERR_IE    | STC_IE   | GC_IE    | XRDY_IE   | RRDY_IE  | ARDY_IE  | NACK_IE  | AL_IE    |
| R/W        | R/W      | R/W      | R/W       | R/W      | R/W      | R/W      | R/W      |
| 0h         | 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       |

## Table 14-15765. I2C\_IE Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                        |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED   | NONE   | 0h      | Reserved                                                                                           |
| 15    | RESERVED_5 | R/W    | 0h      | Write 0s for future compatibility Read returns 0                                                   |
| 14    | XDR_IE     | R/W    | 0h      | Transmit Draining interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[XDR]   |
| 13    | RDR_IE     | R/W    | 0h      | Receive Draining interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[RDR]    |
| 12    | RESERVED1  | R      | 0h      | reserved                                                                                           |
| 11    | ROVR       | R/W    | 0h      | Receive overrun enable set                                                                         |
| 10    | XUDF       | R/W    | 0h      | Transmit underflow enable set                                                                      |
| 9     | ASS_IE     | R/W    | 0h      | Addressed as Target interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[AAS] |
| 8     | BF_IE      | R/W    | 0h      | Bus Free interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[BF]             |
| 7     | AERR_IE    | R/W    | 0h      | Access Error interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[AERR]       |

## Table 14-15765. I2C\_IE Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                           |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------|
|     6 | STC_IE  | R/W    | 0h      | Start Condition interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[STC]        |
|     5 | GC_IE   | R/W    | 0h      | General call Interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[GC]            |
|     4 | XRDY_IE | R/W    | 0h      | Transmit data ready interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[XRDY]   |
|     3 | RRDY_IE | R/W    | 0h      | Receive data ready interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[RRDY]    |
|     2 | ARDY_IE | R/W    | 0h      | Register access ready interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[ARDY] |
|     1 | NACK_IE | R/W    | 0h      | No acknowledgement interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[NACK]    |
|     0 | AL_IE   | R/W    | 0h      | Arbitration lost interrupt enable Mask or unmask the interrupt signaled by bit in I2C_STAT[AL]        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.17 I2C\_STAT Register

## 14.8.2.2.2.17.1 I2C\_STAT Register (Offset = 88h) [reset = 0h]

I2C interrupt status vector (legacy).

Return to Summary Table

## Table 14-15766. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0088h         |
| I2C1            | 2001 0088h         |
| I2C2            | 2002 0088h         |
| I2C3            | 2003 0088h         |
| MCU_I2C0        | 0490 0088h         |
| WKUP_I2C0       | 2B20 0088h         |

## Figure 14-7803. I2C\_STAT Name Register

| 31          | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE        | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23          | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE        | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15          | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED_11 | XDR      | RDR      | BB       | ROVR     | XUDF     | AAS      | BF       |
| R/W         | R/W      | R/W      | R        | R/W      | R/W      | R/W      | R/W      |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7           | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| AERR        | STC      | GC       | XRDY     | RRDY     | ARDY     | NACK     | AL       |
| R/W         | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h          | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15767. I2C\_STAT Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                      |
|-------|-------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                         |
| 15    | RESERVED_11 | R/W    | 0h      | Write 0s for future compatibility Read returns 0                                                                                 |
| 14    | XDR         | R/W    | 0h      | Transmit draining IRQ status                                                                                                     |
| 13    | RDR         | R/W    | 0h      | Receive draining IRQ status                                                                                                      |
| 12    | BB          | R      | 0h      | Bus busy statusWriting into this bit has no effect                                                                               |
| 11    | ROVR        | R/W    | 0h      | Receive overrun statusWriting into this bit has no effect                                                                        |
| 10    | XUDF        | R/W    | 0h      | Transmit underflow statusWriting into this bit has no effect                                                                     |
| 9     | AAS         | R/W    | 0h      | Address recognized as target IRQ status                                                                                          |
| 8     | BF          | R/W    | 0h      | Bus Free IRQ status                                                                                                              |
| 7     | AERR        | R/W    | 0h      | Access Error IRQ status                                                                                                          |
| 6     | STC         | R/W    | 0h      | Start Condition IRQ status                                                                                                       |
| 5     | GC          | R/W    | 0h      | General call IRQ status Set to '1' by core when General call address detected and interrupt signaled to MPUSS Write '1' to clear |

<!-- image -->

## Table 14-15767. I2C\_STAT Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     4 | XRDY    | R/W    | 0h      | Transmit data ready IRQ status Set to '1' by core when transmitter and when new data is requested When set to '1' by core, an interrupt is signaled to MPUSS Write '1' to clear                          |
|     3 | RRDY    | R/W    | 0h      | Receive data ready IRQ status Set to '1' by core when receiver mode, a new data is able to be read When set to '1' by core, an interrupt is signaled to MPUSS Write '1' to clear                         |
|     2 | ARDY    | R/W    | 0h      | Register access ready IRQ status When set to '1' it indicates that previous access has been performed and registers are ready to be accessed again An interrupt is signaled to MPUSS Write '1' to clear  |
|     1 | NACK    | R/W    | 0h      | No acknowledgement IRQ status Bit is set when No Acknowledge has been received, an interrupt is signaled to MPUSS Write '1' to clear this bit                                                            |
|     0 | AL      | R/W    | 0h      | Arbitration lost IRQ status This bit is automatically set by the hardware when it loses the Arbitration in controller transmit mode, an interrupt is signaled to MPUSS During reads, it always returns 0 |

<!-- image -->

## 14.8.2.2.2.18 I2C\_SYSS Register

## 14.8.2.2.2.18.1 I2C\_SYSS Register (Offset = 90h) [reset = 0h]

System Status register

Return to Summary Table

## Table 14-15768. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0090h         |
| I2C1            | 2001 0090h         |
| I2C2            | 2002 0090h         |
| I2C3            | 2003 0090h         |
| MCU_I2C0        | 0490 0090h         |
| WKUP_I2C0       | 2B20 0090h         |

## Figure 14-7804. I2C\_SYSS Name Register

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
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RDONE    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15769. I2C\_SYSS Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description    |
|-------|----------|--------|---------|----------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved       |
| 15:1  | RESERVED | R      | 0h      | Reserved       |
| 0     | RDONE    | R      | 0h      | Reset done bit |

## 14.8.2.2.2.19 I2C\_BUF Register

## 14.8.2.2.2.19.1 I2C\_BUF Register (Offset = 94h) [reset = 0h]

Buffer Configuration register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0094h         |
| I2C1            | 2001 0094h         |
| I2C2            | 2002 0094h         |
| I2C3            | 2003 0094h         |
| MCU_I2C0        | 0490 0094h         |
| WKUP_I2C0       | 2B20 0094h         |

## Table 14-15770. Instance Table

## Figure 14-7805. I2C\_BUF Name Register

| 31       | 30         | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|------------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED   | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h         | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22         | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED   | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h         | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14         | 13       | 12       | 11       | 10       | 9        | 8        |
| RDMA_EN  | RXFIFO_CLR | RXTRSH   | RXTRSH   | RXTRSH   | RXTRSH   | RXTRSH   | RXTRSH   |
| R/W      | R/W        | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h         | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6          | 5        | 4        | 3        | 2        | 1        | 0        |
| XDMA_EN  | TXFIFO_CLR | TXTRSH   | TXTRSH   | TXTRSH   | TXTRSH   | TXTRSH   | TXTRSH   |
| R/W      | R/W        | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h         | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15771. I2C\_BUF Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                |
|-------|------------|--------|---------|--------------------------------------------|
| 31:16 | RESERVED   | NONE   | 0h      | Reserved                                   |
| 15    | RDMA_EN    | R/W    | 0h      | Receive DMA channel enable                 |
| 14    | RXFIFO_CLR | R/W    | 0h      | Receive FIFO clear                         |
| 13:8  | RXTRSH     | R/W    | 0h      | Threshold value for FIFO buffer in RX mode |
| 7     | XDMA_EN    | R/W    | 0h      | Transmit DMA channel enable                |
| 6     | TXFIFO_CLR | R/W    | 0h      | Transmit FIFO clear                        |
| 5:0   | TXTRSH     | R/W    | 0h      | Threshold value for FIFO buffer in TX mode |

<!-- image -->

<!-- image -->

## 14.8.2.2.2.20 I2C\_CNT Register

## 14.8.2.2.2.20.1 I2C\_CNT Register (Offset = 98h) [reset = 0h]

Data counter register

Return to Summary Table

## Table 14-15772. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 0098h         |
| I2C1            | 2001 0098h         |
| I2C2            | 2002 0098h         |
| I2C3            | 2003 0098h         |
| MCU_I2C0        | 0490 0098h         |
| WKUP_I2C0       | 2B20 0098h         |

## Figure 14-7806. I2C\_CNT Name Register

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
| DCOUNT   | DCOUNT   | DCOUNT   | DCOUNT   | DCOUNT   | DCOUNT   | DCOUNT   | DCOUNT   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| DCOUNT   | DCOUNT   | DCOUNT   | DCOUNT   | DCOUNT   | DCOUNT   | DCOUNT   | DCOUNT   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15773. I2C\_CNT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved      |
| 15:0  | DCOUNT   | R/W    | 0h      | Data count    |

## 14.8.2.2.2.21 I2C\_DATA Register

## 14.8.2.2.2.21.1 I2C\_DATA Register (Offset = 9Ch) [reset = 0h]

Data access register

Return to Summary Table

## Table 14-15774. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 009Ch         |
| I2C1            | 2001 009Ch         |
| I2C2            | 2002 009Ch         |
| I2C3            | 2003 009Ch         |
| MCU_I2C0        | 0490 009Ch         |
| WKUP_I2C0       | 2B20 009Ch         |

## Figure 14-7807. I2C\_DATA Name Register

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
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| DATA     | DATA     | DATA     | DATA     | DATA     | DATA     | DATA     | DATA     |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15775. I2C\_DATA Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                         |
|-------|----------|--------|---------|-------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                            |
| 15:8  | RESERVED | R      | 0h      | Reserved                            |
| 7:0   | DATA     | R/W    | 0h      | Transmit/Receive data FIFO endpoint |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.22 I2C\_CON Register

## 14.8.2.2.2.22.1 I2C\_CON Register (Offset = A4h) [reset = 0h]

I2C configuration register.

Return to Summary Table

## Table 14-15776. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00A4h         |
| I2C1            | 2001 00A4h         |
| I2C2            | 2002 00A4h         |
| I2C3            | 2003 00A4h         |
| MCU_I2C0        | 0490 00A4h         |
| WKUP_I2C0       | 2B20 00A4h         |

## Figure 14-7808. I2C\_CON Name Register

| 31       | 30       | 29       | 28       | 27        | 26        | 25       | 24       |
|----------|----------|----------|----------|-----------|-----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED  | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE      | NONE      | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h        | 0h        | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19        | 18        | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED  | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE      | NONE      | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h        | 0h        | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11        | 10        | 9        | 8        |
| I2C_EN   | RESERVED | OPMODE   |          | STB       | MST       | TRX      | XSA      |
| R/W      | R        | R/W      |          | R/W       | R/W       | R/W      | R/W      |
| 0h       | 0h       | 0h       |          | 0h        | 0h        | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3         | 2         | 1        | 0        |
| XOA0     | XOA1     | XOA2     | XOA3     | RESERVED1 | RESERVED1 | STP      | STT      |
| R/W      | R/W      | R/W      | R/W      | R         | R         | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h        | 0h        | 0h       | 0h       |

## Table 14-15777. I2C\_CON Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                      |
|-------|-----------|--------|---------|--------------------------------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                                         |
| 15    | I2C_EN    | R/W    | 0h      | I2C module enable                                |
| 14    | RESERVED  | R      | 0h      | Reserved                                         |
| 13:12 | OPMODE    | R/W    | 0h      | Operation mode selection                         |
| 11    | STB       | R/W    | 0h      | Start byte mode [controller mode only]           |
| 10    | MST       | R/W    | 0h      | Controller/target mode                           |
| 9     | TRX       | R/W    | 0h      | Transmitter/Receiver mode [controller mode only] |
| 8     | XSA       | R/W    | 0h      | Expand Target address                            |
| 7     | XOA0      | R/W    | 0h      | Expand Own address 0                             |
| 6     | XOA1      | R/W    | 0h      | Expand Own address 1                             |
| 5     | XOA2      | R/W    | 0h      | Expand Own address 2                             |
| 4     | XOA3      | R/W    | 0h      | Expand Own address 3                             |
| 3:2   | RESERVED1 | R      | 0h      | Reserved                                         |

## Table 14-15777. I2C\_CON Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                            |
|-------|---------|--------|---------|----------------------------------------|
|     1 | STP     | R/W    | 0h      | Stop condition [controller mode only]  |
|     0 | STT     | R/W    | 0h      | Start condition [controller mode only] |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.23 I2C\_OA Register

## 14.8.2.2.2.23.1 I2C\_OA Register (Offset = A8h) [reset = 0h]

Own address register

Return to Summary Table

## Table 14-15778. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00A8h         |
| I2C1            | 2001 00A8h         |
| I2C2            | 2002 00A8h         |
| I2C3            | 2003 00A8h         |
| MCU_I2C0        | 0490 00A8h         |
| WKUP_I2C0       | 2B20 00A8h         |

## Figure 14-7809. I2C\_OA Name Register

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
|          | MCODE    |          |          | RESERVED |          | OA       |          |
|          | R/W      |          |          | R        |          | R/W      |          |
|          | 0h       |          |          | 0h       |          | 0h       |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| OA       | OA       | OA       | OA       | OA       | OA       | OA       | OA       |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15779. I2C\_OA Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description     |
|-------|----------|--------|---------|-----------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved        |
| 15:13 | MCODE    | R/W    | 0h      | Controller Code |
| 12:10 | RESERVED | R      | 0h      | Reserved        |
| 9:0   | OA       | R/W    | 0h      | Own address     |

## 14.8.2.2.2.24 I2C\_SA Register

## 14.8.2.2.2.24.1 I2C\_SA Register (Offset = ACh) [reset = 3FFh]

Target address register

Return to Summary Table

## Table 14-15780. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00ACh         |
| I2C1            | 2001 00ACh         |
| I2C2            | 2002 00ACh         |
| I2C3            | 2003 00ACh         |
| MCU_I2C0        | 0490 00ACh         |
| WKUP_I2C0       | 2B20 00ACh         |

## Figure 14-7810. I2C\_SA Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SA       | SA       |
| R        | R        | R        | R        | R        | R        | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 3FFh     | 3FFh     |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| SA       | SA       | SA       | SA       | SA       | SA       | SA       | SA       |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     |

## Table 14-15781. I2C\_SA Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description    |
|-------|----------|--------|---------|----------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved       |
| 15:10 | RESERVED | R      | 0h      | Reserved       |
| 9:0   | SA       | R/W    | 3FFh    | Target address |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.25 I2C\_PSC Register

## 14.8.2.2.2.25.1 I2C\_PSC Register (Offset = B0h) [reset = 0h]

I2C Clock Prescaler Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00B0h         |
| I2C1            | 2001 00B0h         |
| I2C2            | 2002 00B0h         |
| I2C3            | 2003 00B0h         |
| MCU_I2C0        | 0490 00B0h         |
| WKUP_I2C0       | 2B20 00B0h         |

## Table 14-15782. Instance Table

## Figure 14-7811. I2C\_PSC Name Register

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
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| PSC      | PSC      | PSC      | PSC      | PSC      | PSC      | PSC      | PSC      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15783. I2C\_PSC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                       |
| 15:8  | RESERVED | R      | 0h      | Reserved                                                                                                       |
| 7:0   | PSC      | R/W    | 0h      | Fast/Standard mode prescale sampling clock divider value 0x0: Divide by 1 0x1: Divide by 2 0xFF: Divide by 256 |

## 14.8.2.2.2.26 I2C\_SCLL Register

## 14.8.2.2.2.26.1 I2C\_SCLL Register (Offset = B4h) [reset = 0h]

I2C SCL Low Time Register.

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00B4h         |
| I2C1            | 2001 00B4h         |
| I2C2            | 2002 00B4h         |
| I2C3            | 2003 00B4h         |
| MCU_I2C0        | 0490 00B4h         |
| WKUP_I2C0       | 2B20 00B4h         |

## Table 14-15784. Instance Table

## Figure 14-7812. I2C\_SCLL Name Register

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
| HSSCLL   | HSSCLL   | HSSCLL   | HSSCLL   | HSSCLL   | HSSCLL   | HSSCLL   | HSSCLL   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| SCLL     | SCLL     | SCLL     | SCLL     | SCLL     | SCLL     | SCLL     | SCLL     |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15785. I2C\_SCLL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                     |
|-------|----------|--------|---------|---------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                        |
| 15:8  | HSSCLL   | R/W    | 0h      | High Speed mode SCL low time    |
| 7:0   | SCLL     | R/W    | 0h      | Fast/Standard mode SCL low time |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.27 I2C\_SCLH Register

## 14.8.2.2.2.27.1 I2C\_SCLH Register (Offset = B8h) [reset = 0h]

I2C SCL High Time Register.

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00B8h         |
| I2C1            | 2001 00B8h         |
| I2C2            | 2002 00B8h         |
| I2C3            | 2003 00B8h         |
| MCU_I2C0        | 0490 00B8h         |
| WKUP_I2C0       | 2B20 00B8h         |

## Table 14-15786. Instance Table

## Figure 14-7813. I2C\_SCLH Name Register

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
| HSSCLH   | HSSCLH   | HSSCLH   | HSSCLH   | HSSCLH   | HSSCLH   | HSSCLH   | HSSCLH   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| SCLH     | SCLH     | SCLH     | SCLH     | SCLH     | SCLH     | SCLH     | SCLH     |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15787. I2C\_SCLH Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                      |
|-------|----------|--------|---------|----------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                         |
| 15:8  | HSSCLH   | R/W    | 0h      | High Speed mode SCL high time    |
| 7:0   | SCLH     | R/W    | 0h      | Fast/Standard mode SCL high time |

## 14.8.2.2.2.28 I2C\_SYSTEST Register

## 14.8.2.2.2.28.1 I2C\_SYSTEST Register (Offset = BCh) [reset = 1E0h]

I2C System Test Register.

Return to Summary Table

## Table 14-15788. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00BCh         |
| I2C1            | 2001 00BCh         |
| I2C2            | 2002 00BCh         |
| I2C3            | 2003 00BCh         |
| MCU_I2C0        | 0490 00BCh         |
| WKUP_I2C0       | 2B20 00BCh         |

## Figure 14-7814. I2C\_SYSTEST Name Register

| 31         | 30         | 29         | 28       | 27       | 26       | 25       | 24         |
|------------|------------|------------|----------|----------|----------|----------|------------|
| RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE       | NONE       | NONE       | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h         | 0h         | 0h         | 0h       | 0h       | 0h       | 0h       | 0h         |
| 23         | 22         | 21         | 20       | 19       | 18       | 17       | 16         |
| RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE       | NONE       | NONE       | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h         | 0h         | 0h         | 0h       | 0h       | 0h       | 0h       | 0h         |
| 15         | 14         | 13         | 12       | 11       | 10       | 9        | 8          |
| ST_EN      | FREE       | TMODE      |          | SSB      | RESERVED | RESERVED | SCL_I_FUNC |
| R/W        | R/W        | R/W        |          | R/W      | R        | R        | R          |
| 0h         | 0h         | 0h         |          | 0h       | 0h       | 0h       | 1h         |
| 7          | 6          | 5          | 4        | 3        | 2        | 1        | 0          |
| SCL_O_FUNC | SDA_I_FUNC | SDA_O_FUNC | SCCB_E_O | SCL_I    | SCL_O    | SDA_I    | SDA_O      |
| R          | R          | R          | R/W      | R        | R/W      | R        | R/W        |
| 1h         | 1h         | 1h         | 0h       | 0h       | 0h       | 0h       | 0h         |

## Table 14-15789. I2C\_SYSTEST Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                             |
|-------|------------|--------|---------|-----------------------------------------|
| 31:16 | RESERVED   | NONE   | 0h      | Reserved                                |
| 15    | ST_EN      | R/W    | 0h      | System test enable                      |
| 14    | FREE       | R/W    | 0h      | Free running mode [on breakpoint]       |
| 13:12 | TMODE      | R/W    | 0h      | Test mode select                        |
| 11    | SSB        | R/W    | 0h      | Set status bits                         |
| 10:9  | RESERVED   | R      | 0h      | Reserved                                |
| 8     | SCL_I_FUNC | R      | 1h      | SCL line input value [functional mode]  |
| 7     | SCL_O_FUNC | R      | 1h      | SCL line output value [functional mode] |
| 6     | SDA_I_FUNC | R      | 1h      | SDA line input value [functional mode]  |
| 5     | SDA_O_FUNC | R      | 1h      | SDA line output value [functional mode] |
| 4     | SCCB_E_O   | R/W    | 0h      | SCCB_E line sense output value          |
| 3     | SCL_I      | R      | 0h      | SCL line sense input value              |
| 2     | SCL_O      | R/W    | 0h      | SCL line drive output value             |

<!-- image -->

<!-- image -->

## Table 14-15789. I2C\_SYSTEST Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                 |
|-------|---------|--------|---------|-----------------------------|
|     1 | SDA_I   | R      | 0h      | SDA line sense input value  |
|     0 | SDA_O   | R/W    | 0h      | SDA line drive output value |

## 14.8.2.2.2.29 I2C\_BUFSTAT Register

## 14.8.2.2.2.29.1 I2C\_BUFSTAT Register (Offset = C0h) [reset = 8000h]

I2C Buffer Status Register.

Return to Summary Table

## Table 14-15790. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00C0h         |
| I2C1            | 2001 00C0h         |
| I2C2            | 2002 00C0h         |
| I2C3            | 2003 00C0h         |
| MCU_I2C0        | 0490 00C0h         |
| WKUP_I2C0       | 2B20 00C0h         |

## Figure 14-7815. I2C\_BUFSTAT Name Register

| 31        | 30        | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|-----------|----------|----------|----------|----------|----------|----------|
| RESERVED  | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22        | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14        | 13       | 12       | 11       | 10       | 9        | 8        |
| FIFODEPTH | FIFODEPTH | RXSTAT   | RXSTAT   | RXSTAT   | RXSTAT   | RXSTAT   | RXSTAT   |
| R         | R         | R        | R        | R        | R        | R        | R        |
| 2h        | 2h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6         | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | RESERVED  | TXSTAT   | TXSTAT   | TXSTAT   | TXSTAT   | TXSTAT   | TXSTAT   |
| R         | R         | R        | R        | R        | R        | R        | R        |
| 0h        | 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15791. I2C\_BUFSTAT Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                 |
|-------|-----------|--------|---------|-----------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                    |
| 15:14 | FIFODEPTH | R      | 2h      | Internal FIFO buffers depth |
| 13:8  | RXSTAT    | R      | 0h      | RX Buffer Status            |
| 7:6   | RESERVED  | R      | 0h      | Reserved                    |
| 5:0   | TXSTAT    | R      | 0h      | TX Buffer Status            |

<!-- image -->

<!-- image -->

## 14.8.2.2.2.30 I2C\_OA1 Register

## 14.8.2.2.2.30.1 I2C\_OA1 Register (Offset = C4h) [reset = 0h]

I2C Own Address 1 Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00C4h         |
| I2C1            | 2001 00C4h         |
| I2C2            | 2002 00C4h         |
| I2C3            | 2003 00C4h         |
| MCU_I2C0        | 0490 00C4h         |
| WKUP_I2C0       | 2B20 00C4h         |

## Table 14-15792. Instance Table

## Figure 14-7816. I2C\_OA1 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | OA1      | OA1      |
| R        | R        | R        | R        | R        | R        | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| OA1      | OA1      | OA1      | OA1      | OA1      | OA1      | OA1      | OA1      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15793. I2C\_OA1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved      |
| 15:10 | RESERVED | R      | 0h      | Reserved      |
| 9:0   | OA1      | R/W    | 0h      | Own address 1 |

## 14.8.2.2.2.31 I2C\_OA2 Register

## 14.8.2.2.2.31.1 I2C\_OA2 Register (Offset = C8h) [reset = 0h]

I2C Own Address 2 Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00C8h         |
| I2C1            | 2001 00C8h         |
| I2C2            | 2002 00C8h         |
| I2C3            | 2003 00C8h         |
| MCU_I2C0        | 0490 00C8h         |
| WKUP_I2C0       | 2B20 00C8h         |

## Table 14-15794. Instance Table

## Figure 14-7817. I2C\_OA2 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | OA2      | OA2      |
| R        | R        | R        | R        | R        | R        | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| OA2      | OA2      | OA2      | OA2      | OA2      | OA2      | OA2      | OA2      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15795. I2C\_OA2 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved      |
| 15:10 | RESERVED | R      | 0h      | Reserved      |
| 9:0   | OA2      | R/W    | 0h      | Own address 2 |

<!-- image -->

<!-- image -->

## 14.8.2.2.2.32 I2C\_OA3 Register

## 14.8.2.2.2.32.1 I2C\_OA3 Register (Offset = CCh) [reset = 0h]

I2C Own Address 3 Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00CCh         |
| I2C1            | 2001 00CCh         |
| I2C2            | 2002 00CCh         |
| I2C3            | 2003 00CCh         |
| MCU_I2C0        | 0490 00CCh         |
| WKUP_I2C0       | 2B20 00CCh         |

## Table 14-15796. Instance Table

## Figure 14-7818. I2C\_OA3 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | OA3      | OA3      |
| R        | R        | R        | R        | R        | R        | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| OA3      | OA3      | OA3      | OA3      | OA3      | OA3      | OA3      | OA3      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15797. I2C\_OA3 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved      |
| 15:10 | RESERVED | R      | 0h      | Reserved      |
| 9:0   | OA3      | R/W    | 0h      | Own address 3 |

## 14.8.2.2.2.33 I2C\_ACTOA Register

## 14.8.2.2.2.33.1 I2C\_ACTOA Register (Offset = D0h) [reset = 0h]

I2C Active Own Address Register.

Return to Summary Table

## Table 14-15798. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00D0h         |
| I2C1            | 2001 00D0h         |
| I2C2            | 2002 00D0h         |
| I2C3            | 2003 00D0h         |
| MCU_I2C0        | 0490 00D0h         |
| WKUP_I2C0       | 2B20 00D0h         |

## Figure 14-7819. I2C\_ACTOA Name Register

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
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
|          | RESERVED |          |          | OA3_ACT  | OA2_ACT  | OA1_ACT  | OA0_ACT  |
|          | R        |          |          | R        | R        | R        | R        |
|          | 0h       |          |          | 0h       | 0h       | 0h       | 0h       |

## Table 14-15799. I2C\_ACTOA Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description          |
|-------|----------|--------|---------|----------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved             |
| 15:4  | RESERVED | R      | 0h      | Reserved             |
| 3     | OA3_ACT  | R      | 0h      | Own Address 3 active |
| 2     | OA2_ACT  | R      | 0h      | Own Address 2 active |
| 1     | OA1_ACT  | R      | 0h      | Own Address 1 active |
| 0     | OA0_ACT  | R      | 0h      | Own Address 0 active |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.2.2.34 I2C\_SBLOCK Register

## 14.8.2.2.2.34.1 I2C\_SBLOCK Register (Offset = D4h) [reset = 0h]

I2C Clock Blocking Enable Register.

Return to Summary Table

## Table 14-15800. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| I2C0            | 2000 00D4h         |
| I2C1            | 2001 00D4h         |
| I2C2            | 2002 00D4h         |
| I2C3            | 2003 00D4h         |
| MCU_I2C0        | 0490 00D4h         |
| WKUP_I2C0       | 2B20 00D4h         |

## Figure 14-7820. I2C\_SBLOCK Name Register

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
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
|          | RESERVED |          |          | OA3_EN   | OA2_EN   | OA1_EN   | OA0_EN   |
|          | R        |          |          | R/W      | R/W      | R/W      | R/W      |
|          | 0h       |          |          | 0h       | 0h       | 0h       | 0h       |

## Table 14-15801. I2C\_SBLOCK Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                 |
|-------|----------|--------|---------|---------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                    |
| 15:4  | RESERVED | R      | 0h      | Reserved                                    |
| 3     | OA3_EN   | R/W    | 0h      | Enable I2C Clock Blocking for Own Address 3 |
| 2     | OA2_EN   | R/W    | 0h      | Enable I2C Clock Blocking for Own Address 2 |
| 1     | OA1_EN   | R/W    | 0h      | Enable I2C Clock Blocking for Own Address 1 |
| 0     | OA0_EN   | R/W    | 0h      | Enable I2C Clock Blocking for Own Address 0 |

## 14.8.2.3 MCSPI

## MCSPI

14.8.2.3.1 MCSPI Summaries

## MCSPI Summaries

Table 14-15802. MCSPI Registers, Base Address=2010 0000h, Length=1024

| Offset   |   Length | Register Name      | MCSPI0 Physical Address   | MCSPI1 Physical Address   | MCSPI2 Physical Address   |
|----------|----------|--------------------|---------------------------|---------------------------|---------------------------|
| 0h       |       32 | MCSPI_HL_REV       | 2010 0000h                | 2011 0000h                | 2012 0000h                |
| 4h       |       32 | MCSPI_HL_HWINFO    | 2010 0004h                | 2011 0004h                | 2012 0004h                |
| 10h      |       32 | MCSPI_HL_SYSCONFIG | 2010 0010h                | 2011 0010h                | 2012 0010h                |
| 100h     |       32 | MCSPI_REVISION     | 2010 0100h                | 2011 0100h                | 2012 0100h                |
| 110h     |       32 | MCSPI_SYSCONFIG    | 2010 0110h                | 2011 0110h                | 2012 0110h                |
| 114h     |       32 | MCSPI_SYSSTATUS    | 2010 0114h                | 2011 0114h                | 2012 0114h                |
| 118h     |       32 | MCSPI_IRQSTATUS    | 2010 0118h                | 2011 0118h                | 2012 0118h                |
| 11Ch     |       32 | MCSPI_IRQENABLE    | 2010 011Ch                | 2011 011Ch                | 2012 011Ch                |
| 120h     |       32 | MCSPI_WAKEUPENABLE | 2010 0120h                | 2011 0120h                | 2012 0120h                |
| 124h     |       32 | MCSPI_SYST         | 2010 0124h                | 2011 0124h                | 2012 0124h                |
| 128h     |       32 | MCSPI_MODULCTRL    | 2010 0128h                | 2011 0128h                | 2012 0128h                |
| 12Ch     |       32 | MCSPI_CH0CONF      | 2010 012Ch                | 2011 012Ch                | 2012 012Ch                |
| 130h     |       32 | MCSPI_CH0STAT      | 2010 0130h                | 2011 0130h                | 2012 0130h                |
| 134h     |       32 | MCSPI_CH0CTRL      | 2010 0134h                | 2011 0134h                | 2012 0134h                |
| 138h     |       32 | MCSPI_TX0          | 2010 0138h                | 2011 0138h                | 2012 0138h                |
| 13Ch     |       32 | MCSPI_RX0          | 2010 013Ch                | 2011 013Ch                | 2012 013Ch                |
| 140h     |       32 | MCSPI_CH1CONF      | 2010 0140h                | 2011 0140h                | 2012 0140h                |
| 144h     |       32 | MCSPI_CH1STAT      | 2010 0144h                | 2011 0144h                | 2012 0144h                |
| 148h     |       32 | MCSPI_CH1CTRL      | 2010 0148h                | 2011 0148h                | 2012 0148h                |
| 14Ch     |       32 | MCSPI_TX1          | 2010 014Ch                | 2011 014Ch                | 2012 014Ch                |
| 150h     |       32 | MCSPI_RX1          | 2010 0150h                | 2011 0150h                | 2012 0150h                |
| 154h     |       32 | MCSPI_CH2CONF      | 2010 0154h                | 2011 0154h                | 2012 0154h                |
| 158h     |       32 | MCSPI_CH2STAT      | 2010 0158h                | 2011 0158h                | 2012 0158h                |
| 15Ch     |       32 | MCSPI_CH2CTRL      | 2010 015Ch                | 2011 015Ch                | 2012 015Ch                |
| 160h     |       32 | MCSPI_TX2          | 2010 0160h                | 2011 0160h                | 2012 0160h                |
| 164h     |       32 | MCSPI_RX2          | 2010 0164h                | 2011 0164h                | 2012 0164h                |
| 168h     |       32 | MCSPI_CH3CONF      | 2010 0168h                | 2011 0168h                | 2012 0168h                |
| 16Ch     |       32 | MCSPI_CH3STAT      | 2010 016Ch                | 2011 016Ch                | 2012 016Ch                |
| 170h     |       32 | MCSPI_CH3CTRL      | 2010 0170h                | 2011 0170h                | 2012 0170h                |
| 174h     |       32 | MCSPI_TX3          | 2010 0174h                | 2011 0174h                | 2012 0174h                |
| 178h     |       32 | MCSPI_RX3          | 2010 0178h                | 2011 0178h                | 2012 0178h                |
| 17Ch     |       32 | MCSPI_XFERLEVEL    | 2010 017Ch                | 2011 017Ch                | 2012 017Ch                |
| 180h     |       32 | MCSPI_DAFTX        | 2010 0180h                | 2011 0180h                | 2012 0180h                |
| 1A0h     |       32 | MCSPI_DAFRX        | 2010 01A0h                | 2011 01A0h                | 2012 01A0h                |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Table 14-15803. MCSPI Registers, Base Address=2010 0000h, Length=1024

| Offset   |   Length | Register Name      | MCU_MCSPI0 Physical Address   | MCU_MCSPI1 Physical Address   |
|----------|----------|--------------------|-------------------------------|-------------------------------|
| 0h       |       32 | MCSPI_HL_REV       | 04B0 0000h                    | 04B1 0000h                    |
| 4h       |       32 | MCSPI_HL_HWINFO    | 04B0 0004h                    | 04B1 0004h                    |
| 10h      |       32 | MCSPI_HL_SYSCONFIG | 04B0 0010h                    | 04B1 0010h                    |
| 100h     |       32 | MCSPI_REVISION     | 04B0 0100h                    | 04B1 0100h                    |
| 110h     |       32 | MCSPI_SYSCONFIG    | 04B0 0110h                    | 04B1 0110h                    |
| 114h     |       32 | MCSPI_SYSSTATUS    | 04B0 0114h                    | 04B1 0114h                    |
| 118h     |       32 | MCSPI_IRQSTATUS    | 04B0 0118h                    | 04B1 0118h                    |
| 11Ch     |       32 | MCSPI_IRQENABLE    | 04B0 011Ch                    | 04B1 011Ch                    |
| 120h     |       32 | MCSPI_WAKEUPENABLE | 04B0 0120h                    | 04B1 0120h                    |
| 124h     |       32 | MCSPI_SYST         | 04B0 0124h                    | 04B1 0124h                    |
| 128h     |       32 | MCSPI_MODULCTRL    | 04B0 0128h                    | 04B1 0128h                    |
| 12Ch     |       32 | MCSPI_CH0CONF      | 04B0 012Ch                    | 04B1 012Ch                    |
| 130h     |       32 | MCSPI_CH0STAT      | 04B0 0130h                    | 04B1 0130h                    |
| 134h     |       32 | MCSPI_CH0CTRL      | 04B0 0134h                    | 04B1 0134h                    |
| 138h     |       32 | MCSPI_TX0          | 04B0 0138h                    | 04B1 0138h                    |
| 13Ch     |       32 | MCSPI_RX0          | 04B0 013Ch                    | 04B1 013Ch                    |
| 140h     |       32 | MCSPI_CH1CONF      | 04B0 0140h                    | 04B1 0140h                    |
| 144h     |       32 | MCSPI_CH1STAT      | 04B0 0144h                    | 04B1 0144h                    |
| 148h     |       32 | MCSPI_CH1CTRL      | 04B0 0148h                    | 04B1 0148h                    |
| 14Ch     |       32 | MCSPI_TX1          | 04B0 014Ch                    | 04B1 014Ch                    |
| 150h     |       32 | MCSPI_RX1          | 04B0 0150h                    | 04B1 0150h                    |
| 154h     |       32 | MCSPI_CH2CONF      | 04B0 0154h                    | 04B1 0154h                    |
| 158h     |       32 | MCSPI_CH2STAT      | 04B0 0158h                    | 04B1 0158h                    |
| 15Ch     |       32 | MCSPI_CH2CTRL      | 04B0 015Ch                    | 04B1 015Ch                    |
| 160h     |       32 | MCSPI_TX2          | 04B0 0160h                    | 04B1 0160h                    |
| 164h     |       32 | MCSPI_RX2          | 04B0 0164h                    | 04B1 0164h                    |
| 168h     |       32 | MCSPI_CH3CONF      | 04B0 0168h                    | 04B1 0168h                    |
| 16Ch     |       32 | MCSPI_CH3STAT      | 04B0 016Ch                    | 04B1 016Ch                    |
| 170h     |       32 | MCSPI_CH3CTRL      | 04B0 0170h                    | 04B1 0170h                    |
| 174h     |       32 | MCSPI_TX3          | 04B0 0174h                    | 04B1 0174h                    |
| 178h     |       32 | MCSPI_RX3          | 04B0 0178h                    | 04B1 0178h                    |
| 17Ch     |       32 | MCSPI_XFERLEVEL    | 04B0 017Ch                    | 04B1 017Ch                    |
| 180h     |       32 | MCSPI_DAFTX        | 04B0 0180h                    | 04B1 0180h                    |
| 1A0h     |       32 | MCSPI_DAFRX        | 04B0 01A0h                    | 04B1 01A0h                    |

14.8.2.3.2 MCSPI Registers

MCSPI Registers

## 14.8.2.3.2.1 MCSPI\_HL\_REV Register

## 14.8.2.3.2.1.1 MCSPI\_HL\_REV Register (Offset = 0h) [reset = 40301A0Bh]

IP Revision Identifier (X.Y.R) Used by software to track features, bugs, and compatibility

Return to Summary Table

Table 14-15804. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0000h         |
| MCSPI1          | 2011 0000h         |
| MCSPI2          | 2012 0000h         |
| MCU_MCSPI0      | 04B0 0000h         |
| MCU_MCSPI1      | 04B1 0000h         |

## Figure 14-7821. MCSPI\_HL\_REV Name Register

| 31     | 30     | 29      | 28      | 27      | 26      | 25      | 24      |
|--------|--------|---------|---------|---------|---------|---------|---------|
| SCHEME | SCHEME | RSVD    | RSVD    | FUNC    | FUNC    | FUNC    | FUNC    |
| R      | R      | R       | R       | R       | R       | R       | R       |
| 1h     | 1h     | 0h      | 0h      | 30h     | 30h     | 30h     | 30h     |
| 23     | 22     | 21      | 20      | 19      | 18      | 17      | 16      |
| FUNC   | FUNC   | FUNC    | FUNC    | FUNC    | FUNC    | FUNC    | FUNC    |
| R      | R      | R       | R       | R       | R       | R       | R       |
| 30h    | 30h    | 30h     | 30h     | 30h     | 30h     | 30h     | 30h     |
| 15     | 14     | 13      | 12      | 11      | 10      | 9       | 8       |
| R_RTL  | R_RTL  | R_RTL   | R_RTL   | R_RTL   | X_MAJOR | X_MAJOR | X_MAJOR |
| R      | R      | R       | R       | R       | R       | R       | R       |
| 3h     | 3h     | 3h      | 3h      | 3h      | 2h      | 2h      | 2h      |
| 7      | 6      | 5       | 4       | 3       | 2       | 1       | 0       |
| CUSTOM | CUSTOM | Y_MINOR | Y_MINOR | Y_MINOR | Y_MINOR | Y_MINOR | Y_MINOR |
| R      | R      | R       | R       | R       | R       | R       | R       |
| 0h     | 0h     | Bh      | Bh      | Bh      | Bh      | Bh      | Bh      |

## Table 14-15805. MCSPI\_HL\_REV Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | Used to distinguish between old scheme and current                                                                                                                                                                                                                                                                                                                                                                                   |
| 29:28 | RSVD    | R      | 0h      | Reserved These bits are initialized to zero, and writes to them are ignored                                                                                                                                                                                                                                                                                                                                                          |
| 27:16 | FUNC    | R      | 30h     | Function indicates a software compatible module family If there is no level of software compatibility a new Func number [and hence REVISION] should be assigned                                                                                                                                                                                                                                                                      |
| 15:11 | R_RTL   | R      | 3h      | RTL Version [R], maintained by IP design owner RTL follows a numbering such as XYRZ which are explained in this table R changes ONLY when: [1] PDS uploads occur which may have been due to spec changes [2] Bug fixes occur [3] Resets to '0' when X or Y changes Design team has an internal 'Z' [customer invisible] number which increments on every drop that happens due to DV and RTL updates Z resets to 0 when R increments |
| 10:8  | X_MAJOR | R      | 2h      | Major Revision [X], maintained by IP specification owner X changes ONLY when: [1] There is a major feature addition An example would be adding Controller Mode to Utopia Level2 The Func field [or Class/ Type in old PID format] will remain the same X does NOT change due to: [1] Bug fixes [2] Change in feature parameters                                                                                                      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15805. MCSPI\_HL\_REV Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:6   | CUSTOM  | R      | 0h      | Indicates a special version for a particular device Consequence of use may avoid use of standard Chip Support Library [CSL] / Drivers                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 5:0   | Y_MINOR | R      | Bh      | Minor Revision [Y], maintained by IP specification owner Y changes ONLY when: [1] Features are scaled [up or down] Flexibility exists in that this feature scalability may either be represented in the Y change or a specific register in the IP that indicates which features are exactly available [2] When feature creeps from Is-Not list to Is list But this may not be the case once it sees silicon; in which case X will change Y does NOT change due to: [1] Bug fixes [2] Typos or clarifications [3] major functional/feature change/addition/ deletion Instead these changes may be reflected via R, S, X as applicable Spec owner maintains a customer-invisible number 'S' which changes due to: [1] Typos/clarifications [2] Bug documentation Note that this bug is not due to a spec change but due to implementation Nevertheless, the spec tracks the IP bugs An RTL release [say for silicon PG11] that occurs due to bug fix should document the corresponding spec number [XYS] in its release notes |

## 14.8.2.3.2.2 MCSPI\_HL\_HWINFO Register

## 14.8.2.3.2.2.1 MCSPI\_HL\_HWINFO Register (Offset = 4h) [reset = 9h]

Information about the IP module's hardware configuration, i.e. typically the module's HDL generics (if any). Actual field format and encoding is up to the module's designer to decide.

Return to Summary Table

Table 14-15806. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0004h         |
| MCSPI1          | 2011 0004h         |
| MCSPI2          | 2012 0004h         |
| MCU_MCSPI0      | 04B0 0004h         |
| MCU_MCSPI1      | 04B1 0004h         |

## Figure 14-7822. MCSPI\_HL\_HWINFO Name Register

| 31   | 30      | 29   | 28   | 27      | 26   | 25   | 24      |
|------|---------|------|------|---------|------|------|---------|
| RSVD | RSVD    | RSVD | RSVD | RSVD    | RSVD | RSVD | RSVD    |
| R    | R       | R    | R    | R       | R    | R    | R       |
| 0h   | 0h      | 0h   | 0h   | 0h      | 0h   | 0h   | 0h      |
| 23   | 22      | 21   | 20   | 19      | 18   | 17   | 16      |
| RSVD | RSVD    | RSVD | RSVD | RSVD    | RSVD | RSVD | RSVD    |
| R    | R       | R    | R    | R       | R    | R    | R       |
| 0h   | 0h      | 0h   | 0h   | 0h      | 0h   | 0h   | 0h      |
| 15   | 14      | 13   | 12   | 11      | 10   | 9    | 8       |
| RSVD | RSVD    | RSVD | RSVD | RSVD    | RSVD | RSVD | RSVD    |
| R    | R       | R    | R    | R       | R    | R    | R       |
| 0h   | 0h      | 0h   | 0h   | 0h      | 0h   | 0h   | 0h      |
| 7    | 6       | 5    | 4    | 3       | 2    | 1    | 0       |
| RSVD | RETMODE |      |      | FFNBYTE |      |      | USEFIFO |
| R    | R       |      |      | R       |      |      | R       |
| 0h   | 0h      |      |      | 4h      |      |      | 1h      |

## Table 14-15807. MCSPI\_HL\_HWINFO Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:7  | RSVD    | R      | 0h      | Reserved These bits are initialized to zero, and writes to them are ignored                                                                                                                                                                                                |
| 6     | RETMODE | R      | 0h      | This bit field indicates whether the retention mode is supported using the pin PIRFFRET 0 Retention mode disabled 1 Retention mode enabled                                                                                                                                 |
| 5:1   | FFNBYTE | R      | 4h      | FIFO number of byte generic parameter This register defines the value of FFNBYTE generic parameter, only MSB bits from 8 down to 4 are taken into account 1 FIFO 16 bytes depth 2 FIFO 32 bytes depth 4 FIFO 64 bytes depth 8 FIFO 128 bytes depth 10 FIFO 256 bytes depth |

<!-- image -->

<!-- image -->

## Table 14-15807. MCSPI\_HL\_HWINFO Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | USEFIFO | R      | 1h      | Use of a FIFO enable: This bit field indicates if a FIFO is integrated within controller design with its management 0 FIFO not implemented in design 1 FIFO and its management implemented in design with depth defined by FFNBYTE generic |

## 14.8.2.3.2.3 MCSPI\_HL\_SYSCONFIG Register

## 14.8.2.3.2.3.1 MCSPI\_HL\_SYSCONFIG Register (Offset = 10h) [reset = 8h]

Clock management configuration

Return to Summary Table

Table 14-15808. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0010h         |
| MCSPI1          | 2011 0010h         |
| MCSPI2          | 2012 0010h         |
| MCU_MCSPI0      | 04B0 0010h         |
| MCU_MCSPI1      | 04B1 0010h         |

## Figure 14-7823. MCSPI\_HL\_SYSCONFIG Name Register

| 31   | 30   | 29   | 28   | 27       | 26       | 25      | 24        |
|------|------|------|------|----------|----------|---------|-----------|
| RSVD | RSVD | RSVD | RSVD | RSVD     | RSVD     | RSVD    | RSVD      |
| R    | R    | R    | R    | R        | R        | R       | R         |
| 0h   | 0h   | 0h   | 0h   | 0h       | 0h       | 0h      | 0h        |
| 23   | 22   | 21   | 20   | 19       | 18       | 17      | 16        |
| RSVD | RSVD | RSVD | RSVD | RSVD     | RSVD     | RSVD    | RSVD      |
| R    | R    | R    | R    | R        | R        | R       | R         |
| 0h   | 0h   | 0h   | 0h   | 0h       | 0h       | 0h      | 0h        |
| 15   | 14   | 13   | 12   | 11       | 10       | 9       | 8         |
| RSVD | RSVD | RSVD | RSVD | RSVD     | RSVD     | RSVD    | RSVD      |
| R    | R    | R    | R    | R        | R        | R       | R         |
| 0h   | 0h   | 0h   | 0h   | 0h       | 0h       | 0h      | 0h        |
| 7    | 6    | 5    | 4    | 3        | 2        | 1       | 0         |
| RSVD | RSVD | RSVD | RSVD | IDLEMODE | IDLEMODE | FREEEMU | SOFTRESET |
| R    | R    | R    | R    | R/W      | R/W      | R/W     | R/W       |
| 0h   | 0h   | 0h   | 0h   | 2h       | 2h       | 0h      | 0h        |

## Table 14-15809. MCSPI\_HL\_SYSCONFIG Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description   |
|-------|---------|--------|---------|---------------|
| 31:4  | RSVD    | R      | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15809. MCSPI\_HL\_SYSCONFIG Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3:2   | IDLEMODE  | R/W    | 2h      | Configuration of the local target state management mode By definition, target can handle read/write transaction as long as it is out of IDLE state 0 Force-idle mode: local target's IDLE state follows (acknowledges) the system's clock stop requests unconditionally, that is, regardless of the IP module's internal requirements. Backup mode, for debug only. 1 No-idle mode: local target never enters IDLE state. Backup mode, for debug only. 2 Smart-idle mode: local target's IDLE state eventually follows (acknowledges) the system's clock stop requests, depending on the IP module's internal requirements. IP module shall not generate (IRQ- or DMA- request-related) wake-up events. 3 Smart-idle wake-up-capable mode: local target's IDLE state eventually follows (acknowledges) the system's clock stop requests, depending on the IP module's internal requirements. IP module may generate (IRQ- or DMA-request-related) wake-up events when in IDLE state. |
| 1     | FREEEMU   | R/W    | 0h      | Sensitivity to emulation [debug] suspend input signal 0 IP module is sensitive to emulation suspend. 1 IP module is not sensitive to emulation suspend.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 0     | SOFTRESET | R/W    | 0h      | Software reset [Optional] 0 Reset done, no pending action 1 Initiate software reset                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

## 14.8.2.3.2.4 MCSPI\_REVISION Register

## 14.8.2.3.2.4.1 MCSPI\_REVISION Register (Offset = 100h) [reset = 2Bh]

This register contains the hard coded RTL revision number.

Return to Summary Table

Table 14-15810. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0100h         |
| MCSPI1          | 2011 0100h         |
| MCSPI2          | 2012 0100h         |
| MCU_MCSPI0      | 04B0 0100h         |
| MCU_MCSPI1      | 04B1 0100h         |

## Figure 14-7824. MCSPI\_REVISION Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 | RESERVED_13 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| REV         | REV         | REV         | REV         | REV         | REV         | REV         | REV         |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 2Bh         | 2Bh         | 2Bh         | 2Bh         | 2Bh         | 2Bh         | 2Bh         | 2Bh         |

## Table 14-15811. MCSPI\_REVISION Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                              |
|-------|-------------|--------|---------|------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_13 | R      | 0h      | Reads returns 0                                                                          |
| 7:0   | REV         | R      | 2Bh     | IP revision [7:4] Major revision [3:0] Minor revision Examples: 0x10 for 10, 0x21 for 21 |

<!-- image -->

<!-- image -->

## 14.8.2.3.2.5 MCSPI\_SYSCONFIG Register

## 14.8.2.3.2.5.1 MCSPI\_SYSCONFIG Register (Offset = 110h) [reset = 15h]

This register allows controlling various parameters of the OCP interface.

Return to Summary Table

## Table 14-15812. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0110h         |
| MCSPI1          | 2011 0110h         |
| MCSPI2          | 2012 0110h         |
| MCU_MCSPI0      | 04B0 0110h         |
| MCU_MCSPI1      | 04B1 0110h         |

## Figure 14-7825. MCSPI\_SYSCONFIG Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25            | 24            |
|-------------|-------------|-------------|-------------|-------------|-------------|---------------|---------------|
| RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14   | RESERVED_14   |
| R           | R           | R           | R           | R           | R           | R             | R             |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h            | 0h            |
| 23          | 22          | 21          | 20          | 19          | 18          | 17            | 16            |
| RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14   | RESERVED_14   |
| R           | R           | R           | R           | R           | R           | R             | R             |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h            | 0h            |
| 15          | 14          | 13          | 12          | 11          | 10          | 9             | 8             |
| RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14 | RESERVED_14 | CLOCKACTIVITY | CLOCKACTIVITY |
| R           | R           | R           | R           | R           | R           | R/W           | R/W           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h            | 0h            |
| 7           | 6           | 5           | 4           | 3           | 2           | 1             | 0             |
|             | RESERVED_15 |             | SIDLEMODE   | SIDLEMODE   | ENAWAKEUP   | SOFTRESET     | AUTOIDLE      |
|             | R           |             | R/W         | R/W         | R/W         | R/W           | R/W           |
|             | 0h          |             | 2h          | 2h          | 1h          | 0h            | 1h            |

## Table 14-15813. MCSPI\_SYSCONFIG Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                                                       |
|-------|---------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED_14   | R      | 0h      | Reads returns 0                                                                                                                                                                                                                                                                                   |
| 9:8   | CLOCKACTIVITY | R/W    | 0h      | Clocks activity during wake up mode period 0 Interface and functional clocks may be switched off. 1 Interface clock is maintained. Functional clock may be switched off. 2 Functional clock is maintained. Interface clock may be switched off. 3 Interface and functional clocks are maintained. |
| 7:5   | RESERVED_15   | R      | 0h      | Reads returns 0                                                                                                                                                                                                                                                                                   |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15813. MCSPI\_SYSCONFIG Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4:3   | SIDLEMODE | R/W    | 2h      | Power management 0 If an IDLE request is detected, the MCSPI acknowledges it unconditionally and goes in inactive mode. Interrupt, DMA requests and wake-up lines are unconditionally deasserted and the module wake-up capability is deactivated even if the MCSPI_SYSCONFIG[2] ENAWAKEUP bit is set. 1 If an IDLE request is detected, the request is ignored and the module does not switch to wake-up mode, and keeps on behaving normally. 2 If an IDLE request is detected, the module will switch to wake-up mode based on its internal activity, and the wake-up capability can be used if the bit MCSPI_SYSCONFIG[2] ENAWAKEUP is set. 3 Reserved - do not use. |
| 2     | ENAWAKEUP | R/W    | 1h      | WakeUp feature control 0 Wake-up capability is disabled. 1 Wake-up capability is enabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 1     | SOFTRESET | R/W    | 0h      | Software reset During reads it always returns 0 0 (write) Normal mode 1 (write) Set this bit to 1 to trigger a module reset. The bit is automatically reset by the hardware.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 0     | AUTOIDLE  | R/W    | 1h      | Internal OCP Clock gating strategy 0 Interface clock is free-running. 1 Automatic interface clock gating strategy is applied, based on the configuration interface activity.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

## 14.8.2.3.2.6 MCSPI\_SYSSTATUS Register

## 14.8.2.3.2.6.1 MCSPI\_SYSSTATUS Register (Offset = 114h) [reset = 1h]

This register provides status information about the module excluding the interrupt status information

Return to Summary Table

## Table 14-15814. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0114h         |
| MCSPI1          | 2011 0114h         |
| MCSPI2          | 2012 0114h         |
| MCU_MCSPI0      | 04B0 0114h         |
| MCU_MCSPI1      | 04B1 0114h         |

## Figure 14-7826. MCSPI\_SYSSTATUS Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESERVED_16 | RESETDONE   |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 1h          |

## Table 14-15815. MCSPI\_SYSSTATUS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                    |
|-------|-------------|--------|---------|--------------------------------------------------------------------------------|
| 31:1  | RESERVED_16 | R      | 0h      | Reserved for module specific status information Read returns 0                 |
| 0     | RESETDONE   | R      | 1h      | Internal Reset Monitoring 0 Internal module reset is ongoing 1 Reset completed |

## 14.8.2.3.2.7 MCSPI\_IRQSTATUS Register

## 14.8.2.3.2.7.1 MCSPI\_IRQSTATUS Register (Offset = 118h) [reset = 0h]

The interrupt status regroups all the status of the module internal events that can generate an interrupt Return to Summary Table

Table 14-15816. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0118h         |
| MCSPI1          | 2011 0118h         |
| MCSPI2          | 2012 0118h         |
| MCU_MCSPI0      | 04B0 0118h         |
| MCU_MCSPI1      | 04B1 0118h         |

Figure 14-7827. MCSPI\_IRQSTATUS Name Register

| 31             | 30         | 29            | 28         | 27             | 26         | 25          | 24         |
|----------------|------------|---------------|------------|----------------|------------|-------------|------------|
| RESERVED_8     | RESERVED_8 | RESERVED_8    | RESERVED_8 | RESERVED_8     | RESERVED_8 | RESERVED_8  | RESERVED_8 |
| 22             | 22         | 22            | 22         | 22             | 22         | 22          | 22         |
| 21             | 21         | 21            | 21         | 21             | 21         | 21          | 21         |
| 23 20          | 19         | 18            | 17         | 16 EOW         | RESERVED_8 | WKS         | R          |
| R/W1TS         | R/W1TS     | R/W1TS        | R/W1TS     | R/W1TS         | R/W1TS     | R/W1TS      | 0h         |
|                |            |               |            |                |            | 0h          | 0h         |
|                |            |               |            |                |            | 15          | 14         |
| 13             | 12         | 11            | 10         | 9              | 8          | RESERVED_7  | RX3_FULL   |
| TX3_UNDERFL OW | TX3_EMPTY  | RESERVED_9    | RX2_FULL   | TX2_UNDERFL OW | TX2_EMPTY  | R           | R/W1TS     |
| R/W1TS         | R/W1TS     | R             | R/W1TS     | R/W1TS         | R/W1TS     | 0h          | 0h         |
| 0h             | 0h         | 0h            | 0h         | 0h             | 0h         | 7           | 6          |
| 5              | 4          | 3             | 2          | 1              | 0          | RESERVED_10 | RX1_FULL   |
| TX1_UNDERFL OW | TX1_EMPTY  | RX0_OVERFL OW | RX0_FULL   | TX0_UNDERFL OW | TX0_EMPTY  | R           | R/W1TS     |
| R/W1TS         | R/W1TS     | R/W1TS        | R/W1TS     | R/W1TS         | R/W1TS     | 0h          | 0h         |
| 0h             | 0h         | 0h            | 0h         | 0h             | 0h         |             |            |

## Table 14-15817. MCSPI\_IRQSTATUS Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                        |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:18 | RESERVED_8 | R      | 0h      | Reads returns 0                                                                                                                                                                                    |
| 17    | EOW        | R/W1TS | 0h      | End of word count event when a channel is enabled using the FIFO buffer and the channel had sent the number of SPI word defined by MCSPI_XFERLEVEL[WCNT] 0 Event false 1 Event status bit is reset |
| 16    | WKS        | R/W1TS | 0h      | Wake Up event in responder mode when an active control signal is detected on the SPIEN line programmed in the field MCSPI_CH0CONF[SPIENSLV] 0 Event status bit unchanged 1 Event is pending        |
| 15    | RESERVED_7 | R      | 0h      | Reads returns 0                                                                                                                                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15817. MCSPI\_IRQSTATUS Register Field Descriptions (continued)

|   Bit | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                        |
|-------|---------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|    14 | RX3_FULL      | R/W1TS | 0h      | Receiver register is full or almost full Only when Channel 3 is enabled 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                            |
|    13 | TX3_UNDERFLOW | R/W1TS | 0h      | Transmitter register underflow Only when Channel 3 is enabled The transmitter register is empty [not updated by Host or DMA with new data] before its time slot assignment Exception: No TX_underflow event when no data has been loaded into the transmitter register since channel has been enabled 0 Event status bit unchanged |
|    12 | TX3_EMPTY     | R/W1TS | 0h      | Transmitter register is empty or almost empty Note: Enabling the channel automatically rises this event 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                            |
|    11 | RESERVED_9    | R      | 0h      | Reads returns 0                                                                                                                                                                                                                                                                                                                    |
|    10 | RX2_FULL      | R/W1TS | 0h      | Receiver register full or almost full Channel 2 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                                                    |
|     9 | TX2_UNDERFLOW | R/W1TS | 0h      | Transmitter register underflow Channel 2 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                                                           |
|     8 | TX2_EMPTY     | R/W1TS | 0h      | Transmitter register empty or almost empty Channel 2 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                                               |
|     7 | RESERVED_10   | R      | 0h      | Reads returns 0                                                                                                                                                                                                                                                                                                                    |
|     6 | RX1_FULL      | R/W1TS | 0h      | Receiver register full or almost full Channel 1 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                                                    |
|     5 | TX1_UNDERFLOW | R/W1TS | 0h      | Transmitter register underflow Channel 1 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                                                           |
|     4 | TX1_EMPTY     | R/W1TS | 0h      | Transmitter register empty or almost empty Channel 1 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                                               |
|     3 | RX0_OVERFLOW  | R/W1TS | 0h      | Receiver register overflow [responder mode only] Channel 0 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                                         |
|     2 | RX0_FULL      | R/W1TS | 0h      | Receiver register full or almost full Channel 0 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                                                    |
|     1 | TX0_UNDERFLOW | R/W1TS | 0h      | Transmitter register underflow Channel 0 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                                                           |
|     0 | TX0_EMPTY     | R/W1TS | 0h      | Transmitter register empty or almost empty Channel 0 0 Event status bit unchanged 1 Event is pending                                                                                                                                                                                                                               |

## 14.8.2.3.2.8 MCSPI\_IRQENABLE Register

## 14.8.2.3.2.8.1 MCSPI\_IRQENABLE Register (Offset = 11Ch) [reset = 0h]

This register allows to enable/disable the module internal sources of interrupt, on an event-by-event basis.

Return to Summary Table

## Table 14-15818. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 011Ch         |
| MCSPI1          | 2011 011Ch         |
| MCSPI2          | 2012 011Ch         |
| MCU_MCSPI0      | 04B0 011Ch         |
| MCU_MCSPI1      | 04B1 011Ch         |

## Figure 14-7828. MCSPI\_IRQENABLE Name Register

| 31                    | 30                | 29                   | 28               | 27                    | 26                | 25         | 24               |
|-----------------------|-------------------|----------------------|------------------|-----------------------|-------------------|------------|------------------|
| RESERVED_5            | RESERVED_5        | RESERVED_5           | RESERVED_5       | RESERVED_5            | RESERVED_5        | RESERVED_5 | RESERVED_5       |
| 22                    | 22                | 22                   | 22               | 22                    | 22                | 22         | 22               |
| 21                    | 21                | 21                   | 21               | 21                    | 21                | 21         | 21               |
| 23 20                 | 19                | 18                   | 17               | 16 EOW_ENABLE         | RESERVED_5        | WKE        | R                |
| R/W                   | R/W               | R/W                  | R/W              | R/W                   | R/W               | R/W        | 0h               |
|                       |                   |                      |                  |                       |                   | 0h         | 0h               |
|                       |                   |                      |                  |                       |                   | 15         | 14               |
| 13                    | 12                | 11                   | 10               | 9                     | 8                 | RESERVED_4 | RX3_FULL_EN ABLE |
| TX3_UNDERFL OW_ENABLE | TX3_EMPTY_E NABLE | RESERVED_6           | RX2_FULL_EN ABLE | TX2_UNDERFL OW_ENABLE | TX2_EMPTY_E NABLE | R          | R/W              |
| R/W                   | R/W               | R                    | R/W              | R/W                   | R/W               | 0h         | 0h               |
| 0h                    | 0h                | 0h                   | 0h               | 0h                    | 0h                | 7          | 6                |
| 5                     | 4                 | 3                    | 2                | 1                     | 0                 | RESERVED_3 | RX1_FULL_EN ABLE |
| TX1_UNDERFL OW_ENABLE | TX1_EMPTY_E NABLE | RX0_OVERFL OW_ENABLE | RX0_FULL_EN ABLE | TX0_UNDERFL OW_ENABLE | TX0_EMPTY_E NABLE | R          | R/W              |
| R/W                   | R/W               | R/W                  | R/W              | R/W                   | R/W               | 0h         | 0h               |
| 0h                    | 0h                | 0h                   | 0h               | 0h                    | 0h                |            |                  |

## Table 14-15819. MCSPI\_IRQENABLE Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                           |
|-------|-----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:18 | RESERVED_5      | R      | 0h      | Reads return 0                                                                                                                                                                                        |
| 17    | EOW_ENABLE      | R/W    | 0h      | End of Word count Interrupt Enable 0 Interrupt disabled 1 Interrupt enabled                                                                                                                           |
| 16    | WKE             | R/W    | 0h      | Wake Up event interrupt Enable in responder mode when an active control signal is detected on the SPIEN line programmed in the field MCSPI_CH0CONF[SPIENSLV] 0 Interrupt disabled 1 Interrupt enabled |
| 15    | RESERVED_4      | R      | 0h      | Reads returns 0                                                                                                                                                                                       |
| 14    | RX3_FULL_ENABLE | R/W    | 0h      | Receiver register Full Interrupt Enable Ch 3 0 Interrupt disabled 1 Interrupt enabled                                                                                                                 |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

|   Bit | Field                 | Type   | Reset   | Description                                                                                   |
|-------|-----------------------|--------|---------|-----------------------------------------------------------------------------------------------|
|    13 | TX3_UNDERFLOW_ENA BLE | R/W    | 0h      | Transmitter register Underflow Interrupt Enable Ch 3 0 Interrupt disabled 1 Interrupt enabled |
|    12 | TX3_EMPTY_ENABLE      | R/W    | 0h      | Transmitter register Empty Interrupt Enable Ch3 0 Interrupt disabled 1 Interrupt enabled      |
|    11 | RESERVED_6            | R      | 0h      | Reads return 0                                                                                |
|    10 | RX2_FULL_ENABLE       | R/W    | 0h      | Receiver register Full Interrupt Enable Ch 2 0 Interrupt disabled 1 Interrupt enabled         |
|     9 | TX2_UNDERFLOW_ENA BLE | R/W    | 0h      | Transmitter register Underflow Interrupt Enable Ch 2 0 Interrupt disabled 1 Interrupt enabled |
|     8 | TX2_EMPTY_ENABLE      | R/W    | 0h      | Transmitter register Empty Interrupt Enable Ch 2 0 Interrupt disabled 1 Interrupt enabled     |
|     7 | RESERVED_3            | R      | 0h      | Reads return 0                                                                                |
|     6 | RX1_FULL_ENABLE       | R/W    | 0h      | Receiver register Full Interrupt Enable Ch 1 0 Interrupt disabled 1 Interrupt enabled         |
|     5 | TX1_UNDERFLOW_ENA BLE | R/W    | 0h      | Transmitter register Underflow Interrupt Enable Ch 1 0 Interrupt disabled 1 Interrupt enabled |
|     4 | TX1_EMPTY_ENABLE      | R/W    | 0h      | Transmitter register Empty Interrupt Enable Ch 1 0 Interrupt disabled 1 Interrupt enabled     |
|     3 | RX0_OVERFLOW_ENAB LE  | R/W    | 0h      | Receiver register Overflow Interrupt Enable Ch 0 0 Interrupt disabled 1 Interrupt enabled     |
|     2 | RX0_FULL_ENABLE       | R/W    | 0h      | Receiver register Full Interrupt Enable Ch 0 0 Interrupt disabled 1 Interrupt enabled         |
|     1 | TX0_UNDERFLOW_ENA BLE | R/W    | 0h      | Transmitter register Underflow Interrupt Enable Ch 0 0 Interrupt disabled 1 Interrupt enabled |
|     0 | TX0_EMPTY_ENABLE      | R/W    | 0h      | Transmitter register Empty Interrupt Enable Ch 0 0 Interrupt disabled 1 Interrupt enabled     |

## Table 14-15819. MCSPI\_IRQENABLE Register Field Descriptions (continued)

## 14.8.2.3.2.9 MCSPI\_WAKEUPENABLE Register

## 14.8.2.3.2.9.1 MCSPI\_WAKEUPENABLE Register (Offset = 120h) [reset = 0h]

The wakeup enable register allows to enable/disable the module internal sources of wakeup on event-by-event basis.

Return to Summary Table

Table 14-15820. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0120h         |
| MCSPI1          | 2011 0120h         |
| MCSPI2          | 2012 0120h         |
| MCU_MCSPI0      | 04B0 0120h         |
| MCU_MCSPI1      | 04B1 0120h         |

## Figure 14-7829. MCSPI\_WAKEUPENABLE Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | RESERVED_18 | WKEN        |
| R           | R           | R           | R           | R           | R           | R           | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15821. MCSPI\_WAKEUPENABLE Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                         |
|-------|-------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED_18 | R      | 0h      | Reads returns 0                                                                                                                                                                                                                                                                                                                                                                     |
| 0     | WKEN        | R/W    | 0h      | WakeUp functionality in responder mode when an active control signal is detected on the SPIEN line programmed in the field MCSPI_CH0CONF[SPIENSLV] 0 The event is not allowed to wake-up the system, even if the global control bit MCSPI_SYSCONFIG[2] ENAWAKEUPis set. 1 The event is allowed to wake-up the system if the global control bit MCSPI_SYSCONFIG[2] ENAWAKEUP is set. |

<!-- image -->

<!-- image -->

## 14.8.2.3.2.10 MCSPI\_SYST Register

## 14.8.2.3.2.10.1 MCSPI\_SYST Register (Offset = 124h) [reset = 0h]

This register is used to check the correctness of the system interconnect either internally to peripheral bus, or externally to device IO pads, when the module is configured in system test (SYSTEST) mode.

Return to Summary Table

Table 14-15822. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0124h         |
| MCSPI1          | 2011 0124h         |
| MCSPI2          | 2012 0124h         |
| MCU_MCSPI0      | 04B0 0124h         |
| MCU_MCSPI1      | 04B1 0124h         |

## Figure 14-7830. MCSPI\_SYST Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_17 | RESERVED_17 | RESERVED_17 | RESERVED_17 | RESERVED_17 | RESERVED_17 | RESERVED_17 | RESERVED_17 |
| 22          | 22          | 22          | 22          | 22          | 22          | 22          | 22          |
| 21          | 21          | 21          | 21          | 21          | 21          | 21          | 21          |
| 20          | 19 R 0h     | 18          | 17          | 16          | RESERVED_17 | 23 14       | 13          |
| 12          | 12          | 12          | 12          | 12          | 12          | 12          | 12          |
| 11          | 11          | 11          | 11          | 11          | 11          | 11          | 11          |
| 10          | 10          | 10          | 10          | 10          | 10          | 10          | 10          |
| 9           | 8           | RESERVED_17 | SPIENDIR    | SPIDATDIR1  | SPIDATDIR0  | 15 R        | SSB R/W     |
| R/W         | R/W         | 0h          | R/W         | R/W         | R/W         | 0h          | 0h          |
|             |             |             |             | 0h          | 0h          | 7           | 6           |
| 5           | 5           | 5           | 5           | 4           | 3           | 2           | 1           |
| 0           | WAKD        | SPICLK      | SPIDAT_1    | SPIDAT_0    | SPIEN_3     | SPIEN_2     | SPIEN_1     |
| SPIEN_0     | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| R/W         | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 0h          |             |             |             |             |             |             |             |

## Table 14-15823. MCSPI\_SYST Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                              |
|-------|-------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED_17 | R      | 0h      | Reads returns 0                                                                                                                                                                                                                                                                                                          |
| 11    | SSB         | R/W    | 0h      | Set status bit 0 No action. Writing 0 does not clear already set status bits. This bit must be cleared before trying to clear a status bit of the MCSPI_IRQSTATUS register. 1 Force to 1 all status bits of MCSPI_IRQSTATUS register. Writing 1 into this bit sets to 1 all status bits in the MCSPI_IRQSTATUS register. |
| 10    | SPIENDIR    | R/W    | 0h      | Set the direction of the SPIEN[3:0] lines and SPICLK line 0 Output (as in controller mode) 1 Input (as in peripheral mode)                                                                                                                                                                                               |
| 9     | SPIDATDIR1  | R/W    | 0h      | Set the direction of the SPIDAT[1] 0 Output 1 Input                                                                                                                                                                                                                                                                      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15823. MCSPI\_SYST Register Field Descriptions (continued)

|   Bit | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                        |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     8 | SPIDATDIR0 | R/W    | 0h      | Set the direction of the SPIDAT[0] 0 Output 1 Input                                                                                                                                                                                                                                                                                                |
|     7 | WAKD       | R/W    | 0h      | SWAKEUP output [signal data value of internal signal to system] The signal is driven high or low according to the value written into this register bit 0 The pin is driven low. 1 The pin is driven high.                                                                                                                                          |
|     6 | SPICLK     | R/W    | 0h      | SPICLK line [signal data value] If MCSPI_SYST[SPIENDIR] = 1 [input mode direction], this bit returns the value on the CLKSPI line [high or low], and a write into this bit has no effect If MCSPI_SYST[SPIENDIR] = 0 [output mode direction], the CLKSPI line is driven high or low according to the value written into this register              |
|     5 | SPIDAT_1   | R/W    | 0h      | SPIDAT[1] line [signal data value] If MCSPI_SYST[SPIDATDIR1] = 0 [output mode direction], the SPIDAT[1] line is driven high or low according to the value written into this register If MCSPI_SYST[SPIDATDIR1] = 1 [input mode direction], this bit returns the value on the SPIDAT[1] line [high or low], and a write into this bit has no effect |
|     4 | SPIDAT_0   | R/W    | 0h      | SPIDAT[0] line [signal data value] If MCSPI_SYST[SPIDATDIR0] = 0 [output mode direction], the SPIDAT[0] line is driven high or low according to the value written into this register If MCSPI_SYST[SPIDATDIR0] = 1 [input mode direction], this bit returns the value on the SPIDAT[0] line [high or low], and a write into this bit has no effect |
|     3 | SPIEN_3    | R/W    | 0h      | SPIEN[3] line [signal data value] If MCSPI_SYST[SPIENDIR] = 0 [output mode direction], the SPIENT[3] line is driven high or low according to the value written into this register If MCSPI_SYST[SPIENDIR] = 1 [input mode direction], this bit returns the value on the SPIEN[3] line [high or low], and a write into this bit has no effect       |
|     2 | SPIEN_2    | R/W    | 0h      | SPIEN[2] line [signal data value] If MCSPI_SYST[SPIENDIR] = 0 [output mode direction], the SPIENT[2] line is driven high or low according to the value written into this register If MCSPI_SYST[SPIENDIR] = 1 [input mode direction], this bit returns the value on the SPIEN[2] line [high or low], and a write into this bit has no effect       |
|     1 | SPIEN_1    | R/W    | 0h      | SPIEN[1] line [signal data value] If MCSPI_SYST[SPIENDIR] = 0 [output mode direction], the SPIENT[1] line is driven high or low according to the value written into this register If MCSPI_SYST[SPIENDIR] = 1 [input mode direction], this bit returns the value on the SPIEN[1] line [high or low], and a write into this bit has no effect       |
|     0 | SPIEN_0    | R/W    | 0h      | SPIEN[0] line [signal data value] If MCSPI_SYST[SPIENDIR] = 0 [output mode direction], the SPIENT[0] line is driven high or low according to the value written into this register If MCSPI_SYST[SPIENDIR] = 1 [input mode direction], this bit returns the value on the SPIEN[0] line [high or low], and a write into this bit has no effect       |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.3.2.11 MCSPI\_MODULCTRL Register

## 14.8.2.3.2.11.1 MCSPI\_MODULCTRL Register (Offset = 128h) [reset = 4h]

This register is dedicated to the configuration of the serial port interface.

Return to Summary Table

## Table 14-15824. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0128h         |
| MCSPI1          | 2011 0128h         |
| MCSPI2          | 2012 0128h         |
| MCU_MCSPI0      | 04B0 0128h         |
| MCU_MCSPI1      | 04B1 0128h         |

## Figure 14-7831. MCSPI\_MODULCTRL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | RESERVED_11 | FDAA        |
| R           | R           | R           | R           | R           | R           | R           | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| MOA         |             | INITDLY     |             | SYSTEM_TEST | MS          | PIN34       | SINGLE      |
| R/W         |             | R/W         |             | R/W         | R/W         | R/W         | R/W         |
| 0h          |             | 0h          |             | 0h          | 1h          | 0h          | 0h          |

## Table 14-15825. MCSPI\_MODULCTRL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:9  | RESERVED_11 | R      | 0h      | Reads returns 0                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 8     | FDAA        | R/W    | 0h      | FIFO DMA Address 256-bit aligned This register is used when a FIFO is managed by the module and DMA connected to the controller provides only 256 bit aligned address If this bit is set the enabled channel which uses the FIFO has its datas managed through MCSPI_DAFTX and MCSPI_DAFRX registers instead of MCSPI_TX[i] and MCSPI_RX[i] registers 0 FIFO data managed by MCSPI_TX(i) and MCSPI_RX(i) registers. 1 FIFO data managed by MCSPI_DAFTX and MCSPI_DAFRX registers. |
| 7     | MOA         | R/W    | 0h      | Multiple word ocp access: This register can only be used when a channel is enabled using a FIFO It allows the system to perform multiple SPI word access for a single 32-bit OCP word access This is possible for WL < 16 0 Multiple word access disabled 1 Multiple word access enabled with FIFO                                                                                                                                                                                |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15825. MCSPI\_MODULCTRL Register Field Descriptions (continued)

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|-------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6:4   | INITDLY     | R/W    | 0h      | Initial spi delay for first transfer: This register is an option only available in SINGLE controller mode, The controller waits for a delay to transmit the first spi word after channel enabled and corresponding TX register filled This Delay is based on SPI output frequency clock, No clock output provided to the boundary and chip select is not active in 4 pin mode within this period 0 No delay for first MCSPI transfer. 1 The controller wait 4 MCSPI bus clock 2 The controller wait 8 MCSPI bus clock 3 The controller wait 16 MCSPI bus clock 4 The controller wait 32 MCSPI bus clock |
| 3     | SYSTEM_TEST | R/W    | 0h      | Enables the system test mode 0 Functional mode 1 System test mode (SYSTEST)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 2     | MS          | R/W    | 1h      | Controller/ Responder 0 Controller - The module generates the SPICLK and SPIEN[3:0]. 1 Peripheral - The module receives the SPICLK and SPIEN[3:0].                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 1     | PIN34       | R/W    | 0h      | Pin mode selection: This register is used to configure the SPI pin mode, in controller or responder mode If asserted the controller only use SIMO,SOMI and SPICLK clock pin for spi transfers 0 SPIEN is used as a chip-select. 1 SPIEN is not used. In this mode all related options to chip-select have no meaning.                                                                                                                                                                                                                                                                                   |
| 0     | SINGLE      | R/W    | 0h      | Single channel / Multi Channel [controller mode only] 0 More than one channel will be used in controller mode. 1 Only one channel will be used in controller mode. This bit must be set in Force SPIEN[i] mode.                                                                                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.3.2.12 MCSPI\_CH0CONF Register

## 14.8.2.3.2.12.1 MCSPI\_CH0CONF Register (Offset = 12Ch) [reset = 60000h]

This register is dedicated to the configuration of the channel 0

Return to Summary Table

Table 14-15826. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 012Ch         |
| MCSPI1          | 2011 012Ch         |
| MCSPI2          | 2012 012Ch         |
| MCU_MCSPI0      | 04B0 012Ch         |
| MCU_MCSPI1      | 04B1 012Ch         |

## Figure 14-7832. MCSPI\_CH0CONF Name Register

| 31         | 30         | 29       | 28    | 27    | 26   | 25   | 24    |
|------------|------------|----------|-------|-------|------|------|-------|
| RESERVED_0 | RESERVED_0 | CLKG     | FFER  | FFEW  | TCS0 | TCS0 | SBPOL |
| R          | R          | R/W      | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h       | 0h    | 0h    | 0h   | 0h   | 0h    |
| 23         | 22         | 21       | 20    | 19    | 18   | 17   | 16    |
| SBE        | SPIENSLV   | SPIENSLV | FORCE | TURBO | IS   | DPE1 | DPE0  |
| R/W        | R/W        | R/W      | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h       | 0h    | 0h    | 1h   | 1h   | 0h    |
| 15         | 14         | 13       | 12    | 11    | 10   | 9    | 8     |
| DMAR       | DMAW       | TRM      | TRM   | TRM   | WL   | WL   | WL    |
| R/W        | R/W        | R/W      | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h       | 0h    | 0h    | 0h   | 0h   | 0h    |
| 7          | 6          | 5        | 4     | 3     | 2    | 1    | 0     |
| WL         | EPOL       | CLKD     | CLKD  | CLKD  |      | POL  | PHA   |
| R/W        | R/W        | R/W      | R/W   | R/W   |      | R/W  | R/W   |
| 0h         | 0h         | 0h       | 0h    | 0h    |      | 0h   | 0h    |

## Table 14-15827. MCSPI\_CH0CONF Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | RESERVED_0 | R      | 0h      | read returns 0                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 29    | CLKG       | R/W    | 0h      | Clock divider granularity This register defines the granularity of channel clock divider: power of two or one clock cycle granularity When this bit is set the register MCSPI_CHCTRL[EXTCLK] must be configured to reach a maximum of 4096 clock divider ratio Then The clock divider ratio is a concatenation of MCSPI_CHCONF[CLKD] and MCSPI_CHCTRL[EXTCLK] values 0 Clock granularity of power of 2 1 One clock cycle granularity |
| 28    | FFER       | R/W    | 0h      | FIFO enabled for receive:Only one channel can have this bit field set 0 The buffer is not used to receive data. 1 The buffer is used to receive data.                                                                                                                                                                                                                                                                                |
| 27    | FFEW       | R/W    | 0h      | FIFO enabled for Transmit:Only one channel can have this bit field set 0 The buffer is not used to transmit data. 1 The buffer is used to transmit data.                                                                                                                                                                                                                                                                             |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15827. MCSPI\_CH0CONF Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                           |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 26:25 | TCS0     | R/W    | 0h      | Chip Select Time Control This 2-bits field defines the number of interface clock cycles between CS toggling and first or last edge of SPI clock 0 0.5 clock cycle 1 1.5 clock cycles 2 2.5 clock cycles 3 3.5 clock cycles                                                                                                                                            |
| 24    | SBPOL    | R/W    | 0h      | Start bit polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                     |
| 23    | SBE      | R/W    | 0h      | Start bit enable for SPI transfer 0 Default MCSPI transfer length as specified by WL bit field 1 Start bit D/CX added before MCSPI transfer polarity is defined by MCSPI_CHCONF_0[24] SBPOL                                                                                                                                                                           |
| 22:21 | SPIENSLV | R/W    | 0h      | Channel 0 only and responder mode only: SPI responder select signal detection Reserved bits for other cases 0 Detection enabled only on SPIEN[0] 1 Detection enabled only on SPIEN[1] 2 Detection enabled only on SPIEN[2] 3 Detection enabled only on SPIEN[3]                                                                                                       |
| 20    | FORCE    | R/W    | 0h      | Manual SPIEN assertion to keep SPIEN active between SPI words [single channel controller mode only] 0 Writing 0 into this bit drives low the SPIEN line when MCSPI_CHCONF_0/1/2/3[6] EPOL=0, and drives it high when MCSPI_CHCONF_0/1/2/3[6] EPOL=1. 1 Writing 1 into this bit drives high the SPIEN line when MCSPI_CHCONF_0/1/2/3[6] EPOL=0, and drives it low when |
| 19    | TURBO    | R/W    | 0h      | Turbo mode 0 Turbo is deactivated (recommended for single MCSPI word transfer). 1 Turbo is activated to maximize the throughput for multiple MCSPI words transfer.                                                                                                                                                                                                    |
| 18    | IS       | R/W    | 1h      | Input Select 0 Data line 0 (SPIDAT[0]) selected for reception 1 Data line 1 (SPIDAT[1]) selected for reception                                                                                                                                                                                                                                                        |
| 17    | DPE1     | R/W    | 1h      | Transmission Enable for data line 1 [SPIDATAGZEN[1]] 0 Data line 1 (SPIDAT[1]) selected for transmission 1 No transmission on Data Line1 (SPIDAT[1])                                                                                                                                                                                                                  |
| 16    | DPE0     | R/W    | 0h      | Transmission Enable for data line 0 [SPIDATAGZEN[0]] 0 Data Line0 (SPIDAT[0]) selected for transmission 1 No transmission on data line 0 (SPIDAT[0])                                                                                                                                                                                                                  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15827. MCSPI\_CH0CONF Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15    | DMAR    | R/W    | 0h      | DMA Read request The DMA Read request line is asserted when the channel is enabled and a new data is available in the receive register of the channel The DMA Read request line is deasserted on read completion of the receive register of the channel 0 DMA read request disabled 1 DMA read request enabled                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 14    | DMAW    | R/W    | 0h      | DMA Write request The DMA Write request line is asserted when The channel is enabled and the transmitter register of the channel is empty The DMA Write request line is deasserted on load completion of the transmitter register of the channel 0 DMA write request disabled 1 DMA write request enabled                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 13:12 | TRM     | R/W    | 0h      | Transmit/Receive modes 0 Transmit-and-receive mode 1 Receive-only mode 2 Transmit-only mode 3 Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 11:7  | WL      | R/W    | 0h      | SPI word length 0 Reserved 1 Reserved 2 Reserved 3 The MCSPI word is 4 bits long 4 The MCSPI word is 5 bits long 5 The MCSPI word is 6 bits long 6 The MCSPI word is 7 bits long 7 The MCSPI word is 8 bits long 8 The MCSPI word is 9 bits long 9 The MCSPI word is 10 bits long A The MCSPI word is 11 bits long B The MCSPI word is 12 bits long C The MCSPI word is 13 bits long D The MCSPI word is 14 bits long E The MCSPI word is 15 bits long F The MCSPI word is 16 bits long 10 The MCSPI word is 17 bits long 11 The MCSPI word is 18 bits long 12 The MCSPI word is 19 bits long 13 The MCSPI word is 20 bits long 14 The MCSPI word is 21 bits long 15 The MCSPI word is 22 bits long 16 The MCSPI word is 23 bits long 17 The MCSPI word is 24 bits long 18 The MCSPI word is 25 bits long 19 The MCSPI word is 26 bits long 1A The MCSPI word is 27 bits long 1B The MCSPI word is 28 bits long 1C The MCSPI word is 29 bits long 1D The MCSPI word is 30 bits long 1E The MCSPI word is 31 bits long |
| 6     | EPOL    | R/W    | 0h      | SPIEN polarity 0 SPICLK is held low during the INACTIVE state                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

## Table 14-15827. MCSPI\_CH0CONF Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:2   | CLKD    | R/W    | 0h      | Frequency divider for SPICLK [only when the module is a Controller SPI device] A programmable clock divider divides the SPI reference clock [CLKSPIREF] with a 4-bit value, and results in a new clock SPICLK available to shift-in and shift-out data By default the clock divider ratio has a power of two granularity when MCSPI_CHCONF[CLKG] is cleared, Otherwise this register is the 4 LSB bit of a 12-bit register concatenated with clock divider extension MCSPI_CHCTRL[EXTCLK] registerThe value description below defines the clock ratio when MCSPI_CHCONF[CLKG] is set to 0 0 1 2 3 4 16 5 32 6 64 7 128 8 256 9 512 A 1024 B 2048 C 4096 D 8192 |
| 1     | POL     | R/W    | 0h      | SPICLK polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 0     | PHA     | R/W    | 0h      | SPICLK phase 0 Data are latched on odd-numbered edges of SPICLK. 1 Data are latched on even-numbered edges of SPICLK.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.3.2.13 MCSPI\_CH0STAT Register

## 14.8.2.3.2.13.1 MCSPI\_CH0STAT Register (Offset = 130h) [reset = 0h]

This register provides status information about transmitter and receiver registers of channel 0

Return to Summary Table

## Table 14-15828. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0130h         |
| MCSPI1          | 2011 0130h         |
| MCSPI2          | 2012 0130h         |
| MCU_MCSPI0      | 04B0 0130h         |
| MCU_MCSPI1      | 04B1 0130h         |

## Figure 14-7833. MCSPI\_CH0STAT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_2 | RXFFF      | RXFFE      | TXFFF      | TXFFE      | EOT        | TXS        | RXS        |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15829. MCSPI\_CH0STAT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                       |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------|
| 31:7  | RESERVED_2 | R      | 0h      | Read returns 0                                                                                                    |
| 6     | RXFFF      | R      | 0h      | Channel "i" FIFO Receive Buffer Full Status 0 FIFO receive buffer is not full 1 FIFO receive buffer is full       |
| 5     | RXFFE      | R      | 0h      | Channel "i" FIFO Receive Buffer Empty Status 0 FIFO receive buffer is not empty 1 FIFO receive buffer is empty    |
| 4     | TXFFF      | R      | 0h      | Channel "i" FIFO Transmit Buffer Full Status 0 FIFO transmit buffer is not full 1 FIFO transmit buffer is full    |
| 3     | TXFFE      | R      | 0h      | Channel "i" FIFO Transmit Buffer Empty Status 0 FIFO transmit buffer is not empty 1 FIFO transmit buffer is empty |

<!-- image -->

## Table 14-15829. MCSPI\_CH0STAT Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     2 | EOT     | R      | 0h      | Channel "i" End of transfer Status The definitions of beginning and end of transfer vary with controller versus responder and the transfer format [Transmit/Receive modes, Turbo mode] See dedicated chapters for details 0 This flag is automatically cleared when the shift register is loaded with the data from the transmitter register (beginning of transfer). 1 This flag is automatically set to one at the end of an MCSPI transfer. |
|     1 | TXS     | R      | 0h      | Channel "i" Transmitter Register Status 0 Register is full. 1 Register is empty.                                                                                                                                                                                                                                                                                                                                                               |
|     0 | RXS     | R      | 0h      | Channel "i" Receiver Register Status 0 Register is empty. 1 Register is full.                                                                                                                                                                                                                                                                                                                                                                  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.3.2.14 MCSPI\_CH0CTRL Register

## 14.8.2.3.2.14.1 MCSPI\_CH0CTRL Register (Offset = 134h) [reset = 0h]

This register is dedicated to enable the channel 0

Return to Summary Table

## Table 14-15830. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0134h         |
| MCSPI1          | 2011 0134h         |
| MCSPI2          | 2012 0134h         |
| MCU_MCSPI0      | 04B0 0134h         |
| MCU_MCSPI1      | 04B1 0134h         |

## Figure 14-7834. MCSPI\_CH0CTRL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | EN         |
| R          | R          | R          | R          | R          | R          | R          | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15831. MCSPI\_CH0CTRL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                              |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED_2 | R      | 0h      | Read returns 0                                                                                                                                                                                                                                                                                                                           |
| 15:8  | EXTCLK     | R/W    | 0h      | Clock ratio extension: This register is used to concatenate with MCSPI_CHCONF[CLKD] register for clock ratio only when granularity is one clock cycle [MCSPI_CHCONF[CLKG] set to 1] Then the max value reached is 4096 clock divider ratio 0 Clock ratio is CLKD + 1. 1 Clock ratio is CLKD + 1 + 16. FF Clock ratio is CLKD + 1 + 4080. |
| 7:1   | RESERVED_1 | R      | 0h      | Read returns 0                                                                                                                                                                                                                                                                                                                           |
| 0     | EN         | R/W    | 0h      | Channel Enable 0 Channel i is not active. 1 Channel i is active.                                                                                                                                                                                                                                                                         |

## 14.8.2.3.2.15 MCSPI\_TX0 Register

## 14.8.2.3.2.15.1 MCSPI\_TX0 Register (Offset = 138h) [reset = 0h]

This register contains a single SPI word to transmit on the serial link, what ever SPI word length is.

Return to Summary Table

## Table 14-15832. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0138h         |
| MCSPI1          | 2011 0138h         |
| MCSPI2          | 2012 0138h         |
| MCU_MCSPI0      | 04B0 0138h         |
| MCU_MCSPI1      | 04B1 0138h         |

## Figure 14-7835. MCSPI\_TX0 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15833. MCSPI\_TX0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                |
|-------|---------|--------|---------|----------------------------|
| 31:0  | TDATA   | R/W    | 0h      | Channel 0 Data to transmit |

<!-- image -->

<!-- image -->

## 14.8.2.3.2.16 MCSPI\_RX0 Register

## 14.8.2.3.2.16.1 MCSPI\_RX0 Register (Offset = 13Ch) [reset = 0h]

This register contains a single SPI word received through the serial link, what ever SPI word length is.

Return to Summary Table

## Table 14-15834. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 013Ch         |
| MCSPI1          | 2011 013Ch         |
| MCSPI2          | 2012 013Ch         |
| MCU_MCSPI0      | 04B0 013Ch         |
| MCU_MCSPI1      | 04B1 013Ch         |

## Figure 14-7836. MCSPI\_RX0 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15835. MCSPI\_RX0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description             |
|-------|---------|--------|---------|-------------------------|
| 31:0  | RDATA   | R      | 0h      | Channel 0 Received Data |

## 14.8.2.3.2.17 MCSPI\_CH1CONF Register

## 14.8.2.3.2.17.1 MCSPI\_CH1CONF Register (Offset = 140h) [reset = 60000h]

This register is dedicated to the configuration of the channel.

Return to Summary Table

Table 14-15836. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0140h         |
| MCSPI1          | 2011 0140h         |
| MCSPI2          | 2012 0140h         |
| MCU_MCSPI0      | 04B0 0140h         |
| MCU_MCSPI1      | 04B1 0140h         |

Figure 14-7837. MCSPI\_CH1CONF Name Register

| 31         | 30         | 29         | 28    | 27    | 26   | 25   | 24    |
|------------|------------|------------|-------|-------|------|------|-------|
| RESERVED_0 | RESERVED_0 | CLKG       | FFER  | FFEW  | TCS1 | TCS1 | SBPOL |
| R          | R          | R/W        | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    | 0h   | 0h   | 0h    |
| 23         | 22         | 21         | 20    | 19    | 18   | 17   | 16    |
| SBE        | RESERVED_1 | RESERVED_1 | FORCE | TURBO | IS   | DPE1 | DPE0  |
| R/W        | R          | R          | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    | 1h   | 1h   | 0h    |
| 15         | 14         | 13         | 12    | 11    | 10   | 9    | 8     |
| DMAR       | DMAW       | TRM        | TRM   | TRM   | WL   | WL   | WL    |
| R/W        | R/W        | R/W        | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    | 0h   | 0h   | 0h    |
| 7          | 6          | 5          | 4     | 3     | 2    | 1    | 0     |
| WL         | EPOL       | CLKD       | CLKD  | CLKD  |      | POL  | PHA   |
| R/W        | R/W        | R/W        | R/W   | R/W   |      | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    |      | 0h   | 0h    |

## Table 14-15837. MCSPI\_CH1CONF Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | RESERVED_0 | R      | 0h      | read returns 0                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 29    | CLKG       | R/W    | 0h      | Clock divider granularity This register defines the granularity of channel clock divider: power of two or one clock cycle granularity When this bit is set the register MCSPI_CHCTRL[EXTCLK] must be configured to reach a maximum of 4096 clock divider ratio Then The clock divider ratio is a concatenation of MCSPI_CHCONF[CLKD] and MCSPI_CHCTRL[EXTCLK] values 0 Clock granularity of power of 2 1 One clock cycle granularity |
| 28    | FFER       | R/W    | 0h      | FIFO enabled for receive:Only one channel can have this bit field set 0 The buffer is not used to receive data. 1 The buffer is used to receive data.                                                                                                                                                                                                                                                                                |
| 27    | FFEW       | R/W    | 0h      | FIFO enabled for Transmit:Only one channel can have this bit field set 0 The buffer is not used to transmit data. 1 The buffer is used to transmit data.                                                                                                                                                                                                                                                                             |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15837. MCSPI\_CH1CONF Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                           |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 26:25 | TCS1       | R/W    | 0h      | Chip Select Time Control This 2-bits field defines the number of interface clock cycles between CS toggling and first or last edge of SPI clock 0 0.5 clock cycle 1 1.5 clock cycles 2 2.5 clock cycles 3 3.5 clock cycles                                                                                                                                            |
| 24    | SBPOL      | R/W    | 0h      | Start bit polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                     |
| 23    | SBE        | R/W    | 0h      | Start bit enable for SPI transfer 0 Default MCSPI transfer length as specified by WL bit field 1 Start bit D/CX added before MCSPI transfer polarity is defined by MCSPI_CHCONF_0[24] SBPOL                                                                                                                                                                           |
| 22:21 | RESERVED_1 | R      | 0h      | read returns 0                                                                                                                                                                                                                                                                                                                                                        |
| 20    | FORCE      | R/W    | 0h      | Manual SPIEN assertion to keep SPIEN active between SPI words [single channel controller mode only] 0 Writing 0 into this bit drives low the SPIEN line when MCSPI_CHCONF_0/1/2/3[6] EPOL=0, and drives it high when MCSPI_CHCONF_0/1/2/3[6] EPOL=1. 1 Writing 1 into this bit drives high the SPIEN line when MCSPI_CHCONF_0/1/2/3[6] EPOL=0, and drives it low when |
| 19    | TURBO      | R/W    | 0h      | Turbo mode 0 Turbo is deactivated (recommended for single MCSPI word transfer). 1 Turbo is activated to maximize the throughput for multiple MCSPI words transfer.                                                                                                                                                                                                    |
| 18    | IS         | R/W    | 1h      | Input Select 0 Data line 0 (SPIDAT[0]) selected for reception 1 Data line 1 (SPIDAT[1]) selected for reception                                                                                                                                                                                                                                                        |
| 17    | DPE1       | R/W    | 1h      | Transmission Enable for data line 1 [SPIDATAGZEN[1]] 0 Data line 1 (SPIDAT[1]) selected for transmission 1 No transmission on Data Line1 (SPIDAT[1])                                                                                                                                                                                                                  |
| 16    | DPE0       | R/W    | 0h      | Transmission Enable for data line 0 [SPIDATAGZEN[0]] 0 Data Line0 (SPIDAT[0]) selected for transmission 1 No transmission on data line 0 (SPIDAT[0])                                                                                                                                                                                                                  |
| 15    | DMAR       | R/W    | 0h      | DMA Read request The DMA Read request line is asserted when the channel is enabled and a new data is available in the receive register of the channel The DMA Read request line is deasserted on read completion of the receive register of the channel 0 DMA read request disabled                                                                                   |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15837. MCSPI\_CH1CONF Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 14    | DMAW    | R/W    | 0h      | DMA Write request The DMA Write request line is asserted when The channel is enabled and the transmitter register of the channel is empty The DMA Write request line is deasserted on load completion of the transmitter register of the channel 0 DMA write request disabled 1 DMA write request enabled                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 13:12 | TRM     | R/W    | 0h      | Transmit/Receive modes 0 Transmit-and-receive mode 1 Receive-only mode 2 Transmit-only mode 3 Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 11:7  | WL      | R/W    | 0h      | SPI word length 0 Reserved 1 Reserved 2 Reserved 3 The MCSPI word is 4 bits long 4 The MCSPI word is 5 bits long 5 The MCSPI word is 6 bits long 6 The MCSPI word is 7 bits long 7 The MCSPI word is 8 bits long 8 The MCSPI word is 9 bits long 9 The MCSPI word is 10 bits long A The MCSPI word is 11 bits long B The MCSPI word is 12 bits long C The MCSPI word is 13 bits long D The MCSPI word is 14 bits long E The MCSPI word is 15 bits long F The MCSPI word is 16 bits long 10 The MCSPI word is 17 bits long 11 The MCSPI word is 18 bits long 12 The MCSPI word is 19 bits long 13 The MCSPI word is 20 bits long 14 The MCSPI word is 21 bits long 15 The MCSPI word is 22 bits long 16 The MCSPI word is 23 bits long 17 The MCSPI word is 24 bits long 18 The MCSPI word is 25 bits long 19 The MCSPI word is 26 bits long 1A The MCSPI word is 27 bits long 1B The MCSPI word is 28 bits long 1C The MCSPI word is 29 bits long 1D The MCSPI word is 30 bits long 1E The MCSPI word is 31 bits long 1F The MCSPI word is 32 bits long |
| 6     | EPOL    | R/W    | 0h      | SPIEN polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15837. MCSPI\_CH1CONF Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:2   | CLKD    | R/W    | 0h      | Frequency divider for SPICLK [only when the module is a Controller SPI device] A programmable clock divider divides the SPI reference clock [CLKSPIREF] with a 4-bit value, and results in a new clock SPICLK available to shift-in and shift-out data By default the clock divider ratio has a power of two granularity when MCSPI_CHCONF[CLKG] is cleared, Otherwise this register is the 4 LSB bit of a 12-bit register concatenated with clock divider extension MCSPI_CHCTRL[EXTCLK] registerThe value description below defines the clock ratio when MCSPI_CHCONF[CLKG] is set to 0 0 1 2 3 4 16 5 32 6 64 7 128 8 256 9 512 A 1024 B 2048 C 4096 D 8192 |
| 1     | POL     | R/W    | 0h      | SPICLK polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 0     | PHA     | R/W    | 0h      | SPICLK phase 0 Data are latched on odd-numbered edges of SPICLK. 1 Data are latched on even-numbered edges of SPICLK.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

## 14.8.2.3.2.18 MCSPI\_CH1STAT Register

## 14.8.2.3.2.18.1 MCSPI\_CH1STAT Register (Offset = 144h) [reset = 0h]

This register provides status information about transmitter and receiver registers of channel 1

Return to Summary Table

## Table 14-15838. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0144h         |
| MCSPI1          | 2011 0144h         |
| MCSPI2          | 2012 0144h         |
| MCU_MCSPI0      | 04B0 0144h         |
| MCU_MCSPI1      | 04B1 0144h         |

## Figure 14-7838. MCSPI\_CH1STAT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_2 | RXFFF      | RXFFE      | TXFFF      | TXFFE      | EOT        | TXS        | RXS        |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15839. MCSPI\_CH1STAT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                       |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------|
| 31:7  | RESERVED_2 | R      | 0h      | Read returns 0                                                                                                    |
| 6     | RXFFF      | R      | 0h      | Channel "i" FIFO Receive Buffer Full Status 0 FIFO receive buffer is not full 1 FIFO receive buffer is full       |
| 5     | RXFFE      | R      | 0h      | Channel "i" FIFO Receive Buffer Empty Status 0 FIFO receive buffer is not empty 1 FIFO receive buffer is empty    |
| 4     | TXFFF      | R      | 0h      | Channel "i" FIFO Transmit Buffer Full Status 0 FIFO transmit buffer is not full 1 FIFO transmit buffer is full    |
| 3     | TXFFE      | R      | 0h      | Channel "i" FIFO Transmit Buffer Empty Status 0 FIFO transmit buffer is not empty 1 FIFO transmit buffer is empty |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15839. MCSPI\_CH1STAT Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     2 | EOT     | R      | 0h      | Channel "i" End of transfer Status The definitions of beginning and end of transfer vary with controller versus responder and the transfer format [Transmit/Receive modes, Turbo mode] See dedicated chapters for details 0 This flag is automatically cleared when the shift register is loaded with the data from the transmitter register (beginning of transfer). 1 This flag is automatically set to one at the end of an MCSPI transfer. |
|     1 | TXS     | R      | 0h      | Channel "i" Transmitter Register Status 0 Register is full. 1 Register is empty.                                                                                                                                                                                                                                                                                                                                                               |
|     0 | RXS     | R      | 0h      | Channel "i" Receiver Register Status 0 Register is empty. 1 Register is full.                                                                                                                                                                                                                                                                                                                                                                  |

## 14.8.2.3.2.19 MCSPI\_CH1CTRL Register

## 14.8.2.3.2.19.1 MCSPI\_CH1CTRL Register (Offset = 148h) [reset = 0h]

This register is dedicated to enable the channel 1

Return to Summary Table

Table 14-15840. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0148h         |
| MCSPI1          | 2011 0148h         |
| MCSPI2          | 2012 0148h         |
| MCU_MCSPI0      | 04B0 0148h         |
| MCU_MCSPI1      | 04B1 0148h         |

## Figure 14-7839. MCSPI\_CH1CTRL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | EN         |
| R          | R          | R          | R          | R          | R          | R          | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15841. MCSPI\_CH1CTRL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                              |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED_2 | R      | 0h      | Read returns 0                                                                                                                                                                                                                                                                                                                           |
| 15:8  | EXTCLK     | R/W    | 0h      | Clock ratio extension: This register is used to concatenate with MCSPI_CHCONF[CLKD] register for clock ratio only when granularity is one clock cycle [MCSPI_CHCONF[CLKG] set to 1] Then the max value reached is 4096 clock divider ratio 0 Clock ratio is CLKD + 1. 1 Clock ratio is CLKD + 1 + 16. FF Clock ratio is CLKD + 1 + 4080. |
| 7:1   | RESERVED_1 | R      | 0h      | Read returns 0                                                                                                                                                                                                                                                                                                                           |
| 0     | EN         | R/W    | 0h      | Channel Enable 0 Channel i is not active. 1 Channel i is active.                                                                                                                                                                                                                                                                         |

<!-- image -->

<!-- image -->

## 14.8.2.3.2.20 MCSPI\_TX1 Register

## 14.8.2.3.2.20.1 MCSPI\_TX1 Register (Offset = 14Ch) [reset = 0h]

This register contains a single SPI word to transmit on the serial link, what ever SPI word length is.

Return to Summary Table

## Table 14-15842. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 014Ch         |
| MCSPI1          | 2011 014Ch         |
| MCSPI2          | 2012 014Ch         |
| MCU_MCSPI0      | 04B0 014Ch         |
| MCU_MCSPI1      | 04B1 014Ch         |

## Figure 14-7840. MCSPI\_TX1 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15843. MCSPI\_TX1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                |
|-------|---------|--------|---------|----------------------------|
| 31:0  | TDATA   | R/W    | 0h      | Channel 1 Data to transmit |

## 14.8.2.3.2.21 MCSPI\_RX1 Register

## 14.8.2.3.2.21.1 MCSPI\_RX1 Register (Offset = 150h) [reset = 0h]

This register contains a single SPI word received through the serial link, what ever SPI word length is.

Return to Summary Table

## Table 14-15844. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0150h         |
| MCSPI1          | 2011 0150h         |
| MCSPI2          | 2012 0150h         |
| MCU_MCSPI0      | 04B0 0150h         |
| MCU_MCSPI1      | 04B1 0150h         |

## Figure 14-7841. MCSPI\_RX1 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15845. MCSPI\_RX1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description             |
|-------|---------|--------|---------|-------------------------|
| 31:0  | RDATA   | R      | 0h      | Channel 1 Received Data |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.3.2.22 MCSPI\_CH2CONF Register

## 14.8.2.3.2.22.1 MCSPI\_CH2CONF Register (Offset = 154h) [reset = 60000h]

This register is dedicated to the configuration of the channel 2

Return to Summary Table

Table 14-15846. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0154h         |
| MCSPI1          | 2011 0154h         |
| MCSPI2          | 2012 0154h         |
| MCU_MCSPI0      | 04B0 0154h         |
| MCU_MCSPI1      | 04B1 0154h         |

## Figure 14-7842. MCSPI\_CH2CONF Name Register

| 31         | 30         | 29         | 28    | 27    | 26   | 25   | 24    |
|------------|------------|------------|-------|-------|------|------|-------|
| RESERVED_0 | RESERVED_0 | CLKG       | FFER  | FFEW  | TCS2 | TCS2 | SBPOL |
| R          | R          | R/W        | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    | 0h   | 0h   | 0h    |
| 23         | 22         | 21         | 20    | 19    | 18   | 17   | 16    |
| SBE        | RESERVED_1 | RESERVED_1 | FORCE | TURBO | IS   | DPE1 | DPE0  |
| R/W        | R          | R          | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    | 1h   | 1h   | 0h    |
| 15         | 14         | 13         | 12    | 11    | 10   | 9    | 8     |
| DMAR       | DMAW       | TRM        | TRM   | TRM   | WL   | WL   | WL    |
| R/W        | R/W        | R/W        | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    | 0h   | 0h   | 0h    |
| 7          | 6          | 5          | 4     | 3     | 2    | 1    | 0     |
| WL         | EPOL       | CLKD       | CLKD  | CLKD  |      | POL  | PHA   |
| R/W        | R/W        | R/W        | R/W   | R/W   |      | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    |      | 0h   | 0h    |

## Table 14-15847. MCSPI\_CH2CONF Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | RESERVED_0 | R      | 0h      | read returns 0                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 29    | CLKG       | R/W    | 0h      | Clock divider granularity This register defines the granularity of channel clock divider: power of two or one clock cycle granularity When this bit is set the register MCSPI_CHCTRL[EXTCLK] must be configured to reach a maximum of 4096 clock divider ratio Then The clock divider ratio is a concatenation of MCSPI_CHCONF[CLKD] and MCSPI_CHCTRL[EXTCLK] values 0 Clock granularity of power of 2 1 One clock cycle granularity |
| 28    | FFER       | R/W    | 0h      | FIFO enabled for receive:Only one channel can have this bit field set 0 The buffer is not used to receive data. 1 The buffer is used to receive data.                                                                                                                                                                                                                                                                                |
| 27    | FFEW       | R/W    | 0h      | FIFO enabled for Transmit:Only one channel can have this bit field set 0 The buffer is not used to transmit data. 1 The buffer is used to transmit data.                                                                                                                                                                                                                                                                             |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15847. MCSPI\_CH2CONF Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                           |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 26:25 | TCS2       | R/W    | 0h      | Chip Select Time Control This 2-bits field defines the number of interface clock cycles between CS toggling and first or last edge of SPI clock 0 0.5 clock cycle 1 1.5 clock cycles 2 2.5 clock cycles 3 3.5 clock cycles                                                                                                                                            |
| 24    | SBPOL      | R/W    | 0h      | Start bit polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                     |
| 23    | SBE        | R/W    | 0h      | Start bit enable for SPI transfer 0 Default MCSPI transfer length as specified by WL bit field 1 Start bit D/CX added before MCSPI transfer polarity is defined by MCSPI_CHCONF_0[24] SBPOL                                                                                                                                                                           |
| 22:21 | RESERVED_1 | R      | 0h      | read returns 0                                                                                                                                                                                                                                                                                                                                                        |
| 20    | FORCE      | R/W    | 0h      | Manual SPIEN assertion to keep SPIEN active between SPI words [single channel controller mode only] 0 Writing 0 into this bit drives low the SPIEN line when MCSPI_CHCONF_0/1/2/3[6] EPOL=0, and drives it high when MCSPI_CHCONF_0/1/2/3[6] EPOL=1. 1 Writing 1 into this bit drives high the SPIEN line when MCSPI_CHCONF_0/1/2/3[6] EPOL=0, and drives it low when |
| 19    | TURBO      | R/W    | 0h      | Turbo mode 0 Turbo is deactivated (recommended for single MCSPI word transfer). 1 Turbo is activated to maximize the throughput for multiple MCSPI words transfer.                                                                                                                                                                                                    |
| 18    | IS         | R/W    | 1h      | Input Select 0 Data line 0 (SPIDAT[0]) selected for reception 1 Data line 1 (SPIDAT[1]) selected for reception                                                                                                                                                                                                                                                        |
| 17    | DPE1       | R/W    | 1h      | Transmission Enable for data line 1 [SPIDATAGZEN[1]] 0 Data line 1 (SPIDAT[1]) selected for transmission 1 No transmission on Data Line1 (SPIDAT[1])                                                                                                                                                                                                                  |
| 16    | DPE0       | R/W    | 0h      | Transmission Enable for data line 0 [SPIDATAGZEN[0]] 0 Data Line0 (SPIDAT[0]) selected for transmission 1 No transmission on data line 0 (SPIDAT[0])                                                                                                                                                                                                                  |
| 15    | DMAR       | R/W    | 0h      | DMA Read request The DMA Read request line is asserted when the channel is enabled and a new data is available in the receive register of the channel The DMA Read request line is deasserted on read completion of the receive register of the channel 0 DMA read request disabled                                                                                   |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15847. MCSPI\_CH2CONF Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 14    | DMAW    | R/W    | 0h      | DMA Write request The DMA Write request line is asserted when The channel is enabled and the transmitter register of the channel is empty The DMA Write request line is deasserted on load completion of the transmitter register of the channel 0 DMA write request disabled 1 DMA write request enabled                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 13:12 | TRM     | R/W    | 0h      | Transmit/Receive modes 0 Transmit-and-receive mode 1 Receive-only mode 2 Transmit-only mode 3 Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 11:7  | WL      | R/W    | 0h      | SPI word length 0 Reserved 1 Reserved 2 Reserved 3 The MCSPI word is 4 bits long 4 The MCSPI word is 5 bits long 5 The MCSPI word is 6 bits long 6 The MCSPI word is 7 bits long 7 The MCSPI word is 8 bits long 8 The MCSPI word is 9 bits long 9 The MCSPI word is 10 bits long A The MCSPI word is 11 bits long B The MCSPI word is 12 bits long C The MCSPI word is 13 bits long D The MCSPI word is 14 bits long E The MCSPI word is 15 bits long F The MCSPI word is 16 bits long 10 The MCSPI word is 17 bits long 11 The MCSPI word is 18 bits long 12 The MCSPI word is 19 bits long 13 The MCSPI word is 20 bits long 14 The MCSPI word is 21 bits long 15 The MCSPI word is 22 bits long 16 The MCSPI word is 23 bits long 17 The MCSPI word is 24 bits long 18 The MCSPI word is 25 bits long 19 The MCSPI word is 26 bits long 1A The MCSPI word is 27 bits long 1B The MCSPI word is 28 bits long 1C The MCSPI word is 29 bits long 1D The MCSPI word is 30 bits long 1E The MCSPI word is 31 bits long 1F The MCSPI word is 32 bits long |
| 6     | EPOL    | R/W    | 0h      | SPIEN polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

<!-- image -->

## Table 14-15847. MCSPI\_CH2CONF Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:2   | CLKD    | R/W    | 0h      | Frequency divider for SPICLK [only when the module is a Controller SPI device] A programmable clock divider divides the SPI reference clock [CLKSPIREF] with a 4-bit value, and results in a new clock SPICLK available to shift-in and shift-out data By default the clock divider ratio has a power of two granularity when MCSPI_CHCONF[CLKG] is cleared, Otherwise this register is the 4 LSB bit of a 12-bit register concatenated with clock divider extension MCSPI_CHCTRL[EXTCLK] registerThe value description below defines the clock ratio when MCSPI_CHCONF[CLKG] is set to 0 0 1 2 3 4 16 5 32 6 64 7 128 8 256 9 512 A 1024 B 2048 C 4096 D 8192 |
| 1     | POL     | R/W    | 0h      | SPICLK polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 0     | PHA     | R/W    | 0h      | SPICLK phase 0 Data are latched on odd-numbered edges of SPICLK. 1 Data are latched on even-numbered edges of SPICLK.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.3.2.23 MCSPI\_CH2STAT Register

## 14.8.2.3.2.23.1 MCSPI\_CH2STAT Register (Offset = 158h) [reset = 0h]

This register provides status information about transmitter and receiver registers of channel 2

Return to Summary Table

## Table 14-15848. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0158h         |
| MCSPI1          | 2011 0158h         |
| MCSPI2          | 2012 0158h         |
| MCU_MCSPI0      | 04B0 0158h         |
| MCU_MCSPI1      | 04B1 0158h         |

## Figure 14-7843. MCSPI\_CH2STAT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_2 | RXFFF      | RXFFE      | TXFFF      | TXFFE      | EOT        | TXS        | RXS        |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15849. MCSPI\_CH2STAT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                       |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------|
| 31:7  | RESERVED_2 | R      | 0h      | Read returns 0                                                                                                    |
| 6     | RXFFF      | R      | 0h      | Channel "i" FIFO Receive Buffer Full Status 0 FIFO receive buffer is not full 1 FIFO receive buffer is full       |
| 5     | RXFFE      | R      | 0h      | Channel "i" FIFO Receive Buffer Empty Status 0 FIFO receive buffer is not empty 1 FIFO receive buffer is empty    |
| 4     | TXFFF      | R      | 0h      | Channel "i" FIFO Transmit Buffer Full Status 0 FIFO transmit buffer is not full 1 FIFO transmit buffer is full    |
| 3     | TXFFE      | R      | 0h      | Channel "i" FIFO Transmit Buffer Empty Status 0 FIFO transmit buffer is not empty 1 FIFO transmit buffer is empty |

<!-- image -->

## Table 14-15849. MCSPI\_CH2STAT Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     2 | EOT     | R      | 0h      | Channel "i" End of transfer Status The definitions of beginning and end of transfer vary with controller versus responder and the transfer format [Transmit/Receive modes, Turbo mode] See dedicated chapters for details 0 This flag is automatically cleared when the shift register is loaded with the data from the transmitter register (beginning of transfer). 1 This flag is automatically set to one at the end of an MCSPI transfer. |
|     1 | TXS     | R      | 0h      | Channel "i" Transmitter Register Status 0 Register is full. 1 Register is empty.                                                                                                                                                                                                                                                                                                                                                               |
|     0 | RXS     | R      | 0h      | Channel "i" Receiver Register Status 0 Register is empty. 1 Register is full.                                                                                                                                                                                                                                                                                                                                                                  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.3.2.24 MCSPI\_CH2CTRL Register

## 14.8.2.3.2.24.1 MCSPI\_CH2CTRL Register (Offset = 15Ch) [reset = 0h]

This register is dedicated to enable the channel 2

Return to Summary Table

## Table 14-15850. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 015Ch         |
| MCSPI1          | 2011 015Ch         |
| MCSPI2          | 2012 015Ch         |
| MCU_MCSPI0      | 04B0 015Ch         |
| MCU_MCSPI1      | 04B1 015Ch         |

## Figure 14-7844. MCSPI\_CH2CTRL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | EN         |
| R          | R          | R          | R          | R          | R          | R          | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15851. MCSPI\_CH2CTRL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                              |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED_2 | R      | 0h      | Read returns 0                                                                                                                                                                                                                                                                                                                           |
| 15:8  | EXTCLK     | R/W    | 0h      | Clock ratio extension: This register is used to concatenate with MCSPI_CHCONF[CLKD] register for clock ratio only when granularity is one clock cycle [MCSPI_CHCONF[CLKG] set to 1] Then the max value reached is 4096 clock divider ratio 0 Clock ratio is CLKD + 1. 1 Clock ratio is CLKD + 1 + 16. FF Clock ratio is CLKD + 1 + 4080. |
| 7:1   | RESERVED_1 | R      | 0h      | Read returns 0                                                                                                                                                                                                                                                                                                                           |
| 0     | EN         | R/W    | 0h      | Channel Enable 0 Channel i is not active. 1 Channel i is active.                                                                                                                                                                                                                                                                         |

## 14.8.2.3.2.25 MCSPI\_TX2 Register

## 14.8.2.3.2.25.1 MCSPI\_TX2 Register (Offset = 160h) [reset = 0h]

This register contains a single SPI word to transmit on the serial link, what ever SPI word length is.

Return to Summary Table

## Table 14-15852. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0160h         |
| MCSPI1          | 2011 0160h         |
| MCSPI2          | 2012 0160h         |
| MCU_MCSPI0      | 04B0 0160h         |
| MCU_MCSPI1      | 04B1 0160h         |

## Figure 14-7845. MCSPI\_TX2 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15853. MCSPI\_TX2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                |
|-------|---------|--------|---------|----------------------------|
| 31:0  | TDATA   | R/W    | 0h      | Channel 2 Data to transmit |

<!-- image -->

<!-- image -->

## 14.8.2.3.2.26 MCSPI\_RX2 Register

## 14.8.2.3.2.26.1 MCSPI\_RX2 Register (Offset = 164h) [reset = 0h]

This register contains a single SPI word received through the serial link, what ever SPI word length is.

Return to Summary Table

## Table 14-15854. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0164h         |
| MCSPI1          | 2011 0164h         |
| MCSPI2          | 2012 0164h         |
| MCU_MCSPI0      | 04B0 0164h         |
| MCU_MCSPI1      | 04B1 0164h         |

## Figure 14-7846. MCSPI\_RX2 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15855. MCSPI\_RX2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description             |
|-------|---------|--------|---------|-------------------------|
| 31:0  | RDATA   | R      | 0h      | Channel 2 Received Data |

## 14.8.2.3.2.27 MCSPI\_CH3CONF Register

## 14.8.2.3.2.27.1 MCSPI\_CH3CONF Register (Offset = 168h) [reset = 60000h]

This register is dedicated to the configuration of the channel 3

Return to Summary Table

Table 14-15856. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0168h         |
| MCSPI1          | 2011 0168h         |
| MCSPI2          | 2012 0168h         |
| MCU_MCSPI0      | 04B0 0168h         |
| MCU_MCSPI1      | 04B1 0168h         |

Figure 14-7847. MCSPI\_CH3CONF Name Register

| 31         | 30         | 29         | 28    | 27    | 26   | 25   | 24    |
|------------|------------|------------|-------|-------|------|------|-------|
| RESERVED_0 | RESERVED_0 | CLKG       | FFER  | FFEW  | TCS3 | TCS3 | SBPOL |
| R          | R          | R/W        | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    | 0h   | 0h   | 0h    |
| 23         | 22         | 21         | 20    | 19    | 18   | 17   | 16    |
| SBE        | RESERVED_1 | RESERVED_1 | FORCE | TURBO | IS   | DPE1 | DPE0  |
| R/W        | R          | R          | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    | 1h   | 1h   | 0h    |
| 15         | 14         | 13         | 12    | 11    | 10   | 9    | 8     |
| DMAR       | DMAW       | TRM        | TRM   | TRM   | WL   | WL   | WL    |
| R/W        | R/W        | R/W        | R/W   | R/W   | R/W  | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    | 0h   | 0h   | 0h    |
| 7          | 6          | 5          | 4     | 3     | 2    | 1    | 0     |
| WL         | EPOL       | CLKD       | CLKD  | CLKD  |      | POL  | PHA   |
| R/W        | R/W        | R/W        | R/W   | R/W   |      | R/W  | R/W   |
| 0h         | 0h         | 0h         | 0h    | 0h    |      | 0h   | 0h    |

## Table 14-15857. MCSPI\_CH3CONF Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | RESERVED_0 | R      | 0h      | read returns 0                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 29    | CLKG       | R/W    | 0h      | Clock divider granularity This register defines the granularity of channel clock divider: power of two or one clock cycle granularity When this bit is set the register MCSPI_CHCTRL[EXTCLK] must be configured to reach a maximum of 4096 clock divider ratio Then The clock divider ratio is a concatenation of MCSPI_CHCONF[CLKD] and MCSPI_CHCTRL[EXTCLK] values 0 Clock granularity of power of 2 1 One clock cycle granularity |
| 28    | FFER       | R/W    | 0h      | FIFO enabled for receive:Only one channel can have this bit field set 0 The buffer is not used to receive data. 1 The buffer is used to receive data.                                                                                                                                                                                                                                                                                |
| 27    | FFEW       | R/W    | 0h      | FIFO enabled for Transmit:Only one channel can have this bit field set 0 The buffer is not used to transmit data. 1 The buffer is used to transmit data.                                                                                                                                                                                                                                                                             |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15857. MCSPI\_CH3CONF Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                           |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 26:25 | TCS3       | R/W    | 0h      | Chip Select Time Control This 2-bits field defines the number of interface clock cycles between CS toggling and first or last edge of SPI clock 0 0.5 clock cycle 1 1.5 clock cycles 2 2.5 clock cycles 3 3.5 clock cycles                                                                                                                                            |
| 24    | SBPOL      | R/W    | 0h      | Start bit polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                     |
| 23    | SBE        | R/W    | 0h      | Start bit enable for SPI transfer 0 Default MCSPI transfer length as specified by WL bit field 1 Start bit D/CX added before MCSPI transfer polarity is defined by MCSPI_CHCONF_0[24] SBPOL                                                                                                                                                                           |
| 22:21 | RESERVED_1 | R      | 0h      | read returns 0                                                                                                                                                                                                                                                                                                                                                        |
| 20    | FORCE      | R/W    | 0h      | Manual SPIEN assertion to keep SPIEN active between SPI words [single channel controller mode only] 0 Writing 0 into this bit drives low the SPIEN line when MCSPI_CHCONF_0/1/2/3[6] EPOL=0, and drives it high when MCSPI_CHCONF_0/1/2/3[6] EPOL=1. 1 Writing 1 into this bit drives high the SPIEN line when MCSPI_CHCONF_0/1/2/3[6] EPOL=0, and drives it low when |
| 19    | TURBO      | R/W    | 0h      | Turbo mode 0 Turbo is deactivated (recommended for single MCSPI word transfer). 1 Turbo is activated to maximize the throughput for multiple MCSPI words transfer.                                                                                                                                                                                                    |
| 18    | IS         | R/W    | 1h      | Input Select 0 Data line 0 (SPIDAT[0]) selected for reception 1 Data line 1 (SPIDAT[1]) selected for reception                                                                                                                                                                                                                                                        |
| 17    | DPE1       | R/W    | 1h      | Transmission Enable for data line 1 [SPIDATAGZEN[1]] 0 Data line 1 (SPIDAT[1]) selected for transmission 1 No transmission on Data Line1 (SPIDAT[1])                                                                                                                                                                                                                  |
| 16    | DPE0       | R/W    | 0h      | Transmission Enable for data line 0 [SPIDATAGZEN[0]] 0 Data Line0 (SPIDAT[0]) selected for transmission 1 No transmission on data line 0 (SPIDAT[0])                                                                                                                                                                                                                  |
| 15    | DMAR       | R/W    | 0h      | DMA Read request The DMA Read request line is asserted when the channel is enabled and a new data is available in the receive register of the channel The DMA Read request line is deasserted on read completion of the receive register of the channel 0 DMA read request disabled                                                                                   |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15857. MCSPI\_CH3CONF Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 14    | DMAW    | R/W    | 0h      | DMA Write request The DMA Write request line is asserted when The channel is enabled and the transmitter register of the channel is empty The DMA Write request line is deasserted on load completion of the transmitter register of the channel 0 DMA write request disabled 1 DMA write request enabled                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 13:12 | TRM     | R/W    | 0h      | Transmit/Receive modes 0 Transmit-and-receive mode 1 Receive-only mode 2 Transmit-only mode 3 Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 11:7  | WL      | R/W    | 0h      | SPI word length 0 Reserved 1 Reserved 2 Reserved 3 The MCSPI word is 4 bits long 4 The MCSPI word is 5 bits long 5 The MCSPI word is 6 bits long 6 The MCSPI word is 7 bits long 7 The MCSPI word is 8 bits long 8 The MCSPI word is 9 bits long 9 The MCSPI word is 10 bits long A The MCSPI word is 11 bits long B The MCSPI word is 12 bits long C The MCSPI word is 13 bits long D The MCSPI word is 14 bits long E The MCSPI word is 15 bits long F The MCSPI word is 16 bits long 10 The MCSPI word is 17 bits long 11 The MCSPI word is 18 bits long 12 The MCSPI word is 19 bits long 13 The MCSPI word is 20 bits long 14 The MCSPI word is 21 bits long 15 The MCSPI word is 22 bits long 16 The MCSPI word is 23 bits long 17 The MCSPI word is 24 bits long 18 The MCSPI word is 25 bits long 19 The MCSPI word is 26 bits long 1A The MCSPI word is 27 bits long 1B The MCSPI word is 28 bits long 1C The MCSPI word is 29 bits long 1D The MCSPI word is 30 bits long 1E The MCSPI word is 31 bits long 1F The MCSPI word is 32 bits long |
| 6     | EPOL    | R/W    | 0h      | SPIEN polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15857. MCSPI\_CH3CONF Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:2   | CLKD    | R/W    | 0h      | Frequency divider for SPICLK [only when the module is a Controller SPI device] A programmable clock divider divides the SPI reference clock [CLKSPIREF] with a 4-bit value, and results in a new clock SPICLK available to shift-in and shift-out data By default the clock divider ratio has a power of two granularity when MCSPI_CHCONF[CLKG] is cleared, Otherwise this register is the 4 LSB bit of a 12-bit register concatenated with clock divider extension MCSPI_CHCTRL[EXTCLK] registerThe value description below defines the clock ratio when MCSPI_CHCONF[CLKG] is set to 0 0 1 2 3 4 16 5 32 6 64 7 128 8 256 9 512 A 1024 B 2048 C 4096 D 8192 |
| 1     | POL     | R/W    | 0h      | SPICLK polarity 0 SPICLK is held low during the INACTIVE state 1 SPICLK is held high during the INACTIVE state                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 0     | PHA     | R/W    | 0h      | SPICLK phase 0 Data are latched on odd-numbered edges of SPICLK. 1 Data are latched on even-numbered edges of SPICLK.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

## 14.8.2.3.2.28 MCSPI\_CH3STAT Register

## 14.8.2.3.2.28.1 MCSPI\_CH3STAT Register (Offset = 16Ch) [reset = 0h]

This register provides status information about transmitter and receiver registers of channel 3

Return to Summary Table

## Table 14-15858. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 016Ch         |
| MCSPI1          | 2011 016Ch         |
| MCSPI2          | 2012 016Ch         |
| MCU_MCSPI0      | 04B0 016Ch         |
| MCU_MCSPI1      | 04B1 016Ch         |

## Figure 14-7848. MCSPI\_CH3STAT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_2 | RXFFF      | RXFFE      | TXFFF      | TXFFE      | EOT        | TXS        | RXS        |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15859. MCSPI\_CH3STAT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                       |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------|
| 31:7  | RESERVED_2 | R      | 0h      | Read returns 0                                                                                                    |
| 6     | RXFFF      | R      | 0h      | Channel "i" FIFO Receive Buffer Full Status 0 FIFO receive buffer is not full 1 FIFO receive buffer is full       |
| 5     | RXFFE      | R      | 0h      | Channel "i" FIFO Receive Buffer Empty Status 0 FIFO receive buffer is not empty 1 FIFO receive buffer is empty    |
| 4     | TXFFF      | R      | 0h      | Channel "i" FIFO Transmit Buffer Full Status 0 FIFO transmit buffer is not full 1 FIFO transmit buffer is full    |
| 3     | TXFFE      | R      | 0h      | Channel "i" FIFO Transmit Buffer Empty Status 0 FIFO transmit buffer is not empty 1 FIFO transmit buffer is empty |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15859. MCSPI\_CH3STAT Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     2 | EOT     | R      | 0h      | Channel "i" End of transfer Status The definitions of beginning and end of transfer vary with controller versus responder and the transfer format [Transmit/Receive modes, Turbo mode] See dedicated chapters for details 0 This flag is automatically cleared when the shift register is loaded with the data from the transmitter register (beginning of transfer). 1 This flag is automatically set to one at the end of an MCSPI transfer. |
|     1 | TXS     | R      | 0h      | Channel "i" Transmitter Register Status 0 Register is full. 1 Register is empty.                                                                                                                                                                                                                                                                                                                                                               |
|     0 | RXS     | R      | 0h      | Channel "i" Receiver Register Status 0 Register is empty. 1 Register is full.                                                                                                                                                                                                                                                                                                                                                                  |

## 14.8.2.3.2.29 MCSPI\_CH3CTRL Register

## 14.8.2.3.2.29.1 MCSPI\_CH3CTRL Register (Offset = 170h) [reset = 0h]

This register is dedicated to enable the channel 3

Return to Summary Table

## Table 14-15860. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0170h         |
| MCSPI1          | 2011 0170h         |
| MCSPI2          | 2012 0170h         |
| MCU_MCSPI0      | 04B0 0170h         |
| MCU_MCSPI1      | 04B1 0170h         |

## Figure 14-7849. MCSPI\_CH3CTRL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 | RESERVED_2 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     | EXTCLK     |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | EN         |
| R          | R          | R          | R          | R          | R          | R          | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15861. MCSPI\_CH3CTRL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                              |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED_2 | R      | 0h      | Read returns 0                                                                                                                                                                                                                                                                                                                           |
| 15:8  | EXTCLK     | R/W    | 0h      | Clock ratio extension: This register is used to concatenate with MCSPI_CHCONF[CLKD] register for clock ratio only when granularity is one clock cycle [MCSPI_CHCONF[CLKG] set to 1] Then the max value reached is 4096 clock divider ratio 0 Clock ratio is CLKD + 1. 1 Clock ratio is CLKD + 1 + 16. FF Clock ratio is CLKD + 1 + 4080. |
| 7:1   | RESERVED_1 | R      | 0h      | Read returns 0                                                                                                                                                                                                                                                                                                                           |
| 0     | EN         | R/W    | 0h      | Channel Enable 0 Channel i is not active. 1 Channel i is active.                                                                                                                                                                                                                                                                         |

<!-- image -->

<!-- image -->

## 14.8.2.3.2.30 MCSPI\_TX3 Register

## 14.8.2.3.2.30.1 MCSPI\_TX3 Register (Offset = 174h) [reset = 0h]

This register contains a single SPI word to transmit on the serial link, what ever SPI word length is.

Return to Summary Table

## Table 14-15862. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0174h         |
| MCSPI1          | 2011 0174h         |
| MCSPI2          | 2012 0174h         |
| MCU_MCSPI0      | 04B0 0174h         |
| MCU_MCSPI1      | 04B1 0174h         |

## Figure 14-7850. MCSPI\_TX3 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA | TDATA |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15863. MCSPI\_TX3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                |
|-------|---------|--------|---------|----------------------------|
| 31:0  | TDATA   | R/W    | 0h      | Channel 3 Data to transmit |

## 14.8.2.3.2.31 MCSPI\_RX3 Register

## 14.8.2.3.2.31.1 MCSPI\_RX3 Register (Offset = 178h) [reset = 0h]

This register contains a single SPI word received through the serial link, what ever SPI word length is.

Return to Summary Table

## Table 14-15864. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0178h         |
| MCSPI1          | 2011 0178h         |
| MCSPI2          | 2012 0178h         |
| MCU_MCSPI0      | 04B0 0178h         |
| MCU_MCSPI1      | 04B1 0178h         |

## Figure 14-7851. MCSPI\_RX3 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA | RDATA |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15865. MCSPI\_RX3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description             |
|-------|---------|--------|---------|-------------------------|
| 31:0  | RDATA   | R      | 0h      | Channel 3 Received Data |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.3.2.32 MCSPI\_XFERLEVEL Register

## 14.8.2.3.2.32.1 MCSPI\_XFERLEVEL Register (Offset = 17Ch) [reset = 0h]

This register provides transfer levels needed while using FIFO buffer during transfer.

Return to Summary Table

## Table 14-15866. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 017Ch         |
| MCSPI1          | 2011 017Ch         |
| MCSPI2          | 2012 017Ch         |
| MCU_MCSPI0      | 04B0 017Ch         |
| MCU_MCSPI1      | 04B1 017Ch         |

## Figure 14-7852. MCSPI\_XFERLEVEL Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| WCNT | WCNT | WCNT | WCNT | WCNT | WCNT | WCNT | WCNT |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| WCNT | WCNT | WCNT | WCNT | WCNT | WCNT | WCNT | WCNT |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| AFL  | AFL  | AFL  | AFL  | AFL  | AFL  | AFL  | AFL  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| AEL  | AEL  | AEL  | AEL  | AEL  | AEL  | AEL  | AEL  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15867. MCSPI\_XFERLEVEL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                               |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | WCNT    | R/W    | 0h      | Spi word counterThis register holds the programmable value of number of SPI word to be transferred on channel which is using the FIFO bufferWhen transfer had started, a read back in this register returns the current SPI word transfer index 0 Counter not used 1 One word FFFE 65534 MCSPI word FFFF 65535 MCSPI word |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15867. MCSPI\_XFERLEVEL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:8  | AFL     | R/W    | 0h      | Buffer Almost Full This register holds the programmable almost full level value used to determine almost full buffer condition If the user wants an interrupt or a DMA read request to be issued during a receive operation when the data buffer holds at least n bytes, then the buffer MCSPI_MODULCTRL[AFL] must be set with n-1The size of this register is defined by the generic parameter FFNBYTE 0 1 byte 1 2 bytes FE 255bytes FF 256bytes |
| 7:0   | AEL     | R/W    | 0h      | Buffer Almost EmptyThis register holds the programmable almost empty level value used to determine almost empty buffer condition If the user wants an interrupt or a DMA write request to be issued during a transmit operation when the data buffer is able to receive n bytes, then the buffer MCSPI_MODULCTRL[AEL] must be set with n-1 0 1 byte 1 2 bytes FE 255 bytes FF 256bytes                                                             |

<!-- image -->

## 14.8.2.3.2.33 MCSPI\_DAFTX Register

## 14.8.2.3.2.33.1 MCSPI\_DAFTX Register (Offset = 180h) [reset = 0h]

This register contains the SPI words to transmit on the serial link when FIFO used and DMA address is aligned on 256 bit.This register is an image of one of MCSPI\_TX(i) register corresponding to the channel which have its FIFO enabled.

## Return to Summary Table

## Table 14-15868. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 0180h         |
| MCSPI1          | 2011 0180h         |
| MCSPI2          | 2012 0180h         |
| MCU_MCSPI0      | 04B0 0180h         |
| MCU_MCSPI1      | 04B1 0180h         |

## Figure 14-7853. MCSPI\_DAFTX Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA | DAFTDATA |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15869. MCSPI\_DAFTX Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | DAFTDATA | R/W    | 0h      | FIFO Data to transmit with DMA 256 bit aligned address This Register is only is used when MCSPI_MODULCTRL[FDAA] is set to "1" and only one of the MCSPI_CH[i]CONF[FFEW] of enabled channels is set If these conditions are not respected any access to this register return a null value |

## 14.8.2.3.2.34 MCSPI\_DAFRX Register

## 14.8.2.3.2.34.1 MCSPI\_DAFRX Register (Offset = 1A0h) [reset = 0h]

This register contains the SPI words to received on the serial link when FIFO used and DMA address is aligned on 256 bit.This register is an image of one of MCSPI\_RX(i) register corresponding to the channel which have its FIFO enabled.

## Return to Summary Table

## Table 14-15870. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCSPI0          | 2010 01A0h         |
| MCSPI1          | 2011 01A0h         |
| MCSPI2          | 2012 01A0h         |
| MCU_MCSPI0      | 04B0 01A0h         |
| MCU_MCSPI1      | 04B1 01A0h         |

## Figure 14-7854. MCSPI\_DAFRX Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA | DAFRDATA |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15871. MCSPI\_DAFRX Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | DAFRDATA | R      | 0h      | FIFO Data to transmit with DMA 256 bit aligned address This Register is only is used when MCSPI_MODULCTRL[FDAA] is set to "1" and only one of the MCSPI_CH[i]CONF[FFEW] of enabled channels is set If these conditions are not respected any access to this register return a null value |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4 UART

## UART

14.8.2.4.1 UART Summaries

## UART Summaries

Table 14-15872. UART Registers, Base Address=0280 0000h, Length=512

| Offset   |   Length | Register Name   | UART0 Physical Address   | UART1 Physical Address   | UART2 Physical Address   |
|----------|----------|-----------------|--------------------------|--------------------------|--------------------------|
| 0h       |       32 | UART_DLL        | 04A0 0000h               | 0280 0000h               | 0281 0000h               |
| 0h       |       32 | UART_RHR        | 04A0 0000h               | 0280 0000h               | 0281 0000h               |
| 0h       |       32 | UART_THR        | 04A0 0000h               | 0280 0000h               | 0281 0000h               |
| 4h       |       32 | UART_DLH        | 04A0 0004h               | 0280 0004h               | 0281 0004h               |
| 4h       |       32 | UART_IER_CIR    | 04A0 0004h               | 0280 0004h               | 0281 0004h               |
| 4h       |       32 | UART_IER_IRDA   | 04A0 0004h               | 0280 0004h               | 0281 0004h               |
| 4h       |       32 | UART_IER_UART   | 04A0 0004h               | 0280 0004h               | 0281 0004h               |
| 8h       |       32 | UART_EFR        | 04A0 0008h               | 0280 0008h               | 0281 0008h               |
| 8h       |       32 | UART_FCR        | 04A0 0008h               | 0280 0008h               | 0281 0008h               |
| 8h       |       32 | UART_IIR_CIR    | 04A0 0008h               | 0280 0008h               | 0281 0008h               |
| 8h       |       32 | UART_IIR_IRDA   | 04A0 0008h               | 0280 0008h               | 0281 0008h               |
| 8h       |       32 | UART_IIR_UART   | 04A0 0008h               | 0280 0008h               | 0281 0008h               |
| Ch       |       32 | UART_LCR        | 04A0 000Ch               | 0280 000Ch               | 0281 000Ch               |
| 10h      |       32 | UART_MCR        | 04A0 0010h               | 0280 0010h               | 0281 0010h               |
| 10h      |       32 | UART_XON1_ADDR1 | 04A0 0010h               | 0280 0010h               | 0281 0010h               |
| 14h      |       32 | UART_LSR_CIR    | 04A0 0014h               | 0280 0014h               | 0281 0014h               |
| 14h      |       32 | UART_LSR_IRDA   | 04A0 0014h               | 0280 0014h               | 0281 0014h               |
| 14h      |       32 | UART_LSR_UART   | 04A0 0014h               | 0280 0014h               | 0281 0014h               |
| 14h      |       32 | UART_XON2_ADDR2 | 04A0 0014h               | 0280 0014h               | 0281 0014h               |
| 18h      |       32 | UART_MSR        | 04A0 0018h               | 0280 0018h               | 0281 0018h               |
| 18h      |       32 | UART_TCR        | 04A0 0018h               | 0280 0018h               | 0281 0018h               |
| 18h      |       32 | UART_XOFF1      | 04A0 0018h               | 0280 0018h               | 0281 0018h               |
| 1Ch      |       32 | UART_SPR        | 04A0 001Ch               | 0280 001Ch               | 0281 001Ch               |
| 1Ch      |       32 | UART_TLR        | 04A0 001Ch               | 0280 001Ch               | 0281 001Ch               |
| 1Ch      |       32 | UART_XOFF2      | 04A0 001Ch               | 0280 001Ch               | 0281 001Ch               |
| 20h      |       32 | UART_MDR1       | 04A0 0020h               | 0280 0020h               | 0281 0020h               |
| 24h      |       32 | UART_MDR2       | 04A0 0024h               | 0280 0024h               | 0281 0024h               |
| 28h      |       32 | UART_SFLSR      | 04A0 0028h               | 0280 0028h               | 0281 0028h               |
| 28h      |       32 | UART_TXFLL      | 04A0 0028h               | 0280 0028h               | 0281 0028h               |
| 2Ch      |       32 | UART_RESUME     | 04A0 002Ch               | 0280 002Ch               | 0281 002Ch               |
| 2Ch      |       32 | UART_TXFLH      | 04A0 002Ch               | 0280 002Ch               | 0281 002Ch               |
| 30h      |       32 | UART_RXFLL      | 04A0 0030h               | 0280 0030h               | 0281 0030h               |
| 30h      |       32 | UART_SFREGL     | 04A0 0030h               | 0280 0030h               | 0281 0030h               |
| 34h      |       32 | UART_RXFLH      | 04A0 0034h               | 0280 0034h               | 0281 0034h               |
| 34h      |       32 | UART_SFREGH     | 04A0 0034h               | 0280 0034h               | 0281 0034h               |
| 38h      |       32 | UART_BLR        | 04A0 0038h               | 0280 0038h               | 0281 0038h               |
| 38h      |       32 | UART_UASR       | 04A0 0038h               | 0280 0038h               | 0281 0038h               |
| 3Ch      |       32 | UART_ACREG      | 04A0 003Ch               | 0280 003Ch               | 0281 003Ch               |

<!-- image -->

## Table 14-15872. UART Registers, Base Address=0280 0000h, Length=512 (continued)

| Offset   |   Length | Register Name         | UART0 Physical Address   | UART1 Physical Address   | UART2 Physical Address   |
|----------|----------|-----------------------|--------------------------|--------------------------|--------------------------|
| 40h      |       32 | UART_SCR              | 04A0 0040h               | 0280 0040h               | 0281 0040h               |
| 44h      |       32 | UART_SSR              | 04A0 0044h               | 0280 0044h               | 0281 0044h               |
| 48h      |       32 | UART_EBLR             | 04A0 0048h               | 0280 0048h               | 0281 0048h               |
| 50h      |       32 | UART_MVR              | 04A0 0050h               | 0280 0050h               | 0281 0050h               |
| 54h      |       32 | UART_SYSC             | 04A0 0054h               | 0280 0054h               | 0281 0054h               |
| 58h      |       32 | UART_SYSS             | 04A0 0058h               | 0280 0058h               | 0281 0058h               |
| 5Ch      |       32 | UART_WER              | 04A0 005Ch               | 0280 005Ch               | 0281 005Ch               |
| 60h      |       32 | UART_CFPS             | 04A0 0060h               | 0280 0060h               | 0281 0060h               |
| 64h      |       32 | UART_RXFIFO_LVL       | 04A0 0064h               | 0280 0064h               | 0281 0064h               |
| 68h      |       32 | UART_TXFIFO_LVL       | 04A0 0068h               | 0280 0068h               | 0281 0068h               |
| 6Ch      |       32 | UART_IER2             | 04A0 006Ch               | 0280 006Ch               | 0281 006Ch               |
| 70h      |       32 | UART_ISR2             | 04A0 0070h               | 0280 0070h               | 0281 0070h               |
| 74h      |       32 | UART_FREQ_SEL         | 04A0 0074h               | 0280 0074h               | 0281 0074h               |
| 78h      |       32 | UART_ABAUD_1ST_CHAR   | 04A0 0078h               | 0280 0078h               | 0281 0078h               |
| 7Ch      |       32 | UART_BAUD_2ND_CHAR    | 04A0 007Ch               | 0280 007Ch               | 0281 007Ch               |
| 80h      |       32 | UART_MDR3             | 04A0 0080h               | 0280 0080h               | 0281 0080h               |
| 84h      |       32 | UART_TX_DMA_THRESHOLD | 04A0 0084h               | 0280 0084h               | 0281 0084h               |
| 88h      |       32 | UART_MDR4             | 04A0 0088h               | 0280 0088h               | 0281 0088h               |
| 8Ch      |       32 | UART_EFR2             | 04A0 008Ch               | 0280 008Ch               | 0281 008Ch               |
| 90h      |       32 | UART_ECR              | 04A0 0090h               | 0280 0090h               | 0281 0090h               |
| 94h      |       32 | UART_TIMEGUARD        | 04A0 0094h               | 0280 0094h               | 0281 0094h               |
| 98h      |       32 | UART_TIMEOUTL         | 04A0 0098h               | 0280 0098h               | 0281 0098h               |
| 9Ch      |       32 | UART_TIMEOUTH         | 04A0 009Ch               | 0280 009Ch               | 0281 009Ch               |
| A0h      |       32 | UART_SCCR             | 04A0 00A0h               | 0280 00A0h               | 0281 00A0h               |
| A4h      |       32 | UART_ERHR             | 04A0 00A4h               | 0280 00A4h               | 0281 00A4h               |
| A4h      |       32 | UART_ETHR             | 04A0 00A4h               | 0280 00A4h               | 0281 00A4h               |
| A8h      |       32 | UART_MAR              | 04A0 00A8h               | 0280 00A8h               | 0281 00A8h               |
| ACh      |       32 | UART_MMR              | 04A0 00ACh               | 0280 00ACh               | 0281 00ACh               |
| B0h      |       32 | UART_MBR              | 04A0 00B0h               | 0280 00B0h               | 0281 00B0h               |

## Table 14-15873. UART Registers, Base Address=0280 0000h, Length=512

| Offset   |   Length | Register Name   | UART3 Physical Address   | UART4 Physical Address   | UART5 Physical Address   |
|----------|----------|-----------------|--------------------------|--------------------------|--------------------------|
| 0h       |       32 | UART_DLL        | 0282 0000h               | 0283 0000h               | 0284 0000h               |
| 0h       |       32 | UART_RHR        | 0282 0000h               | 0283 0000h               | 0284 0000h               |
| 0h       |       32 | UART_THR        | 0282 0000h               | 0283 0000h               | 0284 0000h               |
| 4h       |       32 | UART_DLH        | 0282 0004h               | 0283 0004h               | 0284 0004h               |
| 4h       |       32 | UART_IER_CIR    | 0282 0004h               | 0283 0004h               | 0284 0004h               |
| 4h       |       32 | UART_IER_IRDA   | 0282 0004h               | 0283 0004h               | 0284 0004h               |
| 4h       |       32 | UART_IER_UART   | 0282 0004h               | 0283 0004h               | 0284 0004h               |
| 8h       |       32 | UART_EFR        | 0282 0008h               | 0283 0008h               | 0284 0008h               |
| 8h       |       32 | UART_FCR        | 0282 0008h               | 0283 0008h               | 0284 0008h               |
| 8h       |       32 | UART_IIR_CIR    | 0282 0008h               | 0283 0008h               | 0284 0008h               |
| 8h       |       32 | UART_IIR_IRDA   | 0282 0008h               | 0283 0008h               | 0284 0008h               |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15873. UART Registers, Base Address=0280 0000h, Length=512 (continued)

| Offset   |   Length | Register Name         | UART3 Physical Address   | UART4 Physical Address   | UART5 Physical Address   |
|----------|----------|-----------------------|--------------------------|--------------------------|--------------------------|
| 8h       |       32 | UART_IIR_UART         | 0282 0008h               | 0283 0008h               | 0284 0008h               |
| Ch       |       32 | UART_LCR              | 0282 000Ch               | 0283 000Ch               | 0284 000Ch               |
| 10h      |       32 | UART_MCR              | 0282 0010h               | 0283 0010h               | 0284 0010h               |
| 10h      |       32 | UART_XON1_ADDR1       | 0282 0010h               | 0283 0010h               | 0284 0010h               |
| 14h      |       32 | UART_LSR_CIR          | 0282 0014h               | 0283 0014h               | 0284 0014h               |
| 14h      |       32 | UART_LSR_IRDA         | 0282 0014h               | 0283 0014h               | 0284 0014h               |
| 14h      |       32 | UART_LSR_UART         | 0282 0014h               | 0283 0014h               | 0284 0014h               |
| 14h      |       32 | UART_XON2_ADDR2       | 0282 0014h               | 0283 0014h               | 0284 0014h               |
| 18h      |       32 | UART_MSR              | 0282 0018h               | 0283 0018h               | 0284 0018h               |
| 18h      |       32 | UART_TCR              | 0282 0018h               | 0283 0018h               | 0284 0018h               |
| 18h      |       32 | UART_XOFF1            | 0282 0018h               | 0283 0018h               | 0284 0018h               |
| 1Ch      |       32 | UART_SPR              | 0282 001Ch               | 0283 001Ch               | 0284 001Ch               |
| 1Ch      |       32 | UART_TLR              | 0282 001Ch               | 0283 001Ch               | 0284 001Ch               |
| 1Ch      |       32 | UART_XOFF2            | 0282 001Ch               | 0283 001Ch               | 0284 001Ch               |
| 20h      |       32 | UART_MDR1             | 0282 0020h               | 0283 0020h               | 0284 0020h               |
| 24h      |       32 | UART_MDR2             | 0282 0024h               | 0283 0024h               | 0284 0024h               |
| 28h      |       32 | UART_SFLSR            | 0282 0028h               | 0283 0028h               | 0284 0028h               |
| 28h      |       32 | UART_TXFLL            | 0282 0028h               | 0283 0028h               | 0284 0028h               |
| 2Ch      |       32 | UART_RESUME           | 0282 002Ch               | 0283 002Ch               | 0284 002Ch               |
| 2Ch      |       32 | UART_TXFLH            | 0282 002Ch               | 0283 002Ch               | 0284 002Ch               |
| 30h      |       32 | UART_RXFLL            | 0282 0030h               | 0283 0030h               | 0284 0030h               |
| 30h      |       32 | UART_SFREGL           | 0282 0030h               | 0283 0030h               | 0284 0030h               |
| 34h      |       32 | UART_RXFLH            | 0282 0034h               | 0283 0034h               | 0284 0034h               |
| 34h      |       32 | UART_SFREGH           | 0282 0034h               | 0283 0034h               | 0284 0034h               |
| 38h      |       32 | UART_BLR              | 0282 0038h               | 0283 0038h               | 0284 0038h               |
| 38h      |       32 | UART_UASR             | 0282 0038h               | 0283 0038h               | 0284 0038h               |
| 3Ch      |       32 | UART_ACREG            | 0282 003Ch               | 0283 003Ch               | 0284 003Ch               |
| 40h      |       32 | UART_SCR              | 0282 0040h               | 0283 0040h               | 0284 0040h               |
| 44h      |       32 | UART_SSR              | 0282 0044h               | 0283 0044h               | 0284 0044h               |
| 48h      |       32 | UART_EBLR             | 0282 0048h               | 0283 0048h               | 0284 0048h               |
| 50h      |       32 | UART_MVR              | 0282 0050h               | 0283 0050h               | 0284 0050h               |
| 54h      |       32 | UART_SYSC             | 0282 0054h               | 0283 0054h               | 0284 0054h               |
| 58h      |       32 | UART_SYSS             | 0282 0058h               | 0283 0058h               | 0284 0058h               |
| 5Ch      |       32 | UART_WER              | 0282 005Ch               | 0283 005Ch               | 0284 005Ch               |
| 60h      |       32 | UART_CFPS             | 0282 0060h               | 0283 0060h               | 0284 0060h               |
| 64h      |       32 | UART_RXFIFO_LVL       | 0282 0064h               | 0283 0064h               | 0284 0064h               |
| 68h      |       32 | UART_TXFIFO_LVL       | 0282 0068h               | 0283 0068h               | 0284 0068h               |
| 6Ch      |       32 | UART_IER2             | 0282 006Ch               | 0283 006Ch               | 0284 006Ch               |
| 70h      |       32 | UART_ISR2             | 0282 0070h               | 0283 0070h               | 0284 0070h               |
| 74h      |       32 | UART_FREQ_SEL         | 0282 0074h               | 0283 0074h               | 0284 0074h               |
| 78h      |       32 | UART_ABAUD_1ST_CHAR   | 0282 0078h               | 0283 0078h               | 0284 0078h               |
| 7Ch      |       32 | UART_BAUD_2ND_CHAR    | 0282 007Ch               | 0283 007Ch               | 0284 007Ch               |
| 80h      |       32 | UART_MDR3             | 0282 0080h               | 0283 0080h               | 0284 0080h               |
| 84h      |       32 | UART_TX_DMA_THRESHOLD | 0282 0084h               | 0283 0084h               | 0284 0084h               |

<!-- image -->

## Table 14-15873. UART Registers, Base Address=0280 0000h, Length=512 (continued)

| Offset   |   Length | Register Name   | UART3 Physical Address   | UART4 Physical Address   | UART5 Physical Address   |
|----------|----------|-----------------|--------------------------|--------------------------|--------------------------|
| 88h      |       32 | UART_MDR4       | 0282 0088h               | 0283 0088h               | 0284 0088h               |
| 8Ch      |       32 | UART_EFR2       | 0282 008Ch               | 0283 008Ch               | 0284 008Ch               |
| 90h      |       32 | UART_ECR        | 0282 0090h               | 0283 0090h               | 0284 0090h               |
| 94h      |       32 | UART_TIMEGUARD  | 0282 0094h               | 0283 0094h               | 0284 0094h               |
| 98h      |       32 | UART_TIMEOUTL   | 0282 0098h               | 0283 0098h               | 0284 0098h               |
| 9Ch      |       32 | UART_TIMEOUTH   | 0282 009Ch               | 0283 009Ch               | 0284 009Ch               |
| A0h      |       32 | UART_SCCR       | 0282 00A0h               | 0283 00A0h               | 0284 00A0h               |
| A4h      |       32 | UART_ERHR       | 0282 00A4h               | 0283 00A4h               | 0284 00A4h               |
| A4h      |       32 | UART_ETHR       | 0282 00A4h               | 0283 00A4h               | 0284 00A4h               |
| A8h      |       32 | UART_MAR        | 0282 00A8h               | 0283 00A8h               | 0284 00A8h               |
| ACh      |       32 | UART_MMR        | 0282 00ACh               | 0283 00ACh               | 0284 00ACh               |
| B0h      |       32 | UART_MBR        | 0282 00B0h               | 0283 00B0h               | 0284 00B0h               |

## Table 14-15874. UART Registers, Base Address=0280 0000h, Length=512

| Offset   |   Length | Register Name   | UART6 Physical Address   | MCU_UART0 Physical Address   | WKUP_UART0 Physical Address   |
|----------|----------|-----------------|--------------------------|------------------------------|-------------------------------|
| 0h       |       32 | UART_DLL        | 0285 0000h               | 0286 0000h                   | 2B30 0000h                    |
| 0h       |       32 | UART_RHR        | 0285 0000h               | 0286 0000h                   | 2B30 0000h                    |
| 0h       |       32 | UART_THR        | 0285 0000h               | 0286 0000h                   | 2B30 0000h                    |
| 4h       |       32 | UART_DLH        | 0285 0004h               | 0286 0004h                   | 2B30 0004h                    |
| 4h       |       32 | UART_IER_CIR    | 0285 0004h               | 0286 0004h                   | 2B30 0004h                    |
| 4h       |       32 | UART_IER_IRDA   | 0285 0004h               | 0286 0004h                   | 2B30 0004h                    |
| 4h       |       32 | UART_IER_UART   | 0285 0004h               | 0286 0004h                   | 2B30 0004h                    |
| 8h       |       32 | UART_EFR        | 0285 0008h               | 0286 0008h                   | 2B30 0008h                    |
| 8h       |       32 | UART_FCR        | 0285 0008h               | 0286 0008h                   | 2B30 0008h                    |
| 8h       |       32 | UART_IIR_CIR    | 0285 0008h               | 0286 0008h                   | 2B30 0008h                    |
| 8h       |       32 | UART_IIR_IRDA   | 0285 0008h               | 0286 0008h                   | 2B30 0008h                    |
| 8h       |       32 | UART_IIR_UART   | 0285 0008h               | 0286 0008h                   | 2B30 0008h                    |
| Ch       |       32 | UART_LCR        | 0285 000Ch               | 0286 000Ch                   | 2B30 000Ch                    |
| 10h      |       32 | UART_MCR        | 0285 0010h               | 0286 0010h                   | 2B30 0010h                    |
| 10h      |       32 | UART_XON1_ADDR1 | 0285 0010h               | 0286 0010h                   | 2B30 0010h                    |
| 14h      |       32 | UART_LSR_CIR    | 0285 0014h               | 0286 0014h                   | 2B30 0014h                    |
| 14h      |       32 | UART_LSR_IRDA   | 0285 0014h               | 0286 0014h                   | 2B30 0014h                    |
| 14h      |       32 | UART_LSR_UART   | 0285 0014h               | 0286 0014h                   | 2B30 0014h                    |
| 14h      |       32 | UART_XON2_ADDR2 | 0285 0014h               | 0286 0014h                   | 2B30 0014h                    |
| 18h      |       32 | UART_MSR        | 0285 0018h               | 0286 0018h                   | 2B30 0018h                    |
| 18h      |       32 | UART_TCR        | 0285 0018h               | 0286 0018h                   | 2B30 0018h                    |
| 18h      |       32 | UART_XOFF1      | 0285 0018h               | 0286 0018h                   | 2B30 0018h                    |
| 1Ch      |       32 | UART_SPR        | 0285 001Ch               | 0286 001Ch                   | 2B30 001Ch                    |
| 1Ch      |       32 | UART_TLR        | 0285 001Ch               | 0286 001Ch                   | 2B30 001Ch                    |
| 1Ch      |       32 | UART_XOFF2      | 0285 001Ch               | 0286 001Ch                   | 2B30 001Ch                    |
| 20h      |       32 | UART_MDR1       | 0285 0020h               | 0286 0020h                   | 2B30 0020h                    |
| 24h      |       32 | UART_MDR2       | 0285 0024h               | 0286 0024h                   | 2B30 0024h                    |
| 28h      |       32 | UART_SFLSR      | 0285 0028h               | 0286 0028h                   | 2B30 0028h                    |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15874. UART Registers, Base Address=0280 0000h, Length=512 (continued)

| Offset   |   Length | Register Name         | UART6 Physical Address   | MCU_UART0 Physical Address   | WKUP_UART0 Physical Address   |
|----------|----------|-----------------------|--------------------------|------------------------------|-------------------------------|
| 28h      |       32 | UART_TXFLL            | 0285 0028h               | 0286 0028h                   | 2B30 0028h                    |
| 2Ch      |       32 | UART_RESUME           | 0285 002Ch               | 0286 002Ch                   | 2B30 002Ch                    |
| 2Ch      |       32 | UART_TXFLH            | 0285 002Ch               | 0286 002Ch                   | 2B30 002Ch                    |
| 30h      |       32 | UART_RXFLL            | 0285 0030h               | 0286 0030h                   | 2B30 0030h                    |
| 30h      |       32 | UART_SFREGL           | 0285 0030h               | 0286 0030h                   | 2B30 0030h                    |
| 34h      |       32 | UART_RXFLH            | 0285 0034h               | 0286 0034h                   | 2B30 0034h                    |
| 34h      |       32 | UART_SFREGH           | 0285 0034h               | 0286 0034h                   | 2B30 0034h                    |
| 38h      |       32 | UART_BLR              | 0285 0038h               | 0286 0038h                   | 2B30 0038h                    |
| 38h      |       32 | UART_UASR             | 0285 0038h               | 0286 0038h                   | 2B30 0038h                    |
| 3Ch      |       32 | UART_ACREG            | 0285 003Ch               | 0286 003Ch                   | 2B30 003Ch                    |
| 40h      |       32 | UART_SCR              | 0285 0040h               | 0286 0040h                   | 2B30 0040h                    |
| 44h      |       32 | UART_SSR              | 0285 0044h               | 0286 0044h                   | 2B30 0044h                    |
| 48h      |       32 | UART_EBLR             | 0285 0048h               | 0286 0048h                   | 2B30 0048h                    |
| 50h      |       32 | UART_MVR              | 0285 0050h               | 0286 0050h                   | 2B30 0050h                    |
| 54h      |       32 | UART_SYSC             | 0285 0054h               | 0286 0054h                   | 2B30 0054h                    |
| 58h      |       32 | UART_SYSS             | 0285 0058h               | 0286 0058h                   | 2B30 0058h                    |
| 5Ch      |       32 | UART_WER              | 0285 005Ch               | 0286 005Ch                   | 2B30 005Ch                    |
| 60h      |       32 | UART_CFPS             | 0285 0060h               | 0286 0060h                   | 2B30 0060h                    |
| 64h      |       32 | UART_RXFIFO_LVL       | 0285 0064h               | 0286 0064h                   | 2B30 0064h                    |
| 68h      |       32 | UART_TXFIFO_LVL       | 0285 0068h               | 0286 0068h                   | 2B30 0068h                    |
| 6Ch      |       32 | UART_IER2             | 0285 006Ch               | 0286 006Ch                   | 2B30 006Ch                    |
| 70h      |       32 | UART_ISR2             | 0285 0070h               | 0286 0070h                   | 2B30 0070h                    |
| 74h      |       32 | UART_FREQ_SEL         | 0285 0074h               | 0286 0074h                   | 2B30 0074h                    |
| 78h      |       32 | UART_ABAUD_1ST_CHAR   | 0285 0078h               | 0286 0078h                   | 2B30 0078h                    |
| 7Ch      |       32 | UART_BAUD_2ND_CHAR    | 0285 007Ch               | 0286 007Ch                   | 2B30 007Ch                    |
| 80h      |       32 | UART_MDR3             | 0285 0080h               | 0286 0080h                   | 2B30 0080h                    |
| 84h      |       32 | UART_TX_DMA_THRESHOLD | 0285 0084h               | 0286 0084h                   | 2B30 0084h                    |
| 88h      |       32 | UART_MDR4             | 0285 0088h               | 0286 0088h                   | 2B30 0088h                    |
| 8Ch      |       32 | UART_EFR2             | 0285 008Ch               | 0286 008Ch                   | 2B30 008Ch                    |
| 90h      |       32 | UART_ECR              | 0285 0090h               | 0286 0090h                   | 2B30 0090h                    |
| 94h      |       32 | UART_TIMEGUARD        | 0285 0094h               | 0286 0094h                   | 2B30 0094h                    |
| 98h      |       32 | UART_TIMEOUTL         | 0285 0098h               | 0286 0098h                   | 2B30 0098h                    |
| 9Ch      |       32 | UART_TIMEOUTH         | 0285 009Ch               | 0286 009Ch                   | 2B30 009Ch                    |
| A0h      |       32 | UART_SCCR             | 0285 00A0h               | 0286 00A0h                   | 2B30 00A0h                    |
| A4h      |       32 | UART_ERHR             | 0285 00A4h               | 0286 00A4h                   | 2B30 00A4h                    |
| A4h      |       32 | UART_ETHR             | 0285 00A4h               | 0286 00A4h                   | 2B30 00A4h                    |
| A8h      |       32 | UART_MAR              | 0285 00A8h               | 0286 00A8h                   | 2B30 00A8h                    |
| ACh      |       32 | UART_MMR              | 0285 00ACh               | 0286 00ACh                   | 2B30 00ACh                    |
| B0h      |       32 | UART_MBR              | 0285 00B0h               | 0286 00B0h                   | 2B30 00B0h                    |

## 14.8.2.4.2 UART Registers

## UART Registers

## 14.8.2.4.2.1 UART\_DLL Register

## 14.8.2.4.2.1.1 UART\_DLL Register (Offset = 0h) [reset = 0h]

Divisor Latches Low Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0000h         |
| UART0           | 0280 0000h         |
| UART1           | 0281 0000h         |
| UART2           | 0282 0000h         |
| UART3           | 0283 0000h         |
| UART4           | 0284 0000h         |
| UART5           | 0285 0000h         |
| UART6           | 0286 0000h         |
| WKUP_UART0      | 2B30 0000h         |

## Table 14-15875. Instance Table

## Figure 14-7855. UART\_DLL Name Register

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
| CLOCK_LSB | CLOCK_LSB | CLOCK_LSB | CLOCK_LSB | CLOCK_LSB | CLOCK_LSB | CLOCK_LSB | CLOCK_LSB |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-15876. UART\_DLL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                         |
|-------|-----------|--------|---------|---------------------------------------------------------------------|
| 31:8  | RESERVED  | NONE   | 0h      | Reserved                                                            |
| 7:0   | CLOCK_LSB | R/W    | 0h      | Used to store the 8-bit LSB divisor value Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

## 14.8.2.4.2.2 UART\_RHR Register

## 14.8.2.4.2.2.1 UART\_RHR Register (Offset = 0h) [reset = 0h]

The receiver section consists of the receiver holding register (RHR) and the receiver shift register. The RHR is actually a 64-byte FIFO. The receiver shift register receives serial data from RX input. The data is converted to parallel data and moved to the RHR. If the FIFO is disabled location zero of the FIFO is used to store the single data character. Note: If an overflow occurs the data in the RHR is not overwritten.

## Return to Summary Table

Table 14-15877. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0000h         |
| UART0           | 0280 0000h         |
| UART1           | 0281 0000h         |
| UART2           | 0282 0000h         |
| UART3           | 0283 0000h         |
| UART4           | 0284 0000h         |
| UART5           | 0285 0000h         |
| UART6           | 0286 0000h         |
| WKUP_UART0      | 2B30 0000h         |

## Figure 14-7856. UART\_RHR Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RHR         | RHR         | RHR         | RHR         | RHR         | RHR         | RHR         | RHR         |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15878. UART\_RHR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                        |
|-------|-------------|--------|---------|----------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                    |
| 7:0   | RHR         | R      | 0h      | Receive holding register Reset Source: mod_g_arstn |

## 14.8.2.4.2.3 UART\_THR Register

## 14.8.2.4.2.3.1 UART\_THR Register (Offset = 0h) [reset = 0h]

The transmitter section consists of the transmit holding register (THR) and the transmit shift register. The transmit holding register is actually a 64-byte FIFO. The LH writes data to the THR. The data is placed into the transmit shift register where it is shifted out serially on the TX output. If the FIFO is disabled location zero of the FIFO is used to store the data.

## Return to Summary Table

Table 14-15879. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0000h         |
| UART0           | 0280 0000h         |
| UART1           | 0281 0000h         |
| UART2           | 0282 0000h         |
| UART3           | 0283 0000h         |
| UART4           | 0284 0000h         |
| UART5           | 0285 0000h         |
| UART6           | 0286 0000h         |
| WKUP_UART0      | 2B30 0000h         |

## Figure 14-7857. UART\_THR Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| THR         | THR         | THR         | THR         | THR         | THR         | THR         | THR         |
| W           | W           | W           | W           | W           | W           | W           | W           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15880. UART\_THR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                         |
|-------|-------------|--------|---------|-----------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                     |
| 7:0   | THR         | W      | 0h      | TRANSMIT HOLDING REGISTER Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4.2.4 UART\_DLH Register

## 14.8.2.4.2.4.1 UART\_DLH Register (Offset = 4h) [reset = 0h]

Divisor Latches High Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0004h         |
| UART0           | 0280 0004h         |
| UART1           | 0281 0004h         |
| UART2           | 0282 0004h         |
| UART3           | 0283 0004h         |
| UART4           | 0284 0004h         |
| UART5           | 0285 0004h         |
| UART6           | 0286 0004h         |
| WKUP_UART0      | 2B30 0004h         |

## Table 14-15881. Instance Table

## Figure 14-7858. UART\_DLH Name Register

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
| CLOCK_MSB | CLOCK_MSB | CLOCK_MSB | CLOCK_MSB | CLOCK_MSB | CLOCK_MSB | CLOCK_MSB | CLOCK_MSB |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-15882. UART\_DLH Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                         |
|-------|-----------|--------|---------|---------------------------------------------------------------------|
| 31:8  | RESERVED  | NONE   | 0h      | Reserved                                                            |
| 7:0   | CLOCK_MSB | R/W    | 0h      | Used to store the 8-bit MSB divisor value Reset Source: mod_g_arstn |

## 14.8.2.4.2.5 UART\_IER\_CIR Register

## 14.8.2.4.2.5.1 UART\_IER\_CIR Register (Offset = 4h) [reset = 0h]

The interrupt enable register (IER) can be programmed to enable/disable any interrupt. There are 6 types of interrupt in these modes, TX status, status FIFO interrupt, RX overrun, last byte in RX FIFO, THR interrupt and RHR interrupt and they can be enabled/disabled individually.

## Return to Summary Table

Table 14-15883. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0004h         |
| UART0           | 0280 0004h         |
| UART1           | 0281 0004h         |
| UART2           | 0282 0004h         |
| UART3           | 0283 0004h         |
| UART4           | 0284 0004h         |
| UART5           | 0285 0004h         |
| UART6           | 0286 0004h         |
| WKUP_UART0      | 2B30 0004h         |

## Figure 14-7859. UART\_IER\_CIR Name Register

| 31        | 30        | 29           | 28        | 27             | 26         | 25       | 24       |
|-----------|-----------|--------------|-----------|----------------|------------|----------|----------|
| RESERVED  | RESERVED  | RESERVED     | RESERVED  | RESERVED       | RESERVED   | RESERVED | RESERVED |
| NONE      | NONE      | NONE         | NONE      | NONE           | NONE       | NONE     | NONE     |
| 0h        | 0h        | 0h           | 0h        | 0h             | 0h         | 0h       | 0h       |
| 23        | 22        | 21           | 20        | 19             | 18         | 17       | 16       |
| RESERVED  | RESERVED  | RESERVED     | RESERVED  | RESERVED       | RESERVED   | RESERVED | RESERVED |
| NONE      | NONE      | NONE         | NONE      | NONE           | NONE       | NONE     | NONE     |
| 0h        | 0h        | 0h           | 0h        | 0h             | 0h         | 0h       | 0h       |
| 15        | 14        | 13           | 12        | 11             | 10         | 9        | 8        |
| RESERVED  | RESERVED  | RESERVED     | RESERVED  | RESERVED       | RESERVED   | RESERVED | RESERVED |
| NONE      | NONE      | NONE         | NONE      | NONE           | NONE       | NONE     | NONE     |
| 0h        | 0h        | 0h           | 0h        | 0h             | 0h         | 0h       | 0h       |
| 7         | 6         | 5            | 4         | 3              | 2          | 1        | 0        |
| NOT_USED2 | NOT_USED2 | TX_STATUS_IT | NOT_USED1 | RX_OVERRUN _IT | RX_STOP_IT | THR_IT   | RHR_IT   |
| R/W       | R/W       | R/W          | R/W       | R/W            | R/W        | R/W      | R/W      |
| 0h        | 0h        | 0h           | 0h        | 0h             | 0h         | 0h       | 0h       |

## Table 14-15884. UART\_IER\_CIR Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                      |
|-------|--------------|--------|---------|--------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED     | NONE   | 0h      | Reserved                                                                                         |
| 7:6   | NOT_USED2    | R/W    | 0h      | Reset Source: mod_g_arstn                                                                        |
| 5     | TX_STATUS_IT | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the TX status interrupt. 1 Enables the TX status interrupt. |
| 4     | NOT_USED1    | R/W    | 0h      | Reset Source: mod_g_arstn                                                                        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15884. UART\_IER\_CIR Register Field Descriptions (continued)

|   Bit | Field         | Type   | Reset   | Description                                                                                            |
|-------|---------------|--------|---------|--------------------------------------------------------------------------------------------------------|
|     3 | RX_OVERRUN_IT | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the RX overrun interrupt. 1 Enables the RX overrun interrupt.     |
|     2 | RX_STOP_IT    | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the receive stop interrupt. 1 Enables the receive stop interrupt. |
|     1 | THR_IT        | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the THR interrupt. 1 Enables the THR interrupt.                   |
|     0 | RHR_IT        | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the RHR interrupt. 1 Enables the RHR interrupt.                   |

## 14.8.2.4.2.6 UART\_IER\_IRDA Register

## 14.8.2.4.2.6.1 UART\_IER\_IRDA Register (Offset = 4h) [reset = 0h]

The interrupt enable register (IER) can be programmed to enable/disable any interrupt. There are 8 types of interrupt in these modes, received EOF, LSR interrupt, TX status, status FIFO interrupt, RX overrun, last byte in RX FIFO, THR interrupt and RHR interrupt and they can be enabled/disabled individually.

## Return to Summary Table

Table 14-15885. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0004h         |
| UART0           | 0280 0004h         |
| UART1           | 0281 0004h         |
| UART2           | 0282 0004h         |
| UART3           | 0283 0004h         |
| UART4           | 0284 0004h         |
| UART5           | 0285 0004h         |
| UART6           | 0286 0004h         |
| WKUP_UART0      | 2B30 0004h         |

## Figure 14-7860. UART\_IER\_IRDA Name Register

| 31       | 30          | 29           | 28                | 27             | 26               | 25       | 24       |
|----------|-------------|--------------|-------------------|----------------|------------------|----------|----------|
| RESERVED | RESERVED    | RESERVED     | RESERVED          | RESERVED       | RESERVED         | RESERVED | RESERVED |
| NONE     | NONE        | NONE         | NONE              | NONE           | NONE             | NONE     | NONE     |
| 0h       | 0h          | 0h           | 0h                | 0h             | 0h               | 0h       | 0h       |
| 23       | 22          | 21           | 20                | 19             | 18               | 17       | 16       |
| RESERVED | RESERVED    | RESERVED     | RESERVED          | RESERVED       | RESERVED         | RESERVED | RESERVED |
| NONE     | NONE        | NONE         | NONE              | NONE           | NONE             | NONE     | NONE     |
| 0h       | 0h          | 0h           | 0h                | 0h             | 0h               | 0h       | 0h       |
| 15       | 14          | 13           | 12                | 11             | 10               | 9        | 8        |
| RESERVED | RESERVED    | RESERVED     | RESERVED          | RESERVED       | RESERVED         | RESERVED | RESERVED |
| NONE     | NONE        | NONE         | NONE              | NONE           | NONE             | NONE     | NONE     |
| 0h       | 0h          | 0h           | 0h                | 0h             | 0h               | 0h       | 0h       |
| 7        | 6           | 5            | 4                 | 3              | 2                | 1        | 0        |
| EOF_IT   | LINE_STS_IT | TX_STATUS_IT | STS_FIFO_TRI G_IT | RX_OVERRUN _IT | LAST_RX_BYT E_IT | THR_IT   | RHR_IT   |
| R/W      | R/W         | R/W          | R/W               | R/W            | R/W              | R/W      | R/W      |
| 0h       | 0h          | 0h           | 0h                | 0h             | 0h               | 0h       | 0h       |

## Table 14-15886. UART\_IER\_IRDA Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                            |
|-------|-------------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED    | NONE   | 0h      | Reserved                                                                                                               |
| 7     | EOF_IT      | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the received EOF interrupt. 1 Enables the received EOF interrupt.                 |
| 6     | LINE_STS_IT | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the receiver line status interrupt. 1 Enables the receiver line status interrupt. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15886. UART\_IER\_IRDA Register Field Descriptions (continued)

|   Bit | Field            | Type   | Reset   | Description                                                                                                                              |
|-------|------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
|     5 | TX_STATUS_IT     | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the TX status interrupt. 1 Enables the TX status interrupt.                                         |
|     4 | STS_FIFO_TRIG_IT | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the status FIFO trigger level interrupt. 1 Enables the status FIFO trigger level interrupt.         |
|     3 | RX_OVERRUN_IT    | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the RX overrun interrupt. 1 Enables the RX overrun interrupt.                                       |
|     2 | LAST_RX_BYTE_IT  | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the last byte of frame in RX FIFO interrupt. 1 Enables the last byte of frame in RX FIFO interrupt. |
|     1 | THR_IT           | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the THR interrupt. 1 Enables the THR interrupt.                                                     |
|     0 | RHR_IT           | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the RHR interrupt. 1 Enables the RHR interrupt.                                                     |

## 14.8.2.4.2.7 UART\_IER\_UART Register

## 14.8.2.4.2.7.1 UART\_IER\_UART Register (Offset = 4h) [reset = 0h]

The interrupt enable register (IER) can be programmed to enable/disable any interrupt. There are seven types of interrupt in this mode: receiver error, RHR interrupt, THR interrupt, XOFF received and CTS*/RTS* change of state from low to high. Each interrupt can be enabled/disabled individually. There is also a sleep mode enable bit.

## Return to Summary Table

Table 14-15887. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0004h         |
| UART0           | 0280 0004h         |
| UART1           | 0281 0004h         |
| UART2           | 0282 0004h         |
| UART3           | 0283 0004h         |
| UART4           | 0284 0004h         |
| UART5           | 0285 0004h         |
| UART6           | 0286 0004h         |
| WKUP_UART0      | 2B30 0004h         |

## Figure 14-7861. UART\_IER\_UART Name Register

| 31       | 30       | 29       | 28         | 27            | 26          | 25       | 24       |
|----------|----------|----------|------------|---------------|-------------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED      | RESERVED    | RESERVED | RESERVED |
| R        | R        | R        | R          | R             | R           | R        | R        |
| 0h       | 0h       | 0h       | 0h         | 0h            | 0h          | 0h       | 0h       |
| 23       | 22       | 21       | 20         | 19            | 18          | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED      | RESERVED    | RESERVED | RESERVED |
| R        | R        | R        | R          | R             | R           | R        | R        |
| 0h       | 0h       | 0h       | 0h         | 0h            | 0h          | 0h       | 0h       |
| 15       | 14       | 13       | 12         | 11            | 10          | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED      | RESERVED    | RESERVED | RESERVED |
| R        | R        | R        | R          | R             | R           | R        | R        |
| 0h       | 0h       | 0h       | 0h         | 0h            | 0h          | 0h       | 0h       |
| 7        | 6        | 5        | 4          | 3             | 2           | 1        | 0        |
| CTS_IT   | RTS_IT   | XOFF_IT  | SLEEP_MODE | MODEM_STS_I T | LINE_STS_IT | THR_IT   | RHR_IT   |
| R/W      | R/W      | R/W      | R/W        | R/W           | R/W         | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h         | 0h            | 0h          | 0h       | 0h       |

## Table 14-15888. UART\_IER\_UART Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------|
| 31:8  | RESERVED | R      | 0h      |                                                                                      |
| 7     | CTS_IT   | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the CTS* interrupt 1 Enables the CTS* interrupt |
| 6     | RTS_IT   | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the RTS* interrupt 1 Enables the RTS* interrupt |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15888. UART\_IER\_UART Register Field Descriptions (continued)

|   Bit | Field        | Type   | Reset   | Description                                                                                                                        |
|-------|--------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------|
|     5 | XOFF_IT      | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the XOFF interrupt 1 Enables the XOFF interrupt                                               |
|     4 | SLEEP_MODE   | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables sleep mode 1 Enables sleep mode (stop baud rate clock when the module is inactive)            |
|     3 | MODEM_STS_IT | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the modem status register interrupt 1 Enables the modem status register interrupt             |
|     2 | LINE_STS_IT  | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the receiver line status interrupt 1 Enables the receiver line status interrupt               |
|     1 | THR_IT       | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the THR interrupt 1 Enables the THR interrupt                                                 |
|     0 | RHR_IT       | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disables the RHR interrupt and time out interrupt. 1 Enables the RHR interrupt and time out interrupt. |

## 14.8.2.4.2.8 UART\_EFR Register

## 14.8.2.4.2.8.1 UART\_EFR Register (Offset = 8h) [reset = 0h]

Enhanced Feature Register

Return to Summary Table

## Table 14-15889. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0008h         |
| UART0           | 0280 0008h         |
| UART1           | 0281 0008h         |
| UART2           | 0282 0008h         |
| UART3           | 0283 0008h         |
| UART4           | 0284 0008h         |
| UART5           | 0285 0008h         |
| UART6           | 0286 0008h         |
| WKUP_UART0      | 2B30 0008h         |

## Figure 14-7862. UART\_EFR Name Register

| 31           | 30          | 29                   | 28           | 27       | 26              | 25              | 24       |
|--------------|-------------|----------------------|--------------|----------|-----------------|-----------------|----------|
| RESERVED     | RESERVED    | RESERVED             | RESERVED     | RESERVED | RESERVED        | RESERVED        | RESERVED |
| NONE         | NONE        | NONE                 | NONE         | NONE     | NONE            | NONE            | NONE     |
| 0h           | 0h          | 0h                   | 0h           | 0h       | 0h              | 0h              | 0h       |
| 23           | 22          | 21                   | 20           | 19       | 18              | 17              | 16       |
| RESERVED     | RESERVED    | RESERVED             | RESERVED     | RESERVED | RESERVED        | RESERVED        | RESERVED |
| NONE         | NONE        | NONE                 | NONE         | NONE     | NONE            | NONE            | NONE     |
| 0h           | 0h          | 0h                   | 0h           | 0h       | 0h              | 0h              | 0h       |
| 15           | 14          | 13                   | 12           | 11       | 10              | 9               | 8        |
| RESERVED     | RESERVED    | RESERVED             | RESERVED     | RESERVED | RESERVED        | RESERVED        | RESERVED |
| NONE         | NONE        | NONE                 | NONE         | NONE     | NONE            | NONE            | NONE     |
| 0h           | 0h          | 0h                   | 0h           | 0h       | 0h              | 0h              | 0h       |
| 7            | 6           | 5                    | 4            | 3        | 2               | 1               | 0        |
| AUTO_CTS_E N | AUTO_RTS_EN | SPECIAL_CHA R_DETECT | ENHANCED_E N |          | SW_FLOW_CONTROL | SW_FLOW_CONTROL |          |
| R/W          | R/W         | R/W                  | R/W          |          | R/W             | R/W             |          |
| 0h           | 0h          | 0h                   | 0h           |          | 0h              | 0h              |          |

## Table 14-15890. UART\_EFR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                              |
|-------|-------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                 |
| 7     | AUTO_CTS_EN | R/W    | 0h      | Auto-CTS enable bit. 0: Normal operation. 1: Auto-CTS flow control is enabled i.e. transmission is halted when the CTS* pin is high (inactive). Reset Source: mod_g_arstn                                                                                                                                |
| 6     | AUTO_RTS_EN | R/W    | 0h      | Auto-RTS enable bit. 0: Normal operation. 1: Auto- RTS flow control is enabled i.e. RTS* pin goes high (inactive) when the receiver FIFO HALT trigger level, TCR[3:0], is reached, and goes low (active) when the receiver FIFO RESTORE transmission trigger level is reached. Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15890. UART\_EFR Register Field Descriptions (continued)

| Bit   | Field                | Type   | Reset   | Description                                                                                                                                                                                                                                                              |
|-------|----------------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5     | SPECIAL_CHAR_DETEC T | R/W    | 0h      | 0: Normal operation. 1: Special character detect enable. Received data is compared with XOFF2 data. If a match occurs the received data is transferred to RX FIFO and IIR bit 4 is set to 1 to indicate a special character has been detected. Reset Source: mod_g_arstn |
| 4     | ENHANCED_EN          | R/W    | 0h      | Enhanced functions write enable bit. 0: Disables Writing to IER bits 4-7, FCR bits 4-5, and MCR bits 5-7. 1: Enables Writing to IER bits 4-7, FCR bits 4-5, and MCR bits 5-7. Reset Source: mod_g_arstn                                                                  |
| 3:0   | SW_FLOW_CONTROL      | R/W    | 0h      | Combinations of Software flow control can be selected by programming bit 3 - bit 0. See Software Flow Control Options Reset Source: mod_g_arstn                                                                                                                          |

## 14.8.2.4.2.9 UART\_FCR Register

## 14.8.2.4.2.9.1 UART\_FCR Register (Offset = 8h) [reset = 0h]

FIFO Control Register

Notes:

Bits 4 and 5 can only be written to when EFR[4] = 1

Bits 0 to 3 can be changed only when the baud clock is not running (DLL and DLH set to 0)

Always make sure that the FIFO is empty when disabling or enabling the FIFO, or reset it if this can't be guaranteed.

See the Transmit FIFO Trigger section of the device TRM for FCR[5:4] setting restriction when SCR[6]=1 See the Recieve FIFO Trigger section of the device TRM for FCR[7:6] setting restriction when SCR[7]=1

## Return to Summary Table

Table 14-15891. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0008h         |
| UART0           | 0280 0008h         |
| UART1           | 0281 0008h         |
| UART2           | 0282 0008h         |
| UART3           | 0283 0008h         |
| UART4           | 0284 0008h         |
| UART5           | 0285 0008h         |
| UART6           | 0286 0008h         |
| WKUP_UART0      | 2B30 0008h         |

## Figure 14-7863. UART\_FCR Name Register

| 31           | 30           | 29           | 28           | 27          | 26             | 25             | 24          |
|--------------|--------------|--------------|--------------|-------------|----------------|----------------|-------------|
| RESERVED_24  | RESERVED_24  | RESERVED_24  | RESERVED_24  | RESERVED_24 | RESERVED_24    | RESERVED_24    | RESERVED_24 |
| R            | R            | R            | R            | R           | R              | R              | R           |
| 0h           | 0h           | 0h           | 0h           | 0h          | 0h             | 0h             | 0h          |
| 23           | 22           | 21           | 20           | 19          | 18             | 17             | 16          |
| RESERVED_24  | RESERVED_24  | RESERVED_24  | RESERVED_24  | RESERVED_24 | RESERVED_24    | RESERVED_24    | RESERVED_24 |
| R            | R            | R            | R            | R           | R              | R              | R           |
| 0h           | 0h           | 0h           | 0h           | 0h          | 0h             | 0h             | 0h          |
| 15           | 14           | 13           | 12           | 11          | 10             | 9              | 8           |
| RESERVED_24  | RESERVED_24  | RESERVED_24  | RESERVED_24  | RESERVED_24 | RESERVED_24    | RESERVED_24    | RESERVED_24 |
| R            | R            | R            | R            | R           | R              | R              | R           |
| 0h           | 0h           | 0h           | 0h           | 0h          | 0h             | 0h             | 0h          |
| 7            | 6            | 5            | 4            | 3           | 2              | 1              | 0           |
| RX_FIFO_TRIG | RX_FIFO_TRIG | TX_FIFO_TRIG | TX_FIFO_TRIG | DMA_MODE    | TX_FIFO_CLE AR | RX_FIFO_CLE AR | FIFO_EN     |
| W            | W            | W            | W            | W           | W              | W              | W           |
| 0h           | 0h           | 0h           | 0h           | 0h          | 0h             | 0h             | 0h          |

## Table 14-15892. UART\_FCR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description   |
|-------|-------------|--------|---------|---------------|
| 31:8  | RESERVED_24 | R      | 0h      |               |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15892. UART\_FCR Register Field Descriptions (continued)

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                      |
|-------|---------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:6   | RX_FIFO_TRIG  | W      | 0h      | Sets the trigger level for the RX FIFO: If SCR[7] = 0 and TLR[7:4] = 0000: 00: 8 characters 01: 16 characters 10: 56 characters 11: 60 characters If SCR[7] = 0 and TLR[7:4] != 0000, RX_FIFO_TRIG is not considered. If SCR[7]=1, RX_FIFO_TRIG is 2 LSB of the trigger level [1-63 on 6 bits] with the granularity 1. Reset Source: mod_g_arstn |
| 5:4   | TX_FIFO_TRIG  | W      | 0h      | Sets the trigger level for the TX FIFO: If SCR[6] = 0 and TLR[3:0] = 0000: 00: 8 spaces 01: 16 spaces 10: 32 spaces 11: 56 spaces If SCR[6] = 0 and TLR[3:0] != 0000, TX_FIFO_TRIG is not considered. If SCR[6]=1, TX_FIFO_TRIG is 2 LSB of the trigger level [1-63 on 6 bits] with the granularity 1 Reset Source: mod_g_arstn                  |
| 3     | DMA_MODE      | W      | 0h      | This register is considered if SCR[0] = 0. Reset Source: mod_g_arstn 0 DMA_MODE 0 (No DMA) 1 DMA_MODE 1 (UART_nDMA_REQ[0] in TX, UART_nDMA_REQ[1] in RX)                                                                                                                                                                                         |
| 2     | TX_FIFO_CLEAR | W      | 0h      | Reset Source: mod_g_arstn 0 No change 1 Clears the transmit FIFO and resets its counter logic to zero. Returns to zero after clearing FIFO.                                                                                                                                                                                                      |
| 1     | RX_FIFO_CLEAR | W      | 0h      | Reset Source: mod_g_arstn 0 No change 1 Clears the receive FIFO and resets its counter logic to zero. Returns to zero after clearing FIFO.                                                                                                                                                                                                       |
| 0     | FIFO_EN       | W      | 0h      | Reset Source: mod_g_arstn 0 Disables the transmit and receive FIFOs. The transmit and receive holding registers are one byte FIFOs. 1 : Enables the transmit and receive FIFOs.The transmit and receive holding registers are 64-bytes FIFOs.                                                                                                    |

## 14.8.2.4.2.10 UART\_IIR\_CIR Register

## 14.8.2.4.2.10.1 UART\_IIR\_CIR Register (Offset = 8h) [reset = 0h]

The IIR is a read-only register, which provides the source of the interrupt in a prioritized manner.

Return to Summary Table

## Table 14-15893. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0008h         |
| UART0           | 0280 0008h         |
| UART1           | 0281 0008h         |
| UART2           | 0282 0008h         |
| UART3           | 0283 0008h         |
| UART4           | 0284 0008h         |
| UART5           | 0285 0008h         |
| UART6           | 0286 0008h         |
| WKUP_UART0      | 2B30 0008h         |

## Figure 14-7864. UART\_IIR\_CIR Name Register

| 31       | 30       | 29           | 28       | 27       | 26         | 25       | 24       |
|----------|----------|--------------|----------|----------|------------|----------|----------|
| RESERVED | RESERVED | RESERVED     | RESERVED | RESERVED | RESERVED   | RESERVED | RESERVED |
| NONE     | NONE     | NONE         | NONE     | NONE     | NONE       | NONE     | NONE     |
| 0h       | 0h       | 0h           | 0h       | 0h       | 0h         | 0h       | 0h       |
| 23       | 22       | 21           | 20       | 19       | 18         | 17       | 16       |
| RESERVED | RESERVED | RESERVED     | RESERVED | RESERVED | RESERVED   | RESERVED | RESERVED |
| NONE     | NONE     | NONE         | NONE     | NONE     | NONE       | NONE     | NONE     |
| 0h       | 0h       | 0h           | 0h       | 0h       | 0h         | 0h       | 0h       |
| 15       | 14       | 13           | 12       | 11       | 10         | 9        | 8        |
| RESERVED | RESERVED | RESERVED     | RESERVED | RESERVED | RESERVED   | RESERVED | RESERVED |
| NONE     | NONE     | NONE         | NONE     | NONE     | NONE       | NONE     | NONE     |
| 0h       | 0h       | 0h           | 0h       | 0h       | 0h         | 0h       | 0h       |
| 7        | 6        | 5            | 4        | 3        | 2          | 1        | 0        |
| RESERVED | RESERVED | TX_STATUS_IT | RESERVED | RX_OE_IT | RX_STOP_IT | THR_IT   | RHR_IT   |
| NONE     | NONE     | R            | NONE     | R        | R          | R        | R        |
| 0h       | 0h       | 0h           | 0h       | 0h       | 0h         | 0h       | 0h       |

## Table 14-15894. UART\_IIR\_CIR Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                             |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------|
| 31:6  | RESERVED     | NONE   | 0h      | Reserved                                                                                |
| 5     | TX_STATUS_IT | R      | 0h      | Reset Source: mod_g_arstn 0 TX status interrupt inactive 1 TX status interrupt active   |
| 4     | RESERVED     | NONE   | 0h      | Reserved                                                                                |
| 3     | RX_OE_IT     | R      | 0h      | Reset Source: mod_g_arstn 0 RX overrun interrupt inactive 1 RX overrun interrupt active |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15894. UART\_IIR\_CIR Register Field Descriptions (continued)

|   Bit | Field      | Type   | Reset   | Description                                                                                 |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------|
|     2 | RX_STOP_IT | R      | 0h      | Reset Source: mod_g_arstn 0 Receive stop interrupt inactive 1 Receive stop interrupt active |
|     1 | THR_IT     | R      | 0h      | Reset Source: mod_g_arstn 0 THR interrupt inactive 1 THR interrupt active                   |
|     0 | RHR_IT     | R      | 0h      | Reset Source: mod_g_arstn 0 RHR interrupt inactive 1 RHR interrupt active                   |

## 14.8.2.4.2.11 UART\_IIR\_IRDA Register

## 14.8.2.4.2.11.1 UART\_IIR\_IRDA Register (Offset = 8h) [reset = 0h]

The IIR is a read-only register, which provides the source of the interrupt in a prioritized manner.

Return to Summary Table

## Table 14-15895. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0008h         |
| UART0           | 0280 0008h         |
| UART1           | 0281 0008h         |
| UART2           | 0282 0008h         |
| UART3           | 0283 0008h         |
| UART4           | 0284 0008h         |
| UART5           | 0285 0008h         |
| UART6           | 0286 0008h         |
| WKUP_UART0      | 2B30 0008h         |

## Figure 14-7865. UART\_IIR\_IRDA Name Register

| 31       | 30          | 29           | 28          | 27       | 26                    | 25       | 24       |
|----------|-------------|--------------|-------------|----------|-----------------------|----------|----------|
| RESERVED | RESERVED    | RESERVED     | RESERVED    | RESERVED | RESERVED              | RESERVED | RESERVED |
| NONE     | NONE        | NONE         | NONE        | NONE     | NONE                  | NONE     | NONE     |
| 0h       | 0h          | 0h           | 0h          | 0h       | 0h                    | 0h       | 0h       |
| 23       | 22          | 21           | 20          | 19       | 18                    | 17       | 16       |
| RESERVED | RESERVED    | RESERVED     | RESERVED    | RESERVED | RESERVED              | RESERVED | RESERVED |
| NONE     | NONE        | NONE         | NONE        | NONE     | NONE                  | NONE     | NONE     |
| 0h       | 0h          | 0h           | 0h          | 0h       | 0h                    | 0h       | 0h       |
| 15       | 14          | 13           | 12          | 11       | 10                    | 9        | 8        |
| RESERVED | RESERVED    | RESERVED     | RESERVED    | RESERVED | RESERVED              | RESERVED | RESERVED |
| NONE     | NONE        | NONE         | NONE        | NONE     | NONE                  | NONE     | NONE     |
| 0h       | 0h          | 0h           | 0h          | 0h       | 0h                    | 0h       | 0h       |
| 7        | 6           | 5            | 4           | 3        | 2                     | 1        | 0        |
| EOF_IT   | LINE_STS_IT | TX_STATUS_IT | STS_FIFO_IT | RX_OE_IT | RX_FIFO_LAS T_BYTE_IT | THR_IT   | RHR_IT   |
| R        | R           | R            | R           | R        | R                     | R        | R        |
| 0h       | 0h          | 0h           | 0h          | 0h       | 0h                    | 0h       | 0h       |

## Table 14-15896. UART\_IIR\_IRDA Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                 |
|-------|-------------|--------|---------|-------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED    | NONE   | 0h      | Reserved                                                                                                    |
| 7     | EOF_IT      | R      | 0h      | Reset Source: mod_g_arstn 0 Received EOF interrupt inactive 1 Received EOF interrupt active                 |
| 6     | LINE_STS_IT | R      | 0h      | Reset Source: mod_g_arstn 0 Receiver line status interrupt inactive 1 Receiver line status interrupt active |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15896. UART\_IIR\_IRDA Register Field Descriptions (continued)

|   Bit | Field                | Type   | Reset   | Description                                                                                                                   |
|-------|----------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------|
|     5 | TX_STATUS_IT         | R      | 0h      | Reset Source: mod_g_arstn 0 TX status interrupt inactive 1 TX status interrupt active                                         |
|     4 | STS_FIFO_IT          | R      | 0h      | Reset Source: mod_g_arstn 0 Status FIFO trigger level interrupt inactive 1 Status FIFO trigger level interrupt active         |
|     3 | RX_OE_IT             | R      | 0h      | Reset Source: mod_g_arstn 0 RX overrun interrupt inactive 1 RX overrun interrupt active                                       |
|     2 | RX_FIFO_LAST_BYTE_IT | R      | 0h      | Reset Source: mod_g_arstn 0 Last byte of frame in RX FIFO interrupt inactive 1 Last byte of frame in RX FIFO interrupt active |
|     1 | THR_IT               | R      | 0h      | Reset Source: mod_g_arstn 0 THR interrupt inactive 1 THR interrupt active                                                     |
|     0 | RHR_IT               | R      | 0h      | Reset Source: mod_g_arstn 0 RHR interrupt inactive 1 RHR interrupt active                                                     |

## 14.8.2.4.2.12 UART\_IIR\_UART Register

## 14.8.2.4.2.12.1 UART\_IIR\_UART Register (Offset = 8h) [reset = 1h]

The IIR is a read-only register, which provides the source of the interrupt in a prioritized manner.

Return to Summary Table

## Table 14-15897. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0008h         |
| UART0           | 0280 0008h         |
| UART1           | 0281 0008h         |
| UART2           | 0282 0008h         |
| UART3           | 0283 0008h         |
| UART4           | 0284 0008h         |
| UART5           | 0285 0008h         |
| UART6           | 0286 0008h         |
| WKUP_UART0      | 2B30 0008h         |

## Figure 14-7866. UART\_IIR\_UART Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| FCR_MIRROR  | FCR_MIRROR  |             |             | IT_TYPE     |             |             | IT_PENDING  |
| R           | R           |             |             | R           |             |             | R           |
| 0h          | 0h          |             |             | 0h          |             |             | 1h          |

## Table 14-15898. UART\_IIR\_UART Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                           |
|-------|-------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                                                                                                                                                                                                                                                       |
| 7:6   | FCR_MIRROR  | R      | 0h      | Mirror the contents of FCR[0] on both bits. Reset Source: mod_g_arstn                                                                                                                                                                                                                                 |
| 5:1   | IT_TYPE     | R      | 0h      | Reset Source: mod_g_arstn 0 Modem Interrupt. Priority=4 1 THR interrupt. Priority=3 2 RHR interrupt. Priority=2 3 Receiver line status error. Priority=3 6 Rx timeout. Priority=2 8 Xoff/Special character. Priority=5 16 CTS, RTS, DSR change state from active (low) to inactive (high). Priority=6 |

<!-- image -->

<!-- image -->

## Table 14-15898. UART\_IIR\_UART Register Field Descriptions (continued)

|   Bit | Field      | Type   | Reset   | Description                                                                   |
|-------|------------|--------|---------|-------------------------------------------------------------------------------|
|     0 | IT_PENDING | R      | 1h      | Reset Source: mod_g_arstn 0 An interrupt is pending 1 No interrupt is pending |

## 14.8.2.4.2.13 UART\_LCR Register

## 14.8.2.4.2.13.1 UART\_LCR Register (Offset = Ch) [reset = 0h]

LCR[6:0] define parameters of the transmission and reception. Note: As soon as LCR[6] is set to 1, the TX line is forced to 0 and remains in this state as long as LCR[6] = 1.

Return to Summary Table

Table 14-15899. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 000Ch         |
| UART0           | 0280 000Ch         |
| UART1           | 0281 000Ch         |
| UART2           | 0282 000Ch         |
| UART3           | 0283 000Ch         |
| UART4           | 0284 000Ch         |
| UART5           | 0285 000Ch         |
| UART6           | 0286 000Ch         |
| WKUP_UART0      | 2B30 000Ch         |

## Figure 14-7867. UART\_LCR Name Register

| 31          | 30          | 29            | 28            | 27          | 26          | 25          | 24          |
|-------------|-------------|---------------|---------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24   | RESERVED_24   | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R             | R             | R           | R           | R           | R           |
| 0h          | 0h          | 0h            | 0h            | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21            | 20            | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24   | RESERVED_24   | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R             | R             | R           | R           | R           | R           |
| 0h          | 0h          | 0h            | 0h            | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13            | 12            | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24   | RESERVED_24   | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R             | R             | R           | R           | R           | R           |
| 0h          | 0h          | 0h            | 0h            | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5             | 4             | 3           | 2           | 1           | 0           |
| DIV_EN      | BREAK_EN    | PARITY_TYPE 2 | PARITY_TYPE 1 | PARITY_EN   | NB_STOP     | CHAR_LENGTH | CHAR_LENGTH |
| R/W         | R/W         | R/W           | R/W           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h            | 0h            | 0h          | 0h          | 0h          | 0h          |

## Table 14-15900. UART\_LCR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                      |
|-------|-------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                                                                                                                  |
| 7     | DIV_EN      | R/W    | 0h      | Reset Source: mod_g_arstn 0 Normal operating condition 1 Divisor latch enable. Allows to access to DLL, DLH and other registers (refer to the registers mapping) |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15900. UART\_LCR Register Field Descriptions (continued)

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                                                                                     |
|-------|--------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6     | BREAK_EN     | R/W    | 0h      | Break control bit. Reset Source: mod_g_arstn 0 Normal operating condition. 1 Forces the transmitter output to go low to alert the communication terminal                                                                                                                        |
| 5     | PARITY_TYPE2 | R/W    | 0h      | Selects the forced parity format [if LCR[3] = 1]. If LCR[5] = 1 and LCR[4] = 0, the parity bit is forced to 1 in the transmitted and received data. If LCR[5] = 1 and LCR[4] = 1, the parity bit is forced to 0 in the transmitted and received data. Reset Source: mod_g_arstn |
| 4     | PARITY_TYPE1 | R/W    | 0h      | Reset Source: mod_g_arstn 0 Odd parity is generated (if LCR[3] = 1) 1 Even parity is generated (if LCR[3] = 1)                                                                                                                                                                  |
| 3     | PARITY_EN    | R/W    | 0h      | Reset Source: mod_g_arstn 0 No parity 1 A parity bit is generated during transmission and the receiver checks for received parity.                                                                                                                                              |
| 2     | NB_STOP      | R/W    | 0h      | Specifies the number of stop bits: Reset Source: mod_g_arstn 0 1 stop bits (word length = 5, 6, 7, 8) 1 1.5 stop bits (word length = 5) in USART mode. 2 stop bits (word length = 6, 7, 8)                                                                                      |
| 1:0   | CHAR_LENGTH  | R/W    | 0h      | Specifies the word length to be transmitted or received. Reset Source: mod_g_arstn 0 5 bits 1 6 bits 2 7 bits 3 8 bits                                                                                                                                                          |

## 14.8.2.4.2.14 UART\_MCR Register

## 14.8.2.4.2.14.1 UART\_MCR Register (Offset = 10h) [reset = 0h]

MCR[3:0] controls the interface with the modem, data set or peripheral device that is emulating the modem.

Return to Summary Table

## Table 14-15901. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0010h         |
| UART0           | 0280 0010h         |
| UART1           | 0281 0010h         |
| UART2           | 0282 0010h         |
| UART3           | 0283 0010h         |
| UART4           | 0284 0010h         |
| UART5           | 0285 0010h         |
| UART6           | 0286 0010h         |
| WKUP_UART0      | 2B30 0010h         |

## Figure 14-7868. UART\_MCR Name Register

| 31          | 30          | 29          | 28           | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|--------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24  | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R            | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h           | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20           | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24  | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R            | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h           | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12           | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24  | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R            | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h           | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4            | 3           | 2           | 1           | 0           |
| RESERVED    | TCR_TLR     | XON_EN      | LOOPBACK_E N | CD_STS_CH   | RI_STS_CH   | RTS         | DTR         |
| R           | R/W         | R/W         | R/W          | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h           | 0h          | 0h          | 0h          | 0h          |

## Table 14-15902. UART\_MCR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                          |
|-------|-------------|--------|---------|--------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                                      |
| 7     | RESERVED    | R      | 0h      |                                                                                      |
| 6     | TCR_TLR     | R/W    | 0h      | Reset Source: mod_g_arstn 0 No action 1 Enables access to the TCR and TLR registers. |
| 5     | XON_EN      | R/W    | 0h      | Reset Source: mod_g_arstn 0 Disable 'XON any' function 1 Enable 'XON any' function   |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15902. UART\_MCR Register Field Descriptions (continued)

|   Bit | Field       | Type   | Reset   | Description                                                                                                                                                                                                                    |
|-------|-------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     4 | LOOPBACK_EN | R/W    | 0h      | Reset Source: mod_g_arstn 0 Normal operating mode 1 Enable local loopback mode (internal). In this mode the MCR[3:0] signals are looped back into MSR[7:4]. The transmit output is looped back to the receive input internally |
|     3 | CD_STS_CH   | R/W    | 0h      | Reset Source: mod_g_arstn 0 In loopback forces DCD* input high and IRQ outputs to inactive state. 1 In loopback forces DCD* input low and IRQ outputs to inactive state.                                                       |
|     2 | RI_STS_CH   | R/W    | 0h      | Reset Source: mod_g_arstn 0 In loopback forces RI* input high. 1 In loopback forces RI* input low.                                                                                                                             |
|     1 | RTS         | R/W    | 0h      | In loop back controls MSR[4]. If auto-RTS is enabled the RTS* output is controlled by hardware flow control. Reset Source: mod_g_arstn 0 Force RTS* output to inactive (high). 1 Force RTS* output to active (low).            |
|     0 | DTR         | R/W    | 0h      | Reset Source: mod_g_arstn 0 Force DTR* output to inactive (high). 1 Force DTR* output to active (low).                                                                                                                         |

## 14.8.2.4.2.15 UART\_XON1\_ADDR1 Register

## 14.8.2.4.2.15.1 UART\_XON1\_ADDR1 Register (Offset = 10h) [reset = 0h]

XON1/ADDR1 Register

Return to Summary Table

## Table 14-15903. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0010h         |
| UART0           | 0280 0010h         |
| UART1           | 0281 0010h         |
| UART2           | 0282 0010h         |
| UART3           | 0283 0010h         |
| UART4           | 0284 0010h         |
| UART5           | 0285 0010h         |
| UART6           | 0286 0010h         |
| WKUP_UART0      | 2B30 0010h         |

## Figure 14-7869. UART\_XON1\_ADDR1 Name Register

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
| XON_WORD1 | XON_WORD1 | XON_WORD1 | XON_WORD1 | XON_WORD1 | XON_WORD1 | XON_WORD1 | XON_WORD1 |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-15904. UART\_XON1\_ADDR1 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                        |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED  | NONE   | 0h      | Reserved                                                                                                           |
| 7:0   | XON_WORD1 | R/W    | 0h      | Used to store the 8-bit XON1 character in UART modes and ADDR1 address 1 for IrDA modes. Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4.2.16 UART\_LSR\_CIR Register

## 14.8.2.4.2.16.1 UART\_LSR\_CIR Register (Offset = 14h) [reset = 81h]

Return to Summary Table

Table 14-15905. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0014h         |
| UART0           | 0280 0014h         |
| UART1           | 0281 0014h         |
| UART2           | 0282 0014h         |
| UART3           | 0283 0014h         |
| UART4           | 0284 0014h         |
| UART5           | 0285 0014h         |
| UART6           | 0286 0014h         |
| WKUP_UART0      | 2B30 0014h         |

## Figure 14-7870. UART\_LSR\_CIR Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24        |
|-----------|----------|----------|----------|----------|----------|----------|-----------|
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16        |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8         |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0         |
| THR_EMPTY | RESERVED | RX_STOP  |          | RESERVED |          |          | RX_FIFO_E |
| R         | R        | R        |          | NONE     |          |          | R         |
| 1h        | 0h       | 0h       |          | 0h       |          |          | 1h        |

## Table 14-15906. UART\_LSR\_CIR Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                             |
|-------|-----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                |
| 7     | THR_EMPTY | R      | 1h      | Reset Source: mod_g_arstn 0 Transmit holding register (TX FIFO) is not empty 1 Transmit hold register (TX FIFO) is empty. The transmission is not necessarily completed |
| 6     | RESERVED  | R      | 0h      |                                                                                                                                                                         |

<!-- image -->

## Table 14-15906. UART\_LSR\_CIR Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                 |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5     | RX_STOP   | R      | 0h      | The RX_STOP is generated based on the value set in the BOF Length register (EBLR). It is cleared on a single read of the LSR register Reset Source: mod_g_arstn 0 Reception is on going or waiting for a new frame 1 Reception is completed |
| 4:1   | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                    |
| 0     | RX_FIFO_E | R      | 1h      | Reset Source: mod_g_arstn 0 No data in the receive FIFO 1 At least one data character in the RX FIFO                                                                                                                                        |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4.2.17 UART\_LSR\_IRDA Register

## 14.8.2.4.2.17.1 UART\_LSR\_IRDA Register (Offset = 14h) [reset = 83h]

Return to Summary Table

Table 14-15907. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0014h         |
| UART0           | 0280 0014h         |
| UART1           | 0281 0014h         |
| UART2           | 0282 0014h         |
| UART3           | 0283 0014h         |
| UART4           | 0284 0014h         |
| UART5           | 0285 0014h         |
| UART6           | 0286 0014h         |
| WKUP_UART0      | 2B30 0014h         |

## Figure 14-7871. UART\_LSR\_IRDA Name Register

| 31        | 30             | 29            | 28              | 27       | 26       | 25         | 24        |
|-----------|----------------|---------------|-----------------|----------|----------|------------|-----------|
| RESERVED  | RESERVED       | RESERVED      | RESERVED        | RESERVED | RESERVED | RESERVED   | RESERVED  |
| NONE      | NONE           | NONE          | NONE            | NONE     | NONE     | NONE       | NONE      |
| 0h        | 0h             | 0h            | 0h              | 0h       | 0h       | 0h         | 0h        |
| 23        | 22             | 21            | 20              | 19       | 18       | 17         | 16        |
| RESERVED  | RESERVED       | RESERVED      | RESERVED        | RESERVED | RESERVED | RESERVED   | RESERVED  |
| NONE      | NONE           | NONE          | NONE            | NONE     | NONE     | NONE       | NONE      |
| 0h        | 0h             | 0h            | 0h              | 0h       | 0h       | 0h         | 0h        |
| 15        | 14             | 13            | 12              | 11       | 10       | 9          | 8         |
| RESERVED  | RESERVED       | RESERVED      | RESERVED        | RESERVED | RESERVED | RESERVED   | RESERVED  |
| NONE      | NONE           | NONE          | NONE            | NONE     | NONE     | NONE       | NONE      |
| 0h        | 0h             | 0h            | 0h              | 0h       | 0h       | 0h         | 0h        |
| 7         | 6              | 5             | 4               | 3        | 2        | 1          | 0         |
| THR_EMPTY | STS_FIFO_FUL L | RX_LAST_BYT E | FRAME_TOO_ LONG | ABORT    | CRC      | STS_FIFO_E | RX_FIFO_E |
| R         | R              | R             | R               | R        | R        | R          | R         |
| 1h        | 0h             | 0h            | 0h              | 0h       | 0h       | 1h         | 1h        |

## Table 14-15908. UART\_LSR\_IRDA Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                             |
|-------|---------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                |
| 7     | THR_EMPTY     | R      | 1h      | Reset Source: mod_g_arstn 0 Transmit holding register (TX FIFO) is not empty 1 Transmit hold register (TX FIFO) is empty. The transmission is not necessarily completed |
| 6     | STS_FIFO_FULL | R      | 0h      | Reset Source: mod_g_arstn 0 Status FIFO not full 1 Status FIFO full                                                                                                     |

<!-- image -->

## Table 14-15908. UART\_LSR\_IRDA Register Field Descriptions (continued)

|   Bit | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     5 | RX_LAST_BYTE   | R      | 0h      | Reset Source: mod_g_arstn 0 The RX FIFO (RHR) does not contain the last byte of the frame to be read 1 The RX FIFO (RHR) contains the last byte of the frame to be read.This bit is only set when the last byte of a frame is available to be read. It is used to determine the frame boundary. It is cleared on a single read of the LSR register                                                               |
|     4 | FRAME_TOO_LONG | R      | 0h      | Reset Source: mod_g_arstn 0 No frame-too-long error in frame 1 Frame-too-long error in the frame at the top of the STATUS FIFO, [next character to be read]. This bit is set to 1 when a frame exceeding the maximum length (set by RXFLH and RXFLL registers) has been received. When this error is detected, current frame reception is terminated. Reception is stopped until the next START flag is detected |
|     3 | ABORT          | R      | 0h      | Reset Source: mod_g_arstn 0 No abort pattern error in frame 1 Abort pattern is received. SIR & MIR: Abort pattern. FIR: Illegal symbol                                                                                                                                                                                                                                                                           |
|     2 | CRC            | R      | 0h      | Reset Source: mod_g_arstn 0 No CRC error in frame 1 CRC error in the frame at the top of the STATUS FIFO (next character to be read)                                                                                                                                                                                                                                                                             |
|     1 | STS_FIFO_E     | R      | 1h      | Reset Source: mod_g_arstn 0 Status FIFO not empty 1 Status FIFO empty                                                                                                                                                                                                                                                                                                                                            |
|     0 | RX_FIFO_E      | R      | 1h      | Reset Source: mod_g_arstn 0 No data in the receive FIFO 1 At least one data character in the RX FIFO                                                                                                                                                                                                                                                                                                             |

<!-- image -->

## 14.8.2.4.2.18 UART\_LSR\_UART Register

## 14.8.2.4.2.18.1 UART\_LSR\_UART Register (Offset = 14h) [reset = 60h]

Return to Summary Table

Table 14-15909. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0014h         |
| UART0           | 0280 0014h         |
| UART1           | 0281 0014h         |
| UART2           | 0282 0014h         |
| UART3           | 0283 0014h         |
| UART4           | 0284 0014h         |
| UART5           | 0285 0014h         |
| UART6           | 0286 0014h         |
| WKUP_UART0      | 2B30 0014h         |

## Figure 14-7872. UART\_LSR\_UART Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RX_FIFO_STS | TX_SR_E     | TX_FIFO_E   | RX_BI       | RX_FE       | RX_PE       | RX_OE       | RX_FIFO_E   |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 1h          | 1h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15910. UART\_LSR\_UART Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                  |
|-------|-------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                                                                                                                                              |
| 7     | RX_FIFO_STS | R      | 0h      | Reset Source: mod_g_arstn 0 Normal operation 1 At least one parity error, framing error or break indication in the RX FIFO. Bit 7 is cleared when no more errors are present in the RX FIFO. |
| 6     | TX_SR_E     | R      | 1h      | Reset Source: mod_g_arstn 0 Transmitter hold (TX FIFO) and shift registers are not empty. 1 Transmitter hold (TX FIFO) and shift registers are empty                                         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15910. UART\_LSR\_UART Register Field Descriptions (continued)

|   Bit | Field     | Type   | Reset   | Description                                                                                                                                                                                                                  |
|-------|-----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     5 | TX_FIFO_E | R      | 1h      | Reset Source: mod_g_arstn 0 Transmit hold register (TX FIFO) is not empty 1 Transmit hold register (TX FIFO) is empty. The transmission is not necessarily completed.                                                        |
|     4 | RX_BI     | R      | 0h      | Reset Source: mod_g_arstn 0 No break condition 1 A break was detected while the data being read from the RX FIFO was being received. (i.e. RX input was low for one character + 1 bit time frame).                           |
|     3 | RX_FE     | R      | 0h      | Reset Source: mod_g_arstn 0 No framing error in data being read from RX FIFO. 1 Framing error occurred in data being read from RX FIFO.(received data did not have a valid stop bit)                                         |
|     2 | RX_PE     | R      | 0h      | Reset Source: mod_g_arstn 0 No parity error in data being read from RX FIFO. 1 Parity error in data being read from RX FIFO                                                                                                  |
|     1 | RX_OE     | R      | 0h      | Reset Source: mod_g_arstn 0 No overrun error 1 Overrun error has occurred. Set when the character held in the receive shift register is not transferred to the RX FIFO. This case can occurs only when receive FIFO is full. |
|     0 | RX_FIFO_E | R      | 0h      | Reset Source: mod_g_arstn 0 No data in the receive FIFO 1 At least one data character in the RX FIFO                                                                                                                         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4.2.19 UART\_XON2\_ADDR2 Register

## 14.8.2.4.2.19.1 UART\_XON2\_ADDR2 Register (Offset = 14h) [reset = 0h]

XON2/ADDR2 Register

Return to Summary Table

## Table 14-15911. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0014h         |
| UART0           | 0280 0014h         |
| UART1           | 0281 0014h         |
| UART2           | 0282 0014h         |
| UART3           | 0283 0014h         |
| UART4           | 0284 0014h         |
| UART5           | 0285 0014h         |
| UART6           | 0286 0014h         |
| WKUP_UART0      | 2B30 0014h         |

## Figure 14-7873. UART\_XON2\_ADDR2 Name Register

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
| XON_WORD2 | XON_WORD2 | XON_WORD2 | XON_WORD2 | XON_WORD2 | XON_WORD2 | XON_WORD2 | XON_WORD2 |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-15912. UART\_XON2\_ADDR2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                        |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED  | NONE   | 0h      | Reserved                                                                                                           |
| 7:0   | XON_WORD2 | R/W    | 0h      | Used to store the 8-bit XON2 character in UART modes and ADDR2 address 2 for IrDA modes. Reset Source: mod_g_arstn |

## 14.8.2.4.2.20 UART\_MSR Register

## 14.8.2.4.2.20.1 UART\_MSR Register (Offset = 18h) [reset = 0h]

This register provides information about the current state of the control lines from the modem, data set or peripheral device to the LH. It also indicates when a control input from the modem changes state.

Return to Summary Table

Table 14-15913. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0018h         |
| UART0           | 0280 0018h         |
| UART1           | 0281 0018h         |
| UART2           | 0282 0018h         |
| UART3           | 0283 0018h         |
| UART4           | 0284 0018h         |
| UART5           | 0285 0018h         |
| UART6           | 0286 0018h         |
| WKUP_UART0      | 2B30 0018h         |

## Figure 14-7874. UART\_MSR Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| NCD_STS     | NRI_STS     | NDSR_STS    | NCTS_STS    | DCD_STS     | RI_STS      | DSR_STS     | CTS_STS     |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15914. UART\_MSR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                           |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                                                                       |
| 7     | NCD_STS     | R      | 0h      | This bit is the complement of the DCD* input. In loop-back mode it is equivalent to MCR[3] Reset Source: mod_g_arstn  |
| 6     | NRI_STS     | R      | 0h      | This bit is the complement of the RI* input. In loop-back mode it is equivalent to MCR[2] Reset Source: mod_g_arstn   |
| 5     | NDSR_STS    | R      | 0h      | This bit is the complement of the DSR* input. In loop-back mode, it is equivalent to MCR[0] Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15914. UART\_MSR Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                        |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------|
|     4 | NCTS_STS | R      | 0h      | This bit is the complement of the CTS* input. In loop-back mode it is equivalent to MCR[1] Reset Source: mod_g_arstn               |
|     3 | DCD_STS  | R      | 0h      | Indicates that DCD* input [or MCR[3] in loop back] has changed. Cleared on a read. Reset Source: mod_g_arstn                       |
|     2 | RI_STS   | R      | 0h      | Indicates that RI* input [or MCR[2] in loop back] has changed state from low to high. Cleared on a read. Reset Source: mod_g_arstn |
|     1 | DSR_STS  | R      | 0h      | Reset Source: mod_g_arstn 1 Indicates that DSR* input (or MCR[0] in loop back) has changed state. Cleared on a read                |
|     0 | CTS_STS  | R      | 0h      | Reset Source: mod_g_arstn 1 Indicates that CTS* input (or MCR[1] in loop back) has changed state. Cleared on a read.               |

## 14.8.2.4.2.21 UART\_TCR Register

## 14.8.2.4.2.21.1 UART\_TCR Register (Offset = 18h) [reset = Fh]

Transmission Control Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0018h         |
| UART0           | 0280 0018h         |
| UART1           | 0281 0018h         |
| UART2           | 0282 0018h         |
| UART3           | 0283 0018h         |
| UART4           | 0284 0018h         |
| UART5           | 0285 0018h         |
| UART6           | 0286 0018h         |
| WKUP_UART0      | 2B30 0018h         |

## Table 14-15915. Instance Table

## Figure 14-7875. UART\_TCR Name Register

| 31                 | 30                 | 29                 | 28                 | 27                 | 26                 | 25                 | 24                 |
|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|
| RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| 22                 | 22                 | 22                 | 22                 | 22                 | 22                 | 22                 | 22                 |
| 21                 | 21                 | 21                 | 21                 | 21                 | 21                 | 21                 | 21                 |
| 23 20 15           | 19                 | 18 NONE 0h         | 17                 | 16                 | RESERVED           | 14                 | 13                 |
| 12                 | 12                 | 12                 | 12                 | 12                 | 12                 | 12                 | 12                 |
| 11                 | 11                 | 11                 | 11                 | 11                 | 11                 | 11                 | 11                 |
| 10                 | 10                 | 10                 | 10                 | 10                 | 10                 | 10                 | 10                 |
| 9 7                | 8                  | RESERVED NONE 0h   | 6                  | 5                  | 4                  | 3                  | 2                  |
| 1                  | 1                  | 1                  | 1                  | 1                  | 1                  | 1                  | 1                  |
| 0                  | 0                  | 0                  | 0                  | 0                  | 0                  | 0                  | 0                  |
| RX_FIFO_TRIG_START | RX_FIFO_TRIG_START | RX_FIFO_TRIG_START | RX_FIFO_TRIG_START | RX_FIFO_TRIG_START | RX_FIFO_TRIG_START | RX_FIFO_TRIG_START | RX_FIFO_TRIG_START |
| 0h Fh              |                    |                    |                    |                    |                    |                    |                    |

## Table 14-15916. UART\_TCR Register Field Descriptions

| Bit   | Field              | Type   | Reset   | Description                                                                      |
|-------|--------------------|--------|---------|----------------------------------------------------------------------------------|
| 31:8  | RESERVED           | NONE   | 0h      | Reserved                                                                         |
| 7:4   | RX_FIFO_TRIG_START | R/W    | 0h      | RX FIFO trigger level to RESTORE transmission (0 - 60) Reset Source: mod_g_arstn |
| 3:0   | RX_FIFO_TRIG_HALT  | R/W    | Fh      | RX FIFO trigger level to HALT transmission (0 - 60) Reset Source: mod_g_arstn    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4.2.22 UART\_XOFF1 Register

## 14.8.2.4.2.22.1 UART\_XOFF1 Register (Offset = 18h) [reset = 0h]

XOFF1 Register

Return to Summary Table

## Table 14-15917. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0018h         |
| UART0           | 0280 0018h         |
| UART1           | 0281 0018h         |
| UART2           | 0282 0018h         |
| UART3           | 0283 0018h         |
| UART4           | 0284 0018h         |
| UART5           | 0285 0018h         |
| UART6           | 0286 0018h         |
| WKUP_UART0      | 2B30 0018h         |

## Figure 14-7876. UART\_XOFF1 Name Register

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
| XOFF_WORD1 | XOFF_WORD1 | XOFF_WORD1 | XOFF_WORD1 | XOFF_WORD1 | XOFF_WORD1 | XOFF_WORD1 | XOFF_WORD1 |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15918. UART\_XOFF1 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                              |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------|
| 31:8  | RESERVED   | NONE   | 0h      | Reserved                                                                                 |
| 7:0   | XOFF_WORD1 | R/W    | 0h      | Used to store the 8-bit XOFF1 character in used in UART modes. Reset Source: mod_g_arstn |

## 14.8.2.4.2.23 UART\_SPR Register

## 14.8.2.4.2.23.1 UART\_SPR Register (Offset = 1Ch) [reset = 0h]

This read/write register does not control the module in anyway. It is intended as a scratchpad register to be used by the programmer to hold temporary data.

Return to Summary Table

Table 14-15919. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 001Ch         |
| UART0           | 0280 001Ch         |
| UART1           | 0281 001Ch         |
| UART2           | 0282 001Ch         |
| UART3           | 0283 001Ch         |
| UART4           | 0284 001Ch         |
| UART5           | 0285 001Ch         |
| UART6           | 0286 001Ch         |
| WKUP_UART0      | 2B30 001Ch         |

## Figure 14-7877. UART\_SPR Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| SPR_WORD    | SPR_WORD    | SPR_WORD    | SPR_WORD    | SPR_WORD    | SPR_WORD    | SPR_WORD    | SPR_WORD    |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15920. UART\_SPR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                   |
|-------|-------------|--------|---------|-----------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                               |
| 7:0   | SPR_WORD    | R/W    | 0h      | Scratchpad register Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4.2.24 UART\_TLR Register

## 14.8.2.4.2.24.1 UART\_TLR Register (Offset = 1Ch) [reset = 0h]

Trigger Level Register

Return to Summary Table

## Table 14-15921. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 001Ch         |
| UART0           | 0280 001Ch         |
| UART1           | 0281 001Ch         |
| UART2           | 0282 001Ch         |
| UART3           | 0283 001Ch         |
| UART4           | 0284 001Ch         |
| UART5           | 0285 001Ch         |
| UART6           | 0286 001Ch         |
| WKUP_UART0      | 2B30 001Ch         |

## Figure 14-7878. UART\_TLR Name Register

| 31               | 30               | 29               | 28               | 27               | 26               | 25               | 24               |
|------------------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|
| RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         |
| 22               | 22               | 22               | 22               | 22               | 22               | 22               | 22               |
| 21               | 21               | 21               | 21               | 21               | 21               | 21               | 21               |
| 23 20 15         | 19               | 18 NONE 0h       | 17               | 16               | RESERVED         | 14               | 13               |
| 12               | 12               | 12               | 12               | 12               | 12               | 12               | 12               |
| 11               | 11               | 11               | 11               | 11               | 11               | 11               | 11               |
| 10               | 10               | 10               | 10               | 10               | 10               | 10               | 10               |
| 9 7              | 8                | RESERVED NONE 0h | 6                | 5                | 4                | 3                | 2                |
| 1                | 1                | 1                | 1                | 1                | 1                | 1                | 1                |
| 0                | 0                | 0                | 0                | 0                | 0                | 0                | 0                |
| RX_FIFO_TRIG_DMA | RX_FIFO_TRIG_DMA | RX_FIFO_TRIG_DMA | RX_FIFO_TRIG_DMA | RX_FIFO_TRIG_DMA | RX_FIFO_TRIG_DMA | RX_FIFO_TRIG_DMA | RX_FIFO_TRIG_DMA |
| 0h 0h            |                  |                  |                  |                  |                  |                  |                  |

## Table 14-15922. UART\_TLR Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                           |
|-------|------------------|--------|---------|-------------------------------------------------------|
| 31:8  | RESERVED         | NONE   | 0h      | Reserved                                              |
| 7:4   | RX_FIFO_TRIG_DMA | R/W    | 0h      | Receive FIFO trigger level Reset Source: mod_g_arstn  |
| 3:0   | TX_FIFO_TRIG_DMA | R/W    | 0h      | Transmit FIFO trigger level Reset Source: mod_g_arstn |

## 14.8.2.4.2.25 UART\_XOFF2 Register

## 14.8.2.4.2.25.1 UART\_XOFF2 Register (Offset = 1Ch) [reset = 0h]

XOFF2 Register

Return to Summary Table

## Table 14-15923. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 001Ch         |
| UART0           | 0280 001Ch         |
| UART1           | 0281 001Ch         |
| UART2           | 0282 001Ch         |
| UART3           | 0283 001Ch         |
| UART4           | 0284 001Ch         |
| UART5           | 0285 001Ch         |
| UART6           | 0286 001Ch         |
| WKUP_UART0      | 2B30 001Ch         |

## Figure 14-7879. UART\_XOFF2 Name Register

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
| XOFF_WORD2 | XOFF_WORD2 | XOFF_WORD2 | XOFF_WORD2 | XOFF_WORD2 | XOFF_WORD2 | XOFF_WORD2 | XOFF_WORD2 |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15924. UART\_XOFF2 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                              |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------|
| 31:8  | RESERVED   | NONE   | 0h      | Reserved                                                                                 |
| 7:0   | XOFF_WORD2 | R/W    | 0h      | Used to store the 8-bit XOFF2 character in used in UART modes. Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

## 14.8.2.4.2.26 UART\_MDR1 Register

## 14.8.2.4.2.26.1 UART\_MDR1 Register (Offset = 20h) [reset = 7h]

The mode of operation can be programmed by writing to MDR1[2:0] and therefore the MDR1 must be programmed on start-up after configuration of the configuration registers (DLL, DLH, LCR). The value of MDR1[2:0] must not be changed again during normal operation.

Note: If the module is disabled by setting the MODE\_SELECT field to 111, interrupt requests can still be generated unless disabled through the interrupt enable register (UART\_IER). In this case, UART mode interrupts are visible. Reading the interrupt identification register (UART\_IIR) shows UART mode interrupt flags.

## Return to Summary Table

## Table 14-15925. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0020h         |
| UART0           | 0280 0020h         |
| UART1           | 0281 0020h         |
| UART2           | 0282 0020h         |
| UART3           | 0283 0020h         |
| UART4           | 0284 0020h         |
| UART5           | 0285 0020h         |
| UART6           | 0286 0020h         |
| WKUP_UART0      | 2B30 0020h         |

## Figure 14-7880. UART\_MDR1 Name Register

| 31              | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-----------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24     | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R               | R           | R           | R           | R           | R           | R           | R           |
| 0h              | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23              | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24     | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R               | R           | R           | R           | R           | R           | R           | R           |
| 0h              | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15              | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24     | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R               | R           | R           | R           | R           | R           | R           | R           |
| 0h              | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7               | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| FRAME_END_ MODE | SIP_MODE    | SCT         | SET_TXIR    | IR_SLEEP    |             | MODE_SELECT |             |
| R/W             | R/W         | R/W         | R/W         | R/W         |             | R/W         |             |
| 0h              | 0h          | 0h          | 0h          | 0h          |             | 7h          |             |

## Table 14-15926. UART\_MDR1 Register Field Descriptions

| Bit   | Field          | Type   | Reset   | Description                                                                          |
|-------|----------------|--------|---------|--------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24    | R      | 0h      |                                                                                      |
| 7     | FRAME_END_MODE | R/W    | 0h      | IrDA mode only. Reset Source: mod_g_arstn 0 Frame-length method 1 Set EOT bit method |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15926. UART\_MDR1 Register Field Descriptions (continued)

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                        |
|-------|-------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6     | SIP_MODE    | R/W    | 0h      | MIR/FIR modes only. Reset Source: mod_g_arstn 0 Manual SIP mode: SIP is generated with the control of ACREG[3] 1 Automatic SIP mode: SIP is generated after each transmission.                                                                                                     |
| 5     | SCT         | R/W    | 0h      | Store and control the transmission Reset Source: mod_g_arstn 0 Starts the Infrared transmission as soon as a value is written to THR 1 Starts the Infrared transmission with the control of ACREG[2]. Note: before starting any transmission, there must be no reception on going. |
| 4     | SET_TXIR    | R/W    | 0h      | Used to configure the infrared transceiver. Reset Source: mod_g_arstn 0 No action if MDR2[7]=0. TXIR pin output is forced low if MDR2[7]=1 1 TXIR pin output is forced high (not dependant of MDR2[7] value).                                                                      |
| 3     | IR_SLEEP    | R/W    | 0h      | Reset Source: mod_g_arstn 0 IrDA/CIR sleep mode disabled 1 IrDA/CIR sleep mode enabled                                                                                                                                                                                             |
| 2:0   | MODE_SELECT | R/W    | 7h      | Reset Source: mod_g_arstn 0 UART 16x mode 1 SIR mode 2 UART 16x auto-baud 3 UART 13x mode 4 MIR mode 5 FIR mode 6 CIR mode 7 Disable (default state)                                                                                                                               |

<!-- image -->

## 14.8.2.4.2.27 UART\_MDR2 Register

## 14.8.2.4.2.27.1 UART\_MDR2 Register (Offset = 24h) [reset = 0h]

IR-IrDA and IR-CIR modes only. MDR2[0] describes the status of the interrupt in IIR[5]. The IRTX\_UNDERRUN bit should be read after an IIR[5] TX\_STATUS\_IT interrupt has occurred. The bits [2:1] of this register sets the trigger level for the frame status FIFO (8 entries) and must be programmed before the mode is programmed in MDR1[2:0]. Note: The MDR2[6] gives the flexibility to invert the RX pin inside the UART module to ensure that the protocol at the input of the transceiver module has the same polarity at module level. By default, the RX pin is inverted because most of transceiver invert the IR receive pin.

## Return to Summary Table

Table 14-15927. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0024h         |
| UART0           | 0280 0024h         |
| UART1           | 0281 0024h         |
| UART2           | 0282 0024h         |
| UART3           | 0283 0024h         |
| UART4           | 0284 0024h         |
| UART5           | 0285 0024h         |
| UART6           | 0286 0024h         |
| WKUP_UART0      | 2B30 0024h         |

## Figure 14-7881. UART\_MDR2 Name Register

| 31           | 30          | 29             | 28             | 27          | 26            | 25            | 24             |
|--------------|-------------|----------------|----------------|-------------|---------------|---------------|----------------|
| RESERVED_24  | RESERVED_24 | RESERVED_24    | RESERVED_24    | RESERVED_24 | RESERVED_24   | RESERVED_24   | RESERVED_24    |
| R            | R           | R              | R              | R           | R             | R             | R              |
| 0h           | 0h          | 0h             | 0h             | 0h          | 0h            | 0h            | 0h             |
| 23           | 22          | 21             | 20             | 19          | 18            | 17            | 16             |
| RESERVED_24  | RESERVED_24 | RESERVED_24    | RESERVED_24    | RESERVED_24 | RESERVED_24   | RESERVED_24   | RESERVED_24    |
| R            | R           | R              | R              | R           | R             | R             | R              |
| 0h           | 0h          | 0h             | 0h             | 0h          | 0h            | 0h            | 0h             |
| 15           | 14          | 13             | 12             | 11          | 10            | 9             | 8              |
| RESERVED_24  | RESERVED_24 | RESERVED_24    | RESERVED_24    | RESERVED_24 | RESERVED_24   | RESERVED_24   | RESERVED_24    |
| R            | R           | R              | R              | R           | R             | R             | R              |
| 0h           | 0h          | 0h             | 0h             | 0h          | 0h            | 0h            | 0h             |
| 7            | 6           | 5              | 4              | 3           | 2             | 1             | 0              |
| SET_TXIR_ALT | IRRXINVERT  | CIR_PULSE_MODE | CIR_PULSE_MODE | UART_PULSE  | STS_FIFO_TRIG | STS_FIFO_TRIG | IRTX_UNDERR UN |
| R/W          | R/W         | R/W            | R/W            | R/W         | R/W           | R/W           | R              |
| 0h           | 0h          | 0h             | 0h             | 0h          | 0h            | 0h            | 0h             |

## Table 14-15928. UART\_MDR2 Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                   |
|-------|--------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24  | R      | 0h      |                                                                                                                               |
| 7     | SET_TXIR_ALT | R/W    | 0h      | Provide alternate functionnality for MDR1[4] [SET_TXIR] Reset Source: mod_g_arstn 0 Normal mode 1 Alternate mode for SET_TXIR |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15928. UART\_MDR2 Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                            |
|-------|----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6     | IRRXINVERT     | R/W    | 0h      | Only for IR mode [IRDA & CIR]Invert RX pin inside the module before the voting or sampling system logic of the infra red block. This will not affect the RX path in UART Modem modes. Reset Source: mod_g_arstn 0 inversion is performed 1 No inversion is performed                                                                                                                   |
| 5:4   | CIR_PULSE_MODE | R/W    | 0h      | CIR Pulse modulation definition. It defines high level of the pulse width associated with a digit: Reset Source: mod_g_arstn 0 Pulse width of 3 from 12 cycles 1 Pulse width of 4 from 12 cycles 2 Pulse width of 5 from 12 cycles 3 Pulse width of 6 from 12 cycles                                                                                                                   |
| 3     | UART_PULSE     | R/W    | 0h      | UART mode only. Used to allow pulse shaping in UART mode. Reset Source: mod_g_arstn 0 normal UART mode 1 UART mode with a pulse shaping                                                                                                                                                                                                                                                |
| 2:1   | STS_FIFO_TRIG  | R/W    | 0h      | Only for IR-IRDA mode. Frame Status FIFO Threshold select: Reset Source: mod_g_arstn 0 1 entry 1 4 entries 2 7 entries 3 8 entries                                                                                                                                                                                                                                                     |
| 0     | IRTX_UNDERRUN  | R      | 0h      | IRDA Transmission status interrupt.When the IIR[5] interrupt occurs, the meaning of the interrupt is : Reset Source: mod_g_arstn 0 the last bit of the frame has been transmitted successfully without error. 1 an underrun has occurred. The last bit of the frame has been transmitted but with an underrun error present. The bit is reset to '0' when the RESUME register is read. |

<!-- image -->

## 14.8.2.4.2.28 UART\_SFLSR Register

## 14.8.2.4.2.28.1 UART\_SFLSR Register (Offset = 28h) [reset = 0h]

IrDA modes only. Reading this register effectively reads frame status information from the status FIFO (this register doesn't physically exist). Reading this register will increment the status FIFO read pointer (SFREGL and SFREGH must be read first).

Return to Summary Table

Table 14-15929. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0028h         |
| UART0           | 0280 0028h         |
| UART1           | 0281 0028h         |
| UART2           | 0282 0028h         |
| UART3           | 0283 0028h         |
| UART4           | 0284 0028h         |
| UART5           | 0285 0028h         |
| UART6           | 0286 0028h         |
| WKUP_UART0      | 2B30 0028h         |

## Figure 14-7882. UART\_SFLSR Name Register

| 31          | 30          | 29          | 28          | 27                    | 26            | 25          | 24          |
|-------------|-------------|-------------|-------------|-----------------------|---------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24           | RESERVED_24   | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R                     | R             | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h                    | 0h            | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19                    | 18            | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24           | RESERVED_24   | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R                     | R             | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h                    | 0h            | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11                    | 10            | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24           | RESERVED_24   | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R                     | R             | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h                    | 0h            | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3                     | 2             | 1           | 0           |
|             | RESERVED5   |             | OE_ERROR    | FRAME_TOO_ LONG_ERROR | ABORT_DETE CT | CRC_ERROR   | RESERVED0   |
|             | R           |             | R           | R                     | R             | R           | R           |
|             | 0h          |             | 0h          | 0h                    | 0h            | 0h          | 0h          |

## Table 14-15930. UART\_SFLSR Register Field Descriptions

| Bit   | Field                 | Type   | Reset   | Description                                                                                     |
|-------|-----------------------|--------|---------|-------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24           | R      | 0h      |                                                                                                 |
| 7:5   | RESERVED5             | R      | 0h      |                                                                                                 |
| 4     | OE_ERROR              | R      | 0h      | Reset Source: mod_g_arstn 1 Overrun error in RX FIFO when frame at top of RX FIFO was received. |
| 3     | FRAME_TOO_LONG_ER ROR | R      | 0h      | Reset Source: mod_g_arstn 1 Frame-length too long error in frame at top of RX FIFO.             |

<!-- image -->

## Table 14-15930. UART\_SFLSR Register Field Descriptions (continued)

|   Bit | Field        | Type   | Reset   | Description                                                                                                           |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------|
|     2 | ABORT_DETECT | R      | 0h      | Reset Source: mod_g_arstn 1 Abort pattern detected in frame at top of RX FIFO                                         |
|     1 | CRC_ERROR    | R      | 0h      | Reset Source: mod_g_arstn 1 CRC error in frame at top of RX FIFO. top of RX FIFO = Next frame to be read from RX FIFO |
|     0 | RESERVED0    | R      | 0h      |                                                                                                                       |

<!-- image -->

## 14.8.2.4.2.29 UART\_TXFLL Register

## 14.8.2.4.2.29.1 UART\_TXFLL Register (Offset = 28h) [reset = 0h]

IrDA modes only. The registers TXFLL and TXFLH hold the 13-bit transmit frame length (expressed in bytes). TXFLL holds the least significant bits and TXFLH holds the most significant bits. The frame length value is used if the frame length method of frame closing is used.

Return to Summary Table

Table 14-15931. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0028h         |
| UART0           | 0280 0028h         |
| UART1           | 0281 0028h         |
| UART2           | 0282 0028h         |
| UART3           | 0283 0028h         |
| UART4           | 0284 0028h         |
| UART5           | 0285 0028h         |
| UART6           | 0286 0028h         |
| WKUP_UART0      | 2B30 0028h         |

## Figure 14-7883. UART\_TXFLL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| TXFLL       | TXFLL       | TXFLL       | TXFLL       | TXFLL       | TXFLL       | TXFLL       | TXFLL       |
| W           | W           | W           | W           | W           | W           | W           | W           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15932. UART\_TXFLL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                             |
|-------|-------------|--------|---------|-------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                         |
| 7:0   | TXFLL       | W      | 0h      | LSB register used to specify the frame length Reset Source: mod_g_arstn |

## 14.8.2.4.2.30 UART\_RESUME Register

## 14.8.2.4.2.30.1 UART\_RESUME Register (Offset = 2Ch) [reset = 0h]

IR-IrDA and IR-CIR modes only. This register is used to clear internal flags, which halt transmission/reception when an underrun/overrun error occurs. Reading this register resumes the halted operation. This register does not physically exist and reads always as 0x00.

## Return to Summary Table

Table 14-15933. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 002Ch         |
| UART0           | 0280 002Ch         |
| UART1           | 0281 002Ch         |
| UART2           | 0282 002Ch         |
| UART3           | 0283 002Ch         |
| UART4           | 0284 002Ch         |
| UART5           | 0285 002Ch         |
| UART6           | 0286 002Ch         |
| WKUP_UART0      | 2B30 002Ch         |

## Figure 14-7884. UART\_RESUME Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESUME      | RESUME      | RESUME      | RESUME      | RESUME      | RESUME      | RESUME      | RESUME      |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15934. UART\_RESUME Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                  |
|-------|-------------|--------|---------|--------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                              |
| 7:0   | RESUME      | R      | 0h      | Dummy read to restart the TX or RX Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

## 14.8.2.4.2.31 UART\_TXFLH Register

## 14.8.2.4.2.31.1 UART\_TXFLH Register (Offset = 2Ch) [reset = 0h]

IrDA modes only. The registers TXFLL and TXFLH hold the 13-bit transmit frame length (expressed in bytes). TXFLL holds the least significant bits and TXFLH holds the most significant bits. The frame length value is used if the frame length method of frame closing is used.

Return to Summary Table

Table 14-15935. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 002Ch         |
| UART0           | 0280 002Ch         |
| UART1           | 0281 002Ch         |
| UART2           | 0282 002Ch         |
| UART3           | 0283 002Ch         |
| UART4           | 0284 002Ch         |
| UART5           | 0285 002Ch         |
| UART6           | 0286 002Ch         |
| WKUP_UART0      | 2B30 002Ch         |

## Figure 14-7885. UART\_TXFLH Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
|             | RESERVED    |             |             |             | TXFLH       |             |             |
|             | R           |             |             |             | W           |             |             |
|             | 0h          |             |             |             | 0h          |             |             |

## Table 14-15936. UART\_TXFLH Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                             |
|-------|-------------|--------|---------|-------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                         |
| 7:5   | RESERVED    | R      | 0h      |                                                                         |
| 4:0   | TXFLH       | W      | 0h      | MSB register used to specify the frame length Reset Source: mod_g_arstn |

## 14.8.2.4.2.32 UART\_RXFLL Register

## 14.8.2.4.2.32.1 UART\_RXFLL Register (Offset = 30h) [reset = 0h]

IrDA modes only. The registers RXFLL and RXFLH hold the 12-bit receive maximum frame length. RXFLL holds the least significant bits and RXFLH holds the most significant bits. If the intended maximum receive frame length is n bytes, then program RXFLL and RXFLH to be n + 3 in SIR or MIR modes and n + 6 in FIR mode (+3 and +6 are due to frame format with CRC and stop flag; there are two bytes associated with the FIR stop flag).

## Return to Summary Table

Table 14-15937. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0030h         |
| UART0           | 0280 0030h         |
| UART1           | 0281 0030h         |
| UART2           | 0282 0030h         |
| UART3           | 0283 0030h         |
| UART4           | 0284 0030h         |
| UART5           | 0285 0030h         |
| UART6           | 0286 0030h         |
| WKUP_UART0      | 2B30 0030h         |

## Figure 14-7886. UART\_RXFLL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RXFLL       | RXFLL       | RXFLL       | RXFLL       | RXFLL       | RXFLL       | RXFLL       | RXFLL       |
| W           | W           | W           | W           | W           | W           | W           | W           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15938. UART\_RXFLL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                          |
|-------|-------------|--------|---------|--------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                                      |
| 7:0   | RXFLL       | W      | 0h      | LSB register used to specify the frame length in reception Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

## 14.8.2.4.2.33 UART\_SFREGL Register

## 14.8.2.4.2.33.1 UART\_SFREGL Register (Offset = 30h) [reset = 0h]

IrDA modes only. The frame lengths of received frames are written into the status FIFO. This information can be read by reading the SFREGL and SFREGH registers (i.e. these registers do not physically exist). The least significant bits are read from SFREGL and the most significant bits are read from SFREGH. Reading these registers does not alter the status FIFO read pointer. These registers should be read before the pointer is incremented by reading the SFLSR.

## Return to Summary Table

Table 14-15939. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0030h         |
| UART0           | 0280 0030h         |
| UART1           | 0281 0030h         |
| UART2           | 0282 0030h         |
| UART3           | 0283 0030h         |
| UART4           | 0284 0030h         |
| UART5           | 0285 0030h         |
| UART6           | 0286 0030h         |
| WKUP_UART0      | 2B30 0030h         |

## Figure 14-7887. UART\_SFREGL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| SFREGL      | SFREGL      | SFREGL      | SFREGL      | SFREGL      | SFREGL      | SFREGL      | SFREGL      |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15940. UART\_SFREGL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                            |
|-------|-------------|--------|---------|--------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                        |
| 7:0   | SFREGL      | R      | 0h      | LSB part of the frame length Reset Source: mod_g_arstn |

## 14.8.2.4.2.34 UART\_RXFLH Register

## 14.8.2.4.2.34.1 UART\_RXFLH Register (Offset = 34h) [reset = 0h]

IrDA modes only. The registers RXFLL and RXFLH hold the 12-bit receive maximum frame length. RXFLL holds the least significant bits and RXFLH holds the most significant bits. If the intended maximum receive frame length is n bytes, then program RXFLL and RXFLH to be n + 3 in SIR or MIR modes and n + 6 in FIR mode (+3 and +6 are due to frame format with CRC and stop flag; there are two bytes associated with the FIR stop flag).

## Return to Summary Table

Table 14-15941. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0034h         |
| UART0           | 0280 0034h         |
| UART1           | 0281 0034h         |
| UART2           | 0282 0034h         |
| UART3           | 0283 0034h         |
| UART4           | 0284 0034h         |
| UART5           | 0285 0034h         |
| UART6           | 0286 0034h         |
| WKUP_UART0      | 2B30 0034h         |

## Figure 14-7888. UART\_RXFLH Name Register

| 31          | 30          | 29               | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|------------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24      | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| 22          | 22          | 22               | 22          | 22          | 22          | 22          | 22          |
| 21          | 21          | 21               | 21          | 21          | 21          | 21          | 21          |
| 23 20 15    | 19          | 18 R 0h          | 17          | 16          | RESERVED_24 | 14          | 13          |
| 12          | 12          | 12               | 12          | 12          | 12          | 12          | 12          |
| 11          | 11          | 11               | 11          | 11          | 11          | 11          | 11          |
| 10          | 10          | 10               | 10          | 10          | 10          | 10          | 10          |
| 9 7         | 8           | RESERVED_24 R 0h | 6           | 5           | 4           | 3           | 2           |
| 1           | 1           | 1                | 1           | 1           | 1           | 1           | 1           |
| 0           | 0           | 0                | 0           | 0           | 0           | 0           | 0           |
| RESERVED    | RESERVED    | RESERVED         | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| 0h 0h       |             |                  |             |             |             |             |             |

## Table 14-15942. UART\_RXFLH Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                          |
|-------|-------------|--------|---------|--------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                                      |
| 7:4   | RESERVED    | R      | 0h      |                                                                                      |
| 3:0   | RXFLH       | W      | 0h      | MSB register used to specify the frame length in reception Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

## 14.8.2.4.2.35 UART\_SFREGH Register

## 14.8.2.4.2.35.1 UART\_SFREGH Register (Offset = 34h) [reset = 0h]

IrDA modes only. The frame lengths of received frames are written into the status FIFO. This information can be read by reading the SFREGL and SFREGH registers (i.e. these registers do not physically exist). The least significant bits are read from SFREGL and the most significant bits are read from SFREGH. Reading these registers does not alter the status FIFO read pointer. These registers should be read before the pointer is incremented by reading the SFLSR.

## Return to Summary Table

Table 14-15943. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0034h         |
| UART0           | 0280 0034h         |
| UART1           | 0281 0034h         |
| UART2           | 0282 0034h         |
| UART3           | 0283 0034h         |
| UART4           | 0284 0034h         |
| UART5           | 0285 0034h         |
| UART6           | 0286 0034h         |
| WKUP_UART0      | 2B30 0034h         |

## Figure 14-7889. UART\_SFREGH Name Register

| 31          | 30          | 29               | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|------------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24      | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| 22          | 22          | 22               | 22          | 22          | 22          | 22          | 22          |
| 21          | 21          | 21               | 21          | 21          | 21          | 21          | 21          |
| 23 20 15    | 19          | 18 R 0h          | 17          | 16          | RESERVED_24 | 14          | 13          |
| 12          | 12          | 12               | 12          | 12          | 12          | 12          | 12          |
| 11          | 11          | 11               | 11          | 11          | 11          | 11          | 11          |
| 10          | 10          | 10               | 10          | 10          | 10          | 10          | 10          |
| 9 7         | 8           | RESERVED_24 R 0h | 6           | 5           | 4           | 3           | 2           |
| 1           | 1           | 1                | 1           | 1           | 1           | 1           | 1           |
| 0           | 0           | 0                | 0           | 0           | 0           | 0           | 0           |
| RESERVED    | RESERVED    | RESERVED         | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| 0h 0h       |             |                  |             |             |             |             |             |

## Table 14-15944. UART\_SFREGH Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                            |
|-------|-------------|--------|---------|--------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                        |
| 7:4   | RESERVED    | R      | 0h      |                                                        |
| 3:0   | SFREGH      | R      | 0h      | MSB part of the frame length Reset Source: mod_g_arstn |

## 14.8.2.4.2.36 UART\_BLR Register

## 14.8.2.4.2.36.1 UART\_BLR Register (Offset = 38h) [reset = 40h]

IrDA modes only. Note that BLR[6] is used to select whether 0xC0 or 0xFF start patterns are to be used, when multiple start flags are required in SIR Mode. If only one start flag is required, this will always be 0xC0. If n start flags are required, then either (n-1) 0xC0 or (n-1) 0xFF flags are sent, followed by a single 0xC0 flag (immediately preceding the first data byte).

## Return to Summary Table

Table 14-15945. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0038h         |
| UART0           | 0280 0038h         |
| UART1           | 0281 0038h         |
| UART2           | 0282 0038h         |
| UART3           | 0283 0038h         |
| UART4           | 0284 0038h         |
| UART5           | 0285 0038h         |
| UART6           | 0286 0038h         |
| WKUP_UART0      | 2B30 0038h         |

## Figure 14-7890. UART\_BLR Name Register

| 31              | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-----------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24     | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R               | R           | R           | R           | R           | R           | R           | R           |
| 0h              | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23              | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24     | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R               | R           | R           | R           | R           | R           | R           | R           |
| 0h              | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15              | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24     | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R               | R           | R           | R           | R           | R           | R           | R           |
| 0h              | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7               | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| STS_FIFO_RE SET | XBOF_TYPE   |             |             |             | RESERVED    |             |             |
| R/W1TS          | R/W         |             |             |             | R           |             |             |
| 0h              | 1h          |             |             |             | 0h          |             |             |

## Table 14-15946. UART\_BLR Register Field Descriptions

| Bit   | Field          | Type   | Reset   | Description                                                            |
|-------|----------------|--------|---------|------------------------------------------------------------------------|
| 31:8  | RESERVED_24    | R      | 0h      |                                                                        |
| 7     | STS_FIFO_RESET | R/W1TS | 0h      | Status FIFO reset. This bit is self-clearing Reset Source: mod_g_arstn |
| 6     | XBOF_TYPE      | R/W    | 1h      | SIR xBOF select. Reset Source: mod_g_arstn 0 0xFF 1 0xC0               |

<!-- image -->

<!-- image -->

## Table 14-15946. UART\_BLR Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 5:0   | RESERVED | R      | 0h      |               |

## 14.8.2.4.2.37 UART\_UASR Register

## 14.8.2.4.2.37.1 UART\_UASR Register (Offset = 38h) [reset = 0h]

UART Autobauding Status Register

Return to Summary Table

Table 14-15947. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0038h         |
| UART0           | 0280 0038h         |
| UART1           | 0281 0038h         |
| UART2           | 0282 0038h         |
| UART3           | 0283 0038h         |
| UART4           | 0284 0038h         |
| UART5           | 0285 0038h         |
| UART6           | 0286 0038h         |
| WKUP_UART0      | 2B30 0038h         |

## Figure 14-7891. UART\_UASR Name Register

| 31          | 30          | 29          | 28       | 27       | 26       | 25       | 24       |
|-------------|-------------|-------------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED    | RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE        | NONE        | NONE        | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h          | 0h          | 0h          | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23          | 22          | 21          | 20       | 19       | 18       | 17       | 16       |
| RESERVED    | RESERVED    | RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE        | NONE        | NONE        | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h          | 0h          | 0h          | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15          | 14          | 13          | 12       | 11       | 10       | 9        | 8        |
| RESERVED    | RESERVED    | RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE        | NONE        | NONE        | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h          | 0h          | 0h          | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7           | 6           | 5           | 4        | 3        | 2        | 1        | 0        |
| PARITY_TYPE | PARITY_TYPE | BIT_BY_CHAR |          |          | SPEED    |          |          |
| R           | R           | R           |          |          | R        |          |          |
| 0h          | 0h          | 0h          |          |          | 0h       |          |          |

## Table 14-15948. UART\_UASR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                   |
|-------|-------------|--------|---------|---------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED    | NONE   | 0h      | Reserved                                                                                                      |
| 7:6   | PARITY_TYPE | R      | 0h      | 00 => No Parity identified. 01 => Parity space. 10 => Even Parity. 11 => Odd Parity Reset Source: mod_g_arstn |
| 5     | BIT_BY_CHAR | R      | 0h      | 0 => 7 bits character identified. 1 => 8 bits character identified Reset Source: mod_g_arstn                  |

<!-- image -->

<!-- image -->

## Table 14-15948. UART\_UASR Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                          |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4:0   | SPEED   | R      | 0h      | Used to report the speed identified. 00000 => No speed identified. 00001 => 115200 bauds. 00010 => 57600 bauds. 00011 => 38400 bauds. 00100 => 28800 bauds. 00101 => 19200 bauds. 00110 => 14400 bauds. 00111 => 9600 bauds. 01000 => 4800 bauds. 01001 => 2400 bauds. 01010 => 1200 bauds Reset Source: mod_g_arstn |

## 14.8.2.4.2.38 UART\_ACREG Register

## 14.8.2.4.2.38.1 UART\_ACREG Register (Offset = 3Ch) [reset = 0h]

IR-IrDA and IR-CIR modes only.

Return to Summary Table

Table 14-15949. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 003Ch         |
| UART0           | 0280 003Ch         |
| UART1           | 0281 003Ch         |
| UART2           | 0282 003Ch         |
| UART3           | 0283 003Ch         |
| UART4           | 0284 003Ch         |
| UART5           | 0285 003Ch         |
| UART6           | 0286 003Ch         |
| WKUP_UART0      | 2B30 003Ch         |

## Figure 14-7892. UART\_ACREG Name Register

| 31          | 30          | 29          | 28               | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|------------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24      | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R                | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h               | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20               | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24      | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R                | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h               | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12               | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24      | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R                | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h               | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4                | 3           | 2           | 1           | 0           |
| PULSE_TYPE  | SD_MOD      | DIS_IR_RX   | DIS_TX_UNDE RRUN | SEND_SIP    | SCTX_EN     | ABORT_EN    | EOT_EN      |
| R/W         | R/W         | R/W         | R/W              | R/W1TS      | R/W1TS      | R/W         | R/W1TS      |
| 0h          | 0h          | 0h          | 0h               | 0h          | 0h          | 0h          | 0h          |

## Table 14-15950. UART\_ACREG Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                       |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                                                                                                                                   |
| 7     | PULSE_TYPE  | R/W    | 0h      | SIR pulse width select: Reset Source: mod_g_arstn 0 3/16 of baud-rate pulse width 1 1.6us                                                                                         |
| 6     | SD_MOD      | R/W    | 0h      | Primary output used to configure transceivers. Connected to the SD/ MODE input pin of IrDA transceivers. Reset Source: mod_g_arstn 0 SD pin is set to high 1 SD pin is set to low |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15950. UART\_ACREG Register Field Descriptions (continued)

|   Bit | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|-----------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     5 | DIS_IR_RX       | R/W    | 0h      | Reset Source: mod_g_arstn 0 Normal operation (RX input automatically disabled during transmit but enabled outside of transmit operation). 1 Disables RX input (permanent state - independent of transmit).                                                                                                                                                                                                                            |
|     4 | DIS_TX_UNDERRUN | R/W    | 0h      | It is recommended to disable TX FIFO underrun capability by masking corresponding underrun interrupt. When disabling underrun by setting ACREG[4]=1, garbage data is sent over TX line. Reset Source: mod_g_arstn 0 Long stop bits cannot be transmitted, TX underrun is enabled 1 Long stop bits can be transmitted, TX underrun is disabled                                                                                         |
|     3 | SEND_SIP        | R/W1TS | 0h      | MIR/FIR Modes only.Send Serial Infrared Interaction Pulse [SIP] If this bit is set during a MIR/FIR transmission, the SIP will be send at the end of it.This bit automatically gets cleared at the end of the SIP transmission. Reset Source: mod_g_arstn 0 No action 1 Send SIP pulse.                                                                                                                                               |
|     2 | SCTX_EN         | R/W1TS | 0h      | Store and controlled TX start. When MDR1[5] = 1 and the LH writes 1 to this bit the TX state machine starts frame transmission. This bit is self-clearing.                                                                                                                                                                                                                                                                            |
|     1 | ABORT_EN        | R/W    | 0h      | Reset Source: mod_g_arstn Frame Abort. The LH can intentionally abort transmission of a frame by Writing 1 to this bit. Neither the end flag nor the CRC bits are appended to the frame. If transmit FIFO is not empty and MDR1[5]=1, UART IrDA will start a new transfer with data of previous frame as soon as abort frame has been sent. Therefore, TX FIFO must be reset before sending an abort frame. Reset Source: mod_g_arstn |
|     0 | EOT_EN          | R/W1TS | 0h      | EOT [end of transmission] bit. The LH writes 1 to this bit just before it writes the last byte to the TX FIFO in set-EOT bit frame closing method. This bit automatically gets cleared when the LH writes to the THR [TX FIFO]. Reset Source: mod_g_arstn                                                                                                                                                                             |

## 14.8.2.4.2.39 UART\_SCR Register

## 14.8.2.4.2.39.1 UART\_SCR Register (Offset = 40h) [reset = 0h]

Note: Bit 4 enables the wake-up interrupt, but this interrupt is not mapped into the IIR register. Therefore, when an interrupt occurs and there is no interrupt pending in the IIR register, the SSR[1] bit must be checked. To clear the wake-up interrupt, bit SCR[4] must be reset to 0.

Return to Summary Table

Table 14-15951. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0040h         |
| UART0           | 0280 0040h         |
| UART1           | 0281 0040h         |
| UART2           | 0282 0040h         |
| UART3           | 0283 0040h         |
| UART4           | 0284 0040h         |
| UART5           | 0285 0040h         |
| UART6           | 0286 0040h         |
| WKUP_UART0      | 2B30 0040h         |

## Figure 14-7893. UART\_SCR Name Register

| 31              | 30              | 29          | 28                          | 27               | 26          | 25          | 24            |
|-----------------|-----------------|-------------|-----------------------------|------------------|-------------|-------------|---------------|
| RESERVED_24     | RESERVED_24     | RESERVED_24 | RESERVED_24                 | RESERVED_24      | RESERVED_24 | RESERVED_24 | RESERVED_24   |
| R               | R               | R           | R                           | R                | R           | R           | R             |
| 0h              | 0h              | 0h          | 0h                          | 0h               | 0h          | 0h          | 0h            |
| 23              | 22              | 21          | 20                          | 19               | 18          | 17          | 16            |
| RESERVED_24     | RESERVED_24     | RESERVED_24 | RESERVED_24                 | RESERVED_24      | RESERVED_24 | RESERVED_24 | RESERVED_24   |
| R               | R               | R           | R                           | R                | R           | R           | R             |
| 0h              | 0h              | 0h          | 0h                          | 0h               | 0h          | 0h          | 0h            |
| 15              | 14              | 13          | 12                          | 11               | 10          | 9           | 8             |
| RESERVED_24     | RESERVED_24     | RESERVED_24 | RESERVED_24                 | RESERVED_24      | RESERVED_24 | RESERVED_24 | RESERVED_24   |
| R               | R               | R           | R                           | R                | R           | R           | R             |
| 0h              | 0h              | 0h          | 0h                          | 0h               | 0h          | 0h          | 0h            |
| 7               | 6               | 5           | 4                           | 3                | 2           | 1           | 0             |
| RX_TRIG_GRA NU1 | TX_TRIG_GRA NU1 | DSR_IT      | RX_CTS_DSR_ WAKE_UP_EN ABLE | TX_EMPTY_CT L_IT | DMA_MODE_2  | DMA_MODE_2  | DMA_MODE_C TL |
| R/W             | R/W             | R/W         | R/W                         | R/W              | R/W         | R/W         | R/W           |
| 0h              | 0h              | 0h          | 0h                          | 0h               | 0h          | 0h          | 0h            |

## Table 14-15952. UART\_SCR Register Field Descriptions

| Bit   | Field          | Type   | Reset   | Description                                                                                                                          |
|-------|----------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24    | R      | 0h      |                                                                                                                                      |
| 7     | RX_TRIG_GRANU1 | R/W    | 0h      | Reset Source: mod_g_arstn 0 DISABLES THE GRANULARITY OF 1 FOR TRIGGER RX LEVEL. 1 ENABLES THE GRANULARITY OF 1 FOR TRIGGER RX LEVEL. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15952. UART\_SCR Register Field Descriptions (continued)

| Bit   | Field                      | Type   | Reset   | Description                                                                                                                                                                                                                                |
|-------|----------------------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6     | TX_TRIG_GRANU1             | R/W    | 0h      | Reset Source: mod_g_arstn 0 DISABLES THE GRANULARITY OF 1 FOR TRIGGER TX LEVEL. 1 Enables the granularity of 1 for trigger TX level.                                                                                                       |
| 5     | DSR_IT                     | R/W    | 0h      | Reset Source: mod_g_arstn 0 DISABLES DSR* INTERRUPT. 1 ENABLES DSR* INTERRUPT.                                                                                                                                                             |
| 4     | RX_CTS_DSR_WAKE_U P_ENABLE | R/W    | 0h      | Reset Source: mod_g_arstn 0 DISABLES THE WAKE UP INTERRUPT AND CLEARS SSR[1]. 1 Waits for a falling edge of pins RX, CTS* or DSR* to generate an interrupt                                                                                 |
| 3     | TX_EMPTY_CTL_IT            | R/W    | 0h      | Reset Source: mod_g_arstn 0 Normal mode for THR interrupt (See UART mode interrupts table). 1 THE THR INTERRUPT IS GENERATED WHEN TX FIFO AND TX SHIFT REGISTER ARE EMPTY.                                                                 |
| 2:1   | DMA_MODE_2                 | R/W    | 0h      | Used to specify the DMA mode valid if SCR[0] = 1 Reset Source: mod_g_arstn 0 DMA mode 0 (no DMA) 1 DMA mode 1 (UART_nDMA_REQ[0] in TX, UART_nDMA_REQ[1] in RX) 2 DMA mode 2 (UART_nDMA_REQ[0] in RX) 3 DMA mode 3 (UART_nDMA_REQ[0] in TX) |
| 0     | DMA_MODE_CTL               | R/W    | 0h      | Reset Source: mod_g_arstn 0 The DMA_MODE is set with FCR[3] 1 The DMA_MODE is set with SCR[2:1]                                                                                                                                            |

## 14.8.2.4.2.40 UART\_SSR Register

## 14.8.2.4.2.40.1 UART\_SSR Register (Offset = 44h) [reset = 4h]

Note: Bit 1 is reset only when SCR[4] is reset to 0.

Return to Summary Table

Table 14-15953. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0044h         |
| UART0           | 0280 0044h         |
| UART1           | 0281 0044h         |
| UART2           | 0282 0044h         |
| UART3           | 0283 0044h         |
| UART4           | 0284 0044h         |
| UART5           | 0285 0044h         |
| UART6           | 0286 0044h         |
| WKUP_UART0      | 2B30 0044h         |

## Figure 14-7894. UART\_SSR Name Register

| 31          | 30          | 29          | 28          | 27          | 26               | 25                       | 24           |
|-------------|-------------|-------------|-------------|-------------|------------------|--------------------------|--------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24      | RESERVED_24              | RESERVED_24  |
| R           | R           | R           | R           | R           | R                | R                        | R            |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h               | 0h                       | 0h           |
| 23          | 22          | 21          | 20          | 19          | 18               | 17                       | 16           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24      | RESERVED_24              | RESERVED_24  |
| R           | R           | R           | R           | R           | R                | R                        | R            |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h               | 0h                       | 0h           |
| 15          | 14          | 13          | 12          | 11          | 10               | 9                        | 8            |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24      | RESERVED_24              | RESERVED_24  |
| R           | R           | R           | R           | R           | R                | R                        | R            |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h               | 0h                       | 0h           |
| 7           | 6           | 5           | 4           | 3           | 2                | 1                        | 0            |
|             |             | RESERVED    |             |             | DMA_COUNTE R_RST | RX_CTS_DSR_ WAKE_UP_ST S | TX_FIFO_FULL |
|             |             | R           |             |             | R/W              | R                        | R            |
|             |             | 0h          |             |             | 1h               | 0h                       | 0h           |

## Table 14-15954. UART\_SSR Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                                   |
|-------|-----------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24     | R      | 0h      |                                                                                                                                                                                                               |
| 7:3   | RESERVED        | R      | 0h      |                                                                                                                                                                                                               |
| 2     | DMA_COUNTER_RST | R/W    | 1h      | Reset Source: mod_g_arstn 0 The DMA counter will not be reset if the corresponding FIFO is reset (via FCR[1] or FCR[2]) 1 The DMA counter will be reset if corresponding FIFO is reset (via FCR[1] or FCR[2]) |

<!-- image -->

<!-- image -->

## Table 14-15954. UART\_SSR Register Field Descriptions (continued)

|   Bit | Field                   | Type   | Reset   | Description                                                                                                          |
|-------|-------------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------|
|     1 | RX_CTS_DSR_WAKE_U P_STS | R      | 0h      | Reset Source: mod_g_arstn 0 No falling edge event on RX, CTS* and DSR* 1 A falling edge occurred on RX, CTS* or DSR* |
|     0 | TX_FIFO_FULL            | R      | 0h      | Reset Source: mod_g_arstn 0 TX FIFO is not full 1 TX FIFO is full.                                                   |

## 14.8.2.4.2.41 UART\_EBLR Register

## 14.8.2.4.2.41.1 UART\_EBLR Register (Offset = 48h) [reset = 0h]

IR-IrDA and IR-CIR modes only.

In IR-IrDA SIR operation, this register specifies the number of BOF + xBOFs to transmit. Value set into this register must take into account the BOF character, therefore to only sent one BOF with no XBOF this register must be set to 1. To send one BOF with N XBOF this register must be set to N+1. Furthermore, the value 0 will send 1 BOF plus 255 XBOF.

In IR-IrDA MIR mode, this register specifies the number of additional start flags (MIR protocol mandates a minimum of 2 start flags).

In IR-CIR mode, this register specifies the number of consecutive zeros to be received before generating the RX\_STOP interrupt (IIR[2]). All the received zeros are stored in the RX FIFO. When the register is set to 0, this feature is de-activated and always in reception state which can be disabled by setting the UART\_ACREG[5] to 1. Note: If the RX\_STOP interrupt occurs before a byte boundary, the remaining bits of the last byte are filled with 0s and passed into the RX FIFO.

## Return to Summary Table

Table 14-15955. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0048h         |
| UART0           | 0280 0048h         |
| UART1           | 0281 0048h         |
| UART2           | 0282 0048h         |
| UART3           | 0283 0048h         |
| UART4           | 0284 0048h         |
| UART5           | 0285 0048h         |
| UART6           | 0286 0048h         |
| WKUP_UART0      | 2B30 0048h         |

## Figure 14-7895. UART\_EBLR Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| EBLR        | EBLR        | EBLR        | EBLR        | EBLR        | EBLR        | EBLR        | EBLR        |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15956. UART\_EBLR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description   |
|-------|-------------|--------|---------|---------------|
| 31:8  | RESERVED_24 | R      | 0h      |               |

<!-- image -->

<!-- image -->

## Table 14-15956. UART\_EBLR Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:0   | EBLR    | R/W    | 0h      | IR-IRDA mode: This register allows to define up to 176 xBOFs, the maximum required by IrDA specification. IR-CIR mode: This register specifies the number of consecutive zeros to be received before generating the RX_STOP interrupt [IIR[2]]. 0x00: feature disabled. 0x01: generate RX_STOP interrupt after receiving one zero bit. ... 0xFF: generate RX_STOP interrupt after receiving 255 zero bits. Reset Source: mod_g_arstn |

## 14.8.2.4.2.42 UART\_MVR Register

## 14.8.2.4.2.42.1 UART\_MVR Register (Offset = 50h) [reset = 47424E03h]

The reset value is fixed by hardware and corresponds to the RTL revision of this module. A reset has no effect on the value returned Notes: UART / IRDA SIR only module is revision 1.x (WMU\_012\_1 specification). UART / IRDA with SIR, MIR and FIR support is revision 2.x (WMU\_012\_2 specification). UART / IRDA with SIR, MIR and FIR / CIR support is revision 3.x (this specification). For example: MVR = 0x30 =&gt; Version 3.0 MVR = 0x38 =&gt; Version 3.8

## Return to Summary Table

Table 14-15957. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0050h         |
| UART0           | 0280 0050h         |
| UART1           | 0281 0050h         |
| UART2           | 0282 0050h         |
| UART3           | 0283 0050h         |
| UART4           | 0284 0050h         |
| UART5           | 0285 0050h         |
| UART6           | 0286 0050h         |
| WKUP_UART0      | 2B30 0050h         |

Figure 14-7896. UART\_MVR Name Register

| 31     | 30     | 29       | 28       | 27    | 26    | 25    | 24    |
|--------|--------|----------|----------|-------|-------|-------|-------|
| SCHEME | SCHEME | RESERVED | RESERVED | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R        | R        | R     | R     | R     | R     |
| 1h     | 1h     | 0h       | 0h       | 742h  | 742h  | 742h  | 742h  |
| 23     | 22     | 21       | 20       | 19    | 18    | 17    | 16    |
| FUNC   | FUNC   | FUNC     | FUNC     | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R        | R        | R     | R     | R     | R     |
| 742h   | 742h   | 742h     | 742h     | 742h  | 742h  | 742h  | 742h  |
| 15     | 14     | 13       | 12       | 11    | 10    | 9     | 8     |
|        |        | RTL      |          |       |       | MAJOR |       |
|        |        | R        |          |       |       | R     |       |
|        |        | 9h       |          |       |       | 6h    |       |
| 7      | 6      | 5        | 4        | 3     | 2     | 1     | 0     |
| CUSTOM | CUSTOM | MINOR    | MINOR    | MINOR | MINOR | MINOR | MINOR |
| R      | R      | R        | R        | R     | R     | R     | R     |
| 0h     | 0h     | 3h       | 3h       | 3h    | 3h    | 3h    | 3h    |

## Table 14-15958. UART\_MVR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                  |
|-------|----------|--------|---------|--------------------------------------------------------------|
| 31:30 | SCHEME   | R      | 1h      | Scheme revision number of module Reset Source: mod_g_arstn   |
| 29:28 | RESERVED | R      | 0h      |                                                              |
| 27:16 | FUNC     | R      | 742h    | Function revision number of module Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

## Table 14-15958. UART\_MVR Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                     |
|-------|---------|--------|---------|-----------------------------------------------------------------|
| 15:11 | RTL     | R      | 9h      | Rtl revision number of module Reset Source: mod_g_arstn         |
| 10:8  | MAJOR   | R      | 6h      | Major revision number of the module. Reset Source: mod_g_arstn  |
| 7:6   | CUSTOM  | R      | 0h      | Custom revision number of the module. Reset Source: mod_g_arstn |
| 5:0   | MINOR   | R      | 3h      | Minor revision number of the module. Reset Source: mod_g_arstn  |

## 14.8.2.4.2.43 UART\_SYSC Register

## 14.8.2.4.2.43.1 UART\_SYSC Register (Offset = 54h) [reset = 0h]

The auto idle bit controls a power saving technique to reduce the logic power consumption of the OCP interface. That is to say when the feature is enabled, the clock will be gated off until an OCP command for this device has been detected. When the software reset bit is set high it causes a full device reset.

## Return to Summary Table

Table 14-15959. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0054h         |
| UART0           | 0280 0054h         |
| UART1           | 0281 0054h         |
| UART2           | 0282 0054h         |
| UART3           | 0283 0054h         |
| UART4           | 0284 0054h         |
| UART5           | 0285 0054h         |
| UART6           | 0286 0054h         |
| WKUP_UART0      | 2B30 0054h         |

## Figure 14-7897. UART\_SYSC Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
|             | RESERVED    |             | IDLEMODE    |             | ENAWAKEUP   | SOFTRESET   | AUTOIDLE    |
|             | R           |             | R/W         |             | R/W         | W           | R/W         |
|             | 0h          |             | 0h          |             | 0h          | 0h          | 0h          |

## Table 14-15960. UART\_SYSC Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description   |
|-------|-------------|--------|---------|---------------|
| 31:8  | RESERVED_24 | R      | 0h      |               |
| 7:5   | RESERVED    | R      | 0h      |               |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15960. UART\_SYSC Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                          |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4:3   | IDLEMODE  | R/W    | 0h      | POWER MANAGEMENT REQ/ACK CONTROL REF: OCP DESIGN GUIDELINES VERSION 1.1 Reset Source: mod_g_arstn 0 Force idle. An idle request is acknowledged unconditionally 1 No-idle. An idle request is never acknowledged. 2 Smart idle. Acknowledgement to an idle request is given based in the internal activity of the module. 3 reserved |
| 2     | ENAWAKEUP | R/W    | 0h      | WAKE UP FEATURE CONTROL Reset Source: mod_g_arstn 0 Wake up is disabled 1 Wake up capability is enabled                                                                                                                                                                                                                              |
| 1     | SOFTRESET | W      | 0h      | Software reset. Set this bit to 1 to trigger a module reset. This bit is automatically reset by the hardware. During reads it always returns a 0. Reset Source: mod_g_arstn 0 Normal mode 1 The module is reset                                                                                                                      |
| 0     | AUTOIDLE  | R/W    | 0h      | Internal OCP clock gating strategy Reset Source: mod_g_arstn 0 Clock is running 1 Automatic OCP clock gating strategy is applied, based on the OCP interface activity                                                                                                                                                                |

## 14.8.2.4.2.44 UART\_SYSS Register

## 14.8.2.4.2.44.1 UART\_SYSS Register (Offset = 58h) [reset = 0h]

Return to Summary Table

Table 14-15961. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0058h         |
| UART0           | 0280 0058h         |
| UART1           | 0281 0058h         |
| UART2           | 0282 0058h         |
| UART3           | 0283 0058h         |
| UART4           | 0284 0058h         |
| UART5           | 0285 0058h         |
| UART6           | 0286 0058h         |
| WKUP_UART0      | 2B30 0058h         |

## Figure 14-7898. UART\_SYSS Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESETDONE   |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15962. UART\_SYSS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                              |
|-------|-------------|--------|---------|----------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24 | R      | 0h      |                                                                                                          |
| 7:1   | RESERVED    | R      | 0h      |                                                                                                          |
| 0     | RESETDONE   | R      | 0h      | Internal Reset Monitoring Reset Source: mod_g_arstn 0 Internal Module Reset is ongoing 1 Reset completed |

<!-- image -->

<!-- image -->

## 14.8.2.4.2.45 UART\_WER Register

## 14.8.2.4.2.45.1 UART\_WER Register (Offset = 5Ch) [reset = FFh]

The UART wakeup enable register is used to mask and unmask a UART event that would subsequently notify the system. The events are any activity in the logic that could cause an interrupt and/ or an activity that would require the system to wakeup. It should be noted that even if the wakeup is disabled for certain events, if these events are also an interrupt to the UART, then the UART will still register the interrupt as such.

## Return to Summary Table

Table 14-15963. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 005Ch         |
| UART0           | 0280 005Ch         |
| UART1           | 0281 005Ch         |
| UART2           | 0282 005Ch         |
| UART3           | 0283 005Ch         |
| UART4           | 0284 005Ch         |
| UART5           | 0285 005Ch         |
| UART6           | 0286 005Ch         |
| WKUP_UART0      | 2B30 005Ch         |

## Figure 14-7899. UART\_WER Name Register

| 31                    | 30                                        | 29                     | 28                   | 27                       | 26                   | 25                    | 24                    |
|-----------------------|-------------------------------------------|------------------------|----------------------|--------------------------|----------------------|-----------------------|-----------------------|
| RESERVED_24           | RESERVED_24                               | RESERVED_24            | RESERVED_24          | RESERVED_24              | RESERVED_24          | RESERVED_24           | RESERVED_24           |
| R                     | R                                         | R                      | R                    | R                        | R                    | R                     | R                     |
| 0h                    | 0h                                        | 0h                     | 0h                   | 0h                       | 0h                   | 0h                    | 0h                    |
| 23                    | 22                                        | 21                     | 20                   | 19                       | 18                   | 17                    | 16                    |
| RESERVED_24           | RESERVED_24                               | RESERVED_24            | RESERVED_24          | RESERVED_24              | RESERVED_24          | RESERVED_24           | RESERVED_24           |
| R                     | R                                         | R                      | R                    | R                        | R                    | R                     | R                     |
| 0h                    | 0h                                        | 0h                     | 0h                   | 0h                       | 0h                   | 0h                    | 0h                    |
| 15                    | 14                                        | 13                     | 12                   | 11                       | 10                   | 9                     | 8                     |
| RESERVED_24           | RESERVED_24                               | RESERVED_24            | RESERVED_24          | RESERVED_24              | RESERVED_24          | RESERVED_24           | RESERVED_24           |
| R                     | R                                         | R                      | R                    | R                        | R                    | R                     | R                     |
| 0h                    | 0h                                        | 0h                     | 0h                   | 0h                       | 0h                   | 0h                    | 0h                    |
| 7                     | 6                                         | 5                      | 4                    | 3                        | 2                    | 1                     | 0                     |
| EVENT_7_TX_ WAKEUP_EN | EVENT_6_REC EIVER_LINE_S TATUS_INTER RUPT | EVENT_5_RHR _INTERRUPT | EVENT_4_RX_ ACTIVITY | EVENT_3_DCD _CD_ACTIVITY | EVENT_2_RI_A CTIVITY | EVENT_1_DSR _ACTIVITY | EVENT_0_CTS _ACTIVITY |
| R/W                   | R/W                                       | R/W                    | R/W                  | R/W                      | R/W                  | R/W                   | R/W                   |
| 1h                    | 1h                                        | 1h                     | 1h                   | 1h                       | 1h                   | 1h                    | 1h                    |

## Table 14-15964. UART\_WER Register Field Descriptions

| Bit   | Field                 | Type   | Reset   | Description                                                                                                                                                      |
|-------|-----------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED_24           | R      | 0h      |                                                                                                                                                                  |
| 7     | EVENT_7_TX_WAKEUP_ EN | R/W    | 1h      | Reset Source: mod_g_arstn 0 Event is not allowed to wake up the system 1 EVENT CAN WAKE UP THE SYSTEM: Event can be: THR_IT or TX_DMA request and/or TX_SATUS_IT |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15964. UART\_WER Register Field Descriptions (continued)

|   Bit | Field                                    | Type   | Reset   | Description                                                                                           |
|-------|------------------------------------------|--------|---------|-------------------------------------------------------------------------------------------------------|
|     6 | EVENT_6_RECEIVER_LI NE_STATUS_INTERRUP T | R/W    | 1h      | Reset Source: mod_g_arstn 0 Event is not allowed to wake up the system 1 Event can wake up the system |
|     5 | EVENT_5_RHR_INTERR UPT                   | R/W    | 1h      | Reset Source: mod_g_arstn 0 Event is not allowed to wake up the system 1 Event can wake up the system |
|     4 | EVENT_4_RX_ACTIVITY                      | R/W    | 1h      | Reset Source: mod_g_arstn 0 Event is not allowed to wake up the system 1 Event can wake up the system |
|     3 | EVENT_3_DCD_CD_ACT IVITY                 | R/W    | 1h      | Reset Source: mod_g_arstn 0 Event is not allowed to wake up the system 1 Event can wake up the system |
|     2 | EVENT_2_RI_ACTIVITY                      | R/W    | 1h      | Reset Source: mod_g_arstn 0 Event is not allowed to wake up the system 1 Event can wake up the system |
|     1 | EVENT_1_DSR_ACTIVIT Y                    | R/W    | 1h      | Reset Source: mod_g_arstn 0 Event is not allowed to wake up the system 1 Event can wake up the system |
|     0 | EVENT_0_CTS_ACTIVIT Y                    | R/W    | 1h      | Reset Source: mod_g_arstn 0 Event is not allowed to wake up the system 1 Event can wake up the system |

<!-- image -->

## 14.8.2.4.2.46 UART\_CFPS Register

## 14.8.2.4.2.46.1 UART\_CFPS Register (Offset = 60h) [reset = 69h]

Since the Consumer IR works at modulation rates of 30 56.8 KHz, the 48 MHz clock must be pre scaled before the clock can drive the IR logic. This register sets the divisor rate to give a range to accommodate the remote control requirements in BAUD multiples of 12x. The value of the CFPS at reset is 0105 decimal which equates to a 38.1 KHz output from starting conditions. The 48 MHz carrier is prescaled by the CFPS which is then divided by the 12x BAUD multiple.

## Return to Summary Table

Table 14-15965. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0060h         |
| UART0           | 0280 0060h         |
| UART1           | 0281 0060h         |
| UART2           | 0282 0060h         |
| UART3           | 0283 0060h         |
| UART4           | 0284 0060h         |
| UART5           | 0285 0060h         |
| UART6           | 0286 0060h         |
| WKUP_UART0      | 2B30 0060h         |

## Figure 14-7900. UART\_CFPS Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 | RESERVED_24 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| CFPS        | CFPS        | CFPS        | CFPS        | CFPS        | CFPS        | CFPS        | CFPS        |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 69h         | 69h         | 69h         | 69h         | 69h         | 69h         | 69h         | 69h         |

## Table 14-15966. UART\_CFPS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description   |
|-------|-------------|--------|---------|---------------|
| 31:8  | RESERVED_24 | R      | 0h      |               |

<!-- image -->

## Table 14-15966. UART\_CFPS Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                               |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:0   | CFPS    | R/W    | 69h     | System clock frequency prescaler at [12x multiple]. Examples for CFPS values are given in the table below. Target Freq [KHz] CFPS [decimal] Actual Freq[KHz] 30 133 30.08 32.75 122 32.79 36 111 36.04 36.7 109 36.69 38* 105 38.1 40 100 40 56.8 70 57.14 * configured at reset to this value Note: CFPS = 0 is not supported. Reset Source: mod_g_arstn |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4.2.47 UART\_RXFIFO\_LVL Register

## 14.8.2.4.2.47.1 UART\_RXFIFO\_LVL Register (Offset = 64h) [reset = 0h]

Level of the RX FIFO

Return to Summary Table

## Table 14-15967. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0064h         |
| UART0           | 0280 0064h         |
| UART1           | 0281 0064h         |
| UART2           | 0282 0064h         |
| UART3           | 0283 0064h         |
| UART4           | 0284 0064h         |
| UART5           | 0285 0064h         |
| UART6           | 0286 0064h         |
| WKUP_UART0      | 2B30 0064h         |

## Figure 14-7901. UART\_RXFIFO\_LVL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RXFIFO_LVL | RXFIFO_LVL | RXFIFO_LVL | RXFIFO_LVL | RXFIFO_LVL | RXFIFO_LVL | RXFIFO_LVL | RXFIFO_LVL |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15968. UART\_RXFIFO\_LVL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description               |
|-------|------------|--------|---------|---------------------------|
| 31:8  | RESERVED24 | R      | 0h      |                           |
| 7:0   | RXFIFO_LVL | R      | 0h      | Reset Source: mod_g_arstn |

## 14.8.2.4.2.48 UART\_TXFIFO\_LVL Register

## 14.8.2.4.2.48.1 UART\_TXFIFO\_LVL Register (Offset = 68h) [reset = 0h]

Level of the TX FIFO

Return to Summary Table

## Table 14-15969. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0068h         |
| UART0           | 0280 0068h         |
| UART1           | 0281 0068h         |
| UART2           | 0282 0068h         |
| UART3           | 0283 0068h         |
| UART4           | 0284 0068h         |
| UART5           | 0285 0068h         |
| UART6           | 0286 0068h         |
| WKUP_UART0      | 2B30 0068h         |

## Figure 14-7902. UART\_TXFIFO\_LVL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 | RESERVED24 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| TXFIFO_LVL | TXFIFO_LVL | TXFIFO_LVL | TXFIFO_LVL | TXFIFO_LVL | TXFIFO_LVL | TXFIFO_LVL | TXFIFO_LVL |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15970. UART\_TXFIFO\_LVL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description               |
|-------|------------|--------|---------|---------------------------|
| 31:8  | RESERVED24 | R      | 0h      |                           |
| 7:0   | TXFIFO_LVL | R      | 0h      | Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

## 14.8.2.4.2.49 UART\_IER2 Register

## 14.8.2.4.2.49.1 UART\_IER2 Register (Offset = 6Ch) [reset = 0h]

Enables RX/TX FIFOs empty corresponding interrupts.

Return to Summary Table

## Table 14-15971. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 006Ch         |
| UART0           | 0280 006Ch         |
| UART1           | 0281 006Ch         |
| UART2           | 0282 006Ch         |
| UART3           | 0283 006Ch         |
| UART4           | 0284 006Ch         |
| UART5           | 0285 006Ch         |
| UART6           | 0286 006Ch         |
| WKUP_UART0      | 2B30 006Ch         |

## Figure 14-7903. UART\_IER2 Name Register

| 31        | 30        | 29        | 28        | 27        | 26         | 25               | 24               |
|-----------|-----------|-----------|-----------|-----------|------------|------------------|------------------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1  | RESERVED1        | RESERVED1        |
| R         | R         | R         | R         | R         | R          | R                | R                |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h         | 0h               | 0h               |
| 23        | 22        | 21        | 20        | 19        | 18         | 17               | 16               |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1  | RESERVED1        | RESERVED1        |
| R         | R         | R         | R         | R         | R          | R                | R                |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h         | 0h               | 0h               |
| 15        | 14        | 13        | 12        | 11        | 10         | 9                | 8                |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1  | RESERVED1        | RESERVED1        |
| R         | R         | R         | R         | R         | R          | R                | R                |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h         | 0h               | 0h               |
| 7         | 6         | 5         | 4         | 3         | 2          | 1                | 0                |
|           |           | RESERVED  |           |           | RHR_IT_DIS | EN_TXFIFO_E MPTY | EN_RXFIFO_E MPTY |
|           |           | R         |           |           | R/W        | R/W              | R/W              |
|           |           | 0h        |           |           | 0h         | 0h               | 0h               |

## Table 14-15972. UART\_IER2 Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                          |
|-------|-----------------|--------|---------|--------------------------------------------------------------------------------------|
| 31:8  | RESERVED1       | R      | 0h      |                                                                                      |
| 7:3   | RESERVED        | R      | 0h      |                                                                                      |
| 2     | RHR_IT_DIS      | R/W    | 0h      | Reset Source: mod_g_arstn 0 Enables the RHR interrupt. 1 Disables the RHR interrupt. |
| 1     | EN_TXFIFO_EMPTY | R/W    | 0h      | Enables[1]/DISABLES[00 EN_TXFIFO_EMPTY interrupt. Reset Source: mod_g_arstn          |
| 0     | EN_RXFIFO_EMPTY | R/W    | 0h      | Enables[1]/disables[0] EN_RXFIFO_EMPTY interrupt. Reset Source: mod_g_arstn          |

## 14.8.2.4.2.50 UART\_ISR2 Register

## 14.8.2.4.2.50.1 UART\_ISR2 Register (Offset = 70h) [reset = 3h]

Status of RX/TX FIFOs empty corresponding interrupts.

Return to Summary Table

## Table 14-15973. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0070h         |
| UART0           | 0280 0070h         |
| UART1           | 0281 0070h         |
| UART2           | 0282 0070h         |
| UART3           | 0283 0070h         |
| UART4           | 0284 0070h         |
| UART5           | 0285 0070h         |
| UART6           | 0286 0070h         |
| WKUP_UART0      | 2B30 0070h         |

## Figure 14-7904. UART\_ISR2 Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25                | 24                |
|-----------|-----------|-----------|-----------|-----------|-----------|-------------------|-------------------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1         | RESERVED1         |
| R         | R         | R         | R         | R         | R         | R                 | R                 |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h                | 0h                |
| 23        | 22        | 21        | 20        | 19        | 18        | 17                | 16                |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1         | RESERVED1         |
| R         | R         | R         | R         | R         | R         | R                 | R                 |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h                | 0h                |
| 15        | 14        | 13        | 12        | 11        | 10        | 9                 | 8                 |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1         | RESERVED1         |
| R         | R         | R         | R         | R         | R         | R                 | R                 |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h                | 0h                |
| 7         | 6         | 5         | 4         | 3         | 2         | 1                 | 0                 |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | TXFIFO_EMPT Y_STS | RXFIFO_EMPT Y_STS |
| R         | R         | R         | R         | R         | R         | R/W1TC            | R/W1TC            |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 1h                | 1h                |

## Table 14-15974. UART\_ISR2 Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                                |
|-------|------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED1        | R      | 0h      |                                                                                                                            |
| 7:2   | RESERVED         | R      | 0h      |                                                                                                                            |
| 1     | TXFIFO_EMPTY_STS | R/W1TC | 1h      | TXFIFO interrupt pending Reset Source: mod_g_arstn 0 TXFIFO_EMPTY interrupt not pending. 1 TXFIFO_EMPTY interrupt pending. |

<!-- image -->

<!-- image -->

## Table 14-15974. UART\_ISR2 Register Field Descriptions (continued)

|   Bit | Field            | Type   | Reset   | Description                                                                                                                |
|-------|------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------|
|     0 | RXFIFO_EMPTY_STS | R/W1TC | 1h      | RXFIFO interrupt pending Reset Source: mod_g_arstn 0 RXFIFO_EMPTY interrupt not pending. 1 RXFIFO_EMPTY interrupt pending. |

## 14.8.2.4.2.51 UART\_FREQ\_SEL Register

## 14.8.2.4.2.51.1 UART\_FREQ\_SEL Register (Offset = 74h) [reset = 1Ah]

Sample per bit value selector

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0074h         |
| UART0           | 0280 0074h         |
| UART1           | 0281 0074h         |
| UART2           | 0282 0074h         |
| UART3           | 0283 0074h         |
| UART4           | 0284 0074h         |
| UART5           | 0285 0074h         |
| UART6           | 0286 0074h         |
| WKUP_UART0      | 2B30 0074h         |

## Table 14-15975. Instance Table

## Figure 14-7905. UART\_FREQ\_SEL Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| FREQ_SEL  | FREQ_SEL  | FREQ_SEL  | FREQ_SEL  | FREQ_SEL  | FREQ_SEL  | FREQ_SEL  | FREQ_SEL  |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 1Ah       | 1Ah       | 1Ah       | 1Ah       | 1Ah       | 1Ah       | 1Ah       | 1Ah       |

## Table 14-15976. UART\_FREQ\_SEL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                           |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED2 | R      | 0h      | RESERVED                                                                                                                                                              |
| 7:0   | FREQ_SEL  | R/W    | 1Ah     | Sets the sample per bit if non default frequency is used. MDR3[1] must be set to 1 after this value is set. Must be equal or higher then 6. Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4.2.52 UART\_ABAUD\_1ST\_CHAR Register

## 14.8.2.4.2.52.1 UART\_ABAUD\_1ST\_CHAR Register (Offset = 78h) [reset = 0h]

Unused

Return to Summary Table

## Table 14-15977. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0078h         |
| UART0           | 0280 0078h         |
| UART1           | 0281 0078h         |
| UART2           | 0282 0078h         |
| UART3           | 0283 0078h         |
| UART4           | 0284 0078h         |
| UART5           | 0285 0078h         |
| UART6           | 0286 0078h         |
| WKUP_UART0      | 2B30 0078h         |

## Figure 14-7906. UART\_ABAUD\_1ST\_CHAR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15978. UART\_ABAUD\_1ST\_CHAR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | R      | 0h      |               |

## 14.8.2.4.2.53 UART\_BAUD\_2ND\_CHAR Register

## 14.8.2.4.2.53.1 UART\_BAUD\_2ND\_CHAR Register (Offset = 7Ch) [reset = 0h]

Unused

Return to Summary Table

## Table 14-15979. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 007Ch         |
| UART0           | 0280 007Ch         |
| UART1           | 0281 007Ch         |
| UART2           | 0282 007Ch         |
| UART3           | 0283 007Ch         |
| UART4           | 0284 007Ch         |
| UART5           | 0285 007Ch         |
| UART6           | 0286 007Ch         |
| WKUP_UART0      | 2B30 007Ch         |

## Figure 14-7907. UART\_BAUD\_2ND\_CHAR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-15980. UART\_BAUD\_2ND\_CHAR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | R      | 0h      |               |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4.2.54 UART\_MDR3 Register

## 14.8.2.4.2.54.1 UART\_MDR3 Register (Offset = 80h) [reset = 0h]

Mode definition register 3.

Return to Summary Table

## Table 14-15981. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0080h         |
| UART0           | 0280 0080h         |
| UART1           | 0281 0080h         |
| UART2           | 0282 0080h         |
| UART3           | 0283 0080h         |
| UART4           | 0284 0080h         |
| UART5           | 0285 0080h         |
| UART6           | 0286 0080h         |
| WKUP_UART0      | 2B30 0080h         |

## Figure 14-7908. UART\_MDR3 Name Register

| 31        | 30        | 29        | 28        | 27        | 26                    | 25               | 24                    |
|-----------|-----------|-----------|-----------|-----------|-----------------------|------------------|-----------------------|
| RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2             | RESERVED2        | RESERVED2             |
| R         | R         | R         | R         | R         | R                     | R                | R                     |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h                    | 0h               | 0h                    |
| 23        | 22        | 21        | 20        | 19        | 18                    | 17               | 16                    |
| RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2             | RESERVED2        | RESERVED2             |
| R         | R         | R         | R         | R         | R                     | R                | R                     |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h                    | 0h               | 0h                    |
| 15        | 14        | 13        | 12        | 11        | 10                    | 9                | 8                     |
| RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2 | RESERVED2             | RESERVED2        | RESERVED2             |
| R         | R         | R         | R         | R         | R                     | R                | R                     |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h                    | 0h               | 0h                    |
| 7         | 6         | 5         | 4         | 3         | 2                     | 1                | 0                     |
|           | RESERVED1 |           | DIR_EN    | DIR_POL   | SET_DMA_TX_ THRESHOLD | NONDEFAULT_ FREQ | DISABLE_CIR_ RX_DEMOD |
|           | R         |           | R/W       | R/W       | R/W                   | R/W              | R/W                   |
|           | 0h        |           | 0h        | 0h        | 0h                    | 0h               | 0h                    |

## Table 14-15982. UART\_MDR3 Register Field Descriptions

| Bit   | Field                 | Type   | Reset   | Description                                                                                                                    |
|-------|-----------------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED2             | R      | 0h      |                                                                                                                                |
| 7:5   | RESERVED1             | R      | 0h      | Reserved                                                                                                                       |
| 4     | DIR_EN                | R/W    | 0h      | RS-485 External Transceiver Direction Enable Reset Source: mod_g_arstn                                                         |
| 3     | DIR_POL               | R/W    | 0h      | RS-485 External Transceiver Direction Polarity. 0 => TX: RTS=0, RX: RTS=1. 1 => TX: RTS=1, RX: RTS=0 Reset Source: mod_g_arstn |
| 2     | SET_DMA_TX_THRESH OLD | R/W    | 0h      | Enable to set different TX DMA threshold then 64-trigger [usage of new register TX_DNA_THRESHOLD] Reset Source: mod_g_arstn    |

<!-- image -->

## Table 14-15982. UART\_MDR3 Register Field Descriptions (continued)

|   Bit | Field                 | Type   | Reset   | Description                                                                                                                       |
|-------|-----------------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------|
|     1 | NONDEFAULT_FREQ       | R/W    | 0h      | Enables[1]/Disables[0] using NONDEFAULT fclk frequencies Reset Source: mod_g_arstn                                                |
|     0 | DISABLE_CIR_RX_DEM OD | R/W    | 0h      | Disables[1]/Enables[0] CIR RX demodulation Reset Source: mod_g_arstn 0 Enables CIR RX demodulation 1 Disables CIR RX demodulation |

<!-- image -->

## 14.8.2.4.2.55 UART\_TX\_DMA\_THRESHOLD Register

## 14.8.2.4.2.55.1 UART\_TX\_DMA\_THRESHOLD Register (Offset = 84h) [reset = 0h]

Use to manually set the TX DMA threshold level. MDR3[2] SET\_TX\_DMA\_THRESHOLD must be one and must be value + tx\_trigger\_level &lt;= 64 (TX FIFO size). If not, 64-tx\_trigger\_level will be used w/o modifying the value of this register.

Return to Summary Table

Table 14-15983. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0084h         |
| UART0           | 0280 0084h         |
| UART1           | 0281 0084h         |
| UART2           | 0282 0084h         |
| UART3           | 0283 0084h         |
| UART4           | 0284 0084h         |
| UART5           | 0285 0084h         |
| UART6           | 0286 0084h         |
| WKUP_UART0      | 2B30 0084h         |

## Figure 14-7909. UART\_TX\_DMA\_THRESHOLD Name Register

| 31        | 30        | 29               | 28               | 27               | 26               | 25               | 24               |
|-----------|-----------|------------------|------------------|------------------|------------------|------------------|------------------|
| RESERVED1 | RESERVED1 | RESERVED1        | RESERVED1        | RESERVED1        | RESERVED1        | RESERVED1        | RESERVED1        |
| R         | R         | R                | R                | R                | R                | R                | R                |
| 0h        | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 23        | 22        | 21               | 20               | 19               | 18               | 17               | 16               |
| RESERVED1 | RESERVED1 | RESERVED1        | RESERVED1        | RESERVED1        | RESERVED1        | RESERVED1        | RESERVED1        |
| R         | R         | R                | R                | R                | R                | R                | R                |
| 0h        | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 15        | 14        | 13               | 12               | 11               | 10               | 9                | 8                |
| RESERVED1 | RESERVED1 | RESERVED1        | RESERVED1        | RESERVED1        | RESERVED1        | RESERVED1        | RESERVED1        |
| R         | R         | R                | R                | R                | R                | R                | R                |
| 0h        | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 7         | 6         | 5                | 4                | 3                | 2                | 1                | 0                |
| RESERVED  | RESERVED  | TX_DMA_THRESHOLD | TX_DMA_THRESHOLD | TX_DMA_THRESHOLD | TX_DMA_THRESHOLD | TX_DMA_THRESHOLD | TX_DMA_THRESHOLD |
| R         | R         | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h        | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |

## Table 14-15984. UART\_TX\_DMA\_THRESHOLD Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                               |
|-------|------------------|--------|---------|---------------------------------------------------------------------------|
| 31:8  | RESERVED1        | R      | 0h      | RESERVED                                                                  |
| 7:6   | RESERVED         | R      | 0h      | Reserved                                                                  |
| 5:0   | TX_DMA_THRESHOLD | R/W    | 0h      | Use to manually set the TX DMA threshold level. Reset Source: mod_g_arstn |

## 14.8.2.4.2.56 UART\_MDR4 Register

## 14.8.2.4.2.56.1 UART\_MDR4 Register (Offset = 88h) [reset = 0h]

Mode definition register 4

Return to Summary Table

Table 14-15985. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0088h         |
| UART0           | 0280 0088h         |
| UART1           | 0281 0088h         |
| UART2           | 0282 0088h         |
| UART3           | 0283 0088h         |
| UART4           | 0284 0088h         |
| UART5           | 0285 0088h         |
| UART6           | 0286 0088h         |
| WKUP_UART0      | 2B30 0088h         |

## Figure 14-7910. UART\_MDR4 Name Register

| 31        | 30        | 29        | 28         | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|------------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1  | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R          | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20         | 19        | 18        | 17        | 16        |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1  | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R          | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12         | 11        | 10        | 9         | 8         |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1  | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R          | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4          | 3         | 2         | 1         | 0         |
| RESERVED  | MODE9     |           | FREQ_SEL_H |           |           | MODE      |           |
| R         | R/W       |           | R/W        |           |           | R/W       |           |
| 0h        | 0h        |           | 0h         |           |           | 0h        |           |

## Table 14-15986. UART\_MDR4 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                               |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED1  | R      | 0h      |                                                                                                                                           |
| 7     | RESERVED   | R      | 0h      |                                                                                                                                           |
| 6     | MODE9      | R/W    | 0h      | 9-bit character length. When '1', overrides character length setting in LCR Reset Source: mod_g_arstn                                     |
| 5:3   | FREQ_SEL_H | R/W    | 0h      | Upper 3 bits of FREQ_SEL register for higher division values, as required for example for FI/Di in ISO7816 mode Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

## Table 14-15986. UART\_MDR4 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                           |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2:0   | MODE    | R/W    | 0h      | New modes [when set, overrides MDR1 modes] Reset Source: mod_g_arstn 0 disabled (no override) 1 reserved 2 Synchronous mode with external clock 3 Synchronous mode with generated clock 4 ISO 7816 mode T=0 5 ISO 7816 mode T=1 6 reserved 7 reserved |

## 14.8.2.4.2.57 UART\_EFR2 Register

## 14.8.2.4.2.57.1 UART\_EFR2 Register (Offset = 8Ch) [reset = 0h]

Enhanced Features Register 2

Return to Summary Table

Table 14-15987. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 008Ch         |
| UART0           | 0280 008Ch         |
| UART1           | 0281 008Ch         |
| UART2           | 0282 008Ch         |
| UART3           | 0283 008Ch         |
| UART4           | 0284 008Ch         |
| UART5           | 0285 008Ch         |
| UART6           | 0286 008Ch         |
| WKUP_UART0      | 2B30 008Ch         |

## Figure 14-7911. UART\_EFR2 Name Register

| 31        | 30              | 29        | 28        | 27        | 26        | 25           | 24        |
|-----------|-----------------|-----------|-----------|-----------|-----------|--------------|-----------|
| RESERVED1 | RESERVED1       | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1    | RESERVED1 |
| R         | R               | R         | R         | R         | R         | R            | R         |
| 0h        | 0h              | 0h        | 0h        | 0h        | 0h        | 0h           | 0h        |
| 23        | 22              | 21        | 20        | 19        | 18        | 17           | 16        |
| RESERVED1 | RESERVED1       | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1    | RESERVED1 |
| R         | R               | R         | R         | R         | R         | R            | R         |
| 0h        | 0h              | 0h        | 0h        | 0h        | 0h        | 0h           | 0h        |
| 15        | 14              | 13        | 12        | 11        | 10        | 9            | 8         |
| RESERVED1 | RESERVED1       | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1    | RESERVED1 |
| R         | R               | R         | R         | R         | R         | R            | R         |
| 0h        | 0h              | 0h        | 0h        | 0h        | 0h        | 0h           | 0h        |
| 7         | 6               | 5         | 4         | 3         | 2         | 1            | 0         |
| BROADCAST | TIMEOUT_BEH AVE | C8        | C4        | C2        | MULTIDROP | RHR_OVERRU N | ENDIAN    |
| R/W       | R/W             | R/W       | R/W       | R/W       | R/W       | R/W          | R/W       |
| 0h        | 0h              | 0h        | 0h        | 0h        | 0h        | 0h           | 0h        |

## Table 14-15988. UART\_EFR2 Register Field Descriptions

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                      |
|-------|----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED1      | R      | 0h      |                                                                                                                                                                                  |
| 7     | BROADCAST      | R/W    | 0h      | Enables broadcast address matching in multi-drop address match mode Reset Source: mod_g_arstn                                                                                    |
| 6     | TIMEOUT_BEHAVE | R/W    | 0h      | Specifies how timeout is measured Reset Source: mod_g_arstn 0 timeout after at least one character has been received 1 periodic timeout even when no character has been received |

<!-- image -->

<!-- image -->

## Table 14-15988. UART\_EFR2 Register Field Descriptions (continued)

|   Bit | Field       | Type   | Reset   | Description                                                                                                                                                                    |
|-------|-------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     5 | C8          | R/W    | 0h      | Value for ISO 7816 C8 pin for software control Reset Source: mod_g_arstn                                                                                                       |
|     4 | C4          | R/W    | 0h      | Value for ISO 7816 C4 pin for software control Reset Source: mod_g_arstn                                                                                                       |
|     3 | C2          | R/W    | 0h      | Value for ISO 7816 reset pin [software controllable] Reset Source: mod_g_arstn                                                                                                 |
|     2 | MULTIDROP   | R/W    | 0h      | Enables parity Multi-drop mode [overrides LCR[5..3]] when '1' Reset Source: mod_g_arstn                                                                                        |
|     1 | RHR_OVERRUN | R/W    | 0h      | RHR Overrun behaviour when buffer full Reset Source: mod_g_arstn 0 data in RHR is not overwritten (standard) 1 data in RHR is overwritten when buffer full (and FIFO disabled) |
|     0 | ENDIAN      | R/W    | 0h      | Endianness Reset Source: mod_g_arstn 0 Little Endian (LSB First) 1 Big Endian (MSB First)                                                                                      |

## 14.8.2.4.2.58 UART\_ECR Register

## 14.8.2.4.2.58.1 UART\_ECR Register (Offset = 90h) [reset = 18h]

Enhanced Control register

Return to Summary Table

## Table 14-15989. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0090h         |
| UART0           | 0280 0090h         |
| UART1           | 0281 0090h         |
| UART2           | 0282 0090h         |
| UART3           | 0283 0090h         |
| UART4           | 0284 0090h         |
| UART5           | 0285 0090h         |
| UART6           | 0286 0090h         |
| WKUP_UART0      | 2B30 0090h         |

## Figure 14-7912. UART\_ECR Name Register

| 31        | 30        | 29          | 28        | 27        | 26        | 25        | 24          |
|-----------|-----------|-------------|-----------|-----------|-----------|-----------|-------------|
| RESERVED1 | RESERVED1 | RESERVED1   | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1   |
| R         | R         | R           | R         | R         | R         | R         | R           |
| 0h        | 0h        | 0h          | 0h        | 0h        | 0h        | 0h        | 0h          |
| 23        | 22        | 21          | 20        | 19        | 18        | 17        | 16          |
| RESERVED1 | RESERVED1 | RESERVED1   | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1   |
| R         | R         | R           | R         | R         | R         | R         | R           |
| 0h        | 0h        | 0h          | 0h        | 0h        | 0h        | 0h        | 0h          |
| 15        | 14        | 13          | 12        | 11        | 10        | 9         | 8           |
| RESERVED1 | RESERVED1 | RESERVED1   | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1   |
| R         | R         | R           | R         | R         | R         | R         | R           |
| 0h        | 0h        | 0h          | 0h        | 0h        | 0h        | 0h        | 0h          |
| 7         | 6         | 5           | 4         | 3         | 2         | 1         | 0           |
| RESERVED  | RESERVED  | CLEAR_TX_PE | TX_EN     | RX_EN     | TX_RST    | RX_RST    | A_MULTIDROP |
| R         | R         | W           | R/W       | R/W       | W         | W         | W           |
| 0h        | 0h        | 0h          | 1h        | 1h        | 0h        | 0h        | 0h          |

## Table 14-15990. UART\_ECR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                      |
|-------|-------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED1   | R      | 0h      |                                                                                                                                                  |
| 7:6   | RESERVED    | R      | 0h      |                                                                                                                                                  |
| 5     | CLEAR_TX_PE | W      | 0h      | Write 1 to clear parity error from the Transmitter to allow it to continue to try sending data [ISO7816 transmit only] Reset Source: mod_g_arstn |
| 4     | TX_EN       | R/W    | 1h      | Enables/Disables the transmitter Reset Source: mod_g_arstn 0 Transmitter is shut down 1 Transmitter is working                                   |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15990. UART\_ECR Register Field Descriptions (continued)

|   Bit | Field       | Type   | Reset   | Description                                                                                                                                                                         |
|-------|-------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     3 | RX_EN       | R/W    | 1h      | Enables/Disables the receiver Reset Source: mod_g_arstn 0 Receiver is shut down 1 Receiver is operating                                                                             |
|     2 | TX_RST      | W      | 0h      | Writing '1' resets the transmitter Reset Source: mod_g_arstn                                                                                                                        |
|     1 | RX_RST      | W      | 0h      | Writing '1' resets the receiver Reset Source: mod_g_arstn                                                                                                                           |
|     0 | A_MULTIDROP | W      | 0h      | In multi-drop mode, when written with the value '1' causes the next byte written into THR to be transmitted with the parity bit set, signaling an address Reset Source: mod_g_arstn |

## 14.8.2.4.2.59 UART\_TIMEGUARD Register

## 14.8.2.4.2.59.1 UART\_TIMEGUARD Register (Offset = 94h) [reset = 0h]

Timeguard

Return to Summary Table

## Table 14-15991. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0094h         |
| UART0           | 0280 0094h         |
| UART1           | 0281 0094h         |
| UART2           | 0282 0094h         |
| UART3           | 0283 0094h         |
| UART4           | 0284 0094h         |
| UART5           | 0285 0094h         |
| UART6           | 0286 0094h         |
| WKUP_UART0      | 2B30 0094h         |

## Figure 14-7913. UART\_TIMEGUARD Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| TIMEGUARD | TIMEGUARD | TIMEGUARD | TIMEGUARD | TIMEGUARD | TIMEGUARD | TIMEGUARD | TIMEGUARD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-15992. UART\_TIMEGUARD Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                   |
|-------|-----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED  | R      | 0h      |                                                                                                                                                                               |
| 7:0   | TIMEGUARD | R/W    | 0h      | Specifies the amount of idle baud clocks [transmitter bit period] to insert between transmitted bytes, useful when comunicating with slower devices Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

## 14.8.2.4.2.60 UART\_TIMEOUTL Register

## 14.8.2.4.2.60.1 UART\_TIMEOUTL Register (Offset = 98h) [reset = 0h]

Timeout lower byte

Return to Summary Table

## Table 14-15993. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 0098h         |
| UART0           | 0280 0098h         |
| UART1           | 0281 0098h         |
| UART2           | 0282 0098h         |
| UART3           | 0283 0098h         |
| UART4           | 0284 0098h         |
| UART5           | 0285 0098h         |
| UART6           | 0286 0098h         |
| WKUP_UART0      | 2B30 0098h         |

## Figure 14-7914. UART\_TIMEOUTL Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| TIMEOUT_L | TIMEOUT_L | TIMEOUT_L | TIMEOUT_L | TIMEOUT_L | TIMEOUT_L | TIMEOUT_L | TIMEOUT_L |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-15994. UART\_TIMEOUTL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                             |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED  | R      | 0h      |                                                                                                                                                         |
| 7:0   | TIMEOUT_L | R/W    | 0h      | Custom timeout period in baud clocks, to override the internal value, when different from 0. [Lower byte of the 16 bit value] Reset Source: mod_g_arstn |

## 14.8.2.4.2.61 UART\_TIMEOUTH Register

## 14.8.2.4.2.61.1 UART\_TIMEOUTH Register (Offset = 9Ch) [reset = 0h]

Timeout higher byte

Return to Summary Table

## Table 14-15995. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 009Ch         |
| UART0           | 0280 009Ch         |
| UART1           | 0281 009Ch         |
| UART2           | 0282 009Ch         |
| UART3           | 0283 009Ch         |
| UART4           | 0284 009Ch         |
| UART5           | 0285 009Ch         |
| UART6           | 0286 009Ch         |
| WKUP_UART0      | 2B30 009Ch         |

## Figure 14-7915. UART\_TIMEOUTH Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| TIMEOUT_H | TIMEOUT_H | TIMEOUT_H | TIMEOUT_H | TIMEOUT_H | TIMEOUT_H | TIMEOUT_H | TIMEOUT_H |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-15996. UART\_TIMEOUTH Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                              |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED  | R      | 0h      |                                                                                                                                                          |
| 7:0   | TIMEOUT_H | R/W    | 0h      | Custom timeout period in baud clocks, to override the internal value, when different from 0. [Higher byte of the 16 bit value] Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

## 14.8.2.4.2.62 UART\_SCCR Register

## 14.8.2.4.2.62.1 UART\_SCCR Register (Offset = A0h) [reset = 7h]

Smartcard (ISO7816) mode Control Register

Return to Summary Table

## Table 14-15997. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 00A0h         |
| UART0           | 0280 00A0h         |
| UART1           | 0281 00A0h         |
| UART2           | 0282 00A0h         |
| UART3           | 0283 00A0h         |
| UART4           | 0284 00A0h         |
| UART5           | 0285 00A0h         |
| UART6           | 0286 00A0h         |
| WKUP_UART0      | 2B30 00A0h         |

## Figure 14-7916. UART\_SCCR Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25            | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|---------------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1     | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R             | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h            | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17            | 16        |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1     | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R             | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h            | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9             | 8         |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1     | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R             | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h            | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1             | 0         |
| DSNACK    | INACK     |           | RESERVED  |           |           | MAX_ITERATION |           |
| R/W       | R/W       |           | R         |           |           | R/W           |           |
| 0h        | 0h        |           | 0h        |           |           | 7h            |           |

## Table 14-15998. UART\_SCCR Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED1 | R      | 0h      |                                                                                                                                                                                                                                                                 |
| 7     | DSNACK    | R/W    | 0h      | Applies Max_Iteration to receiver aswell - when maximum number of NACKs have been returned, the receiver will accept the data regardless of error. The data will be loaded into the receiver FIFO and PE will be set when Reading it. Reset Source: mod_g_arstn |
| 6     | INACK     | R/W    | 0h      | Inhibit NACK when receiving, even if an error is received. The data will be loaded into the receiver FIFO and PE will be set when Reading it. Reset Source: mod_g_arstn                                                                                         |
| 5:3   | RESERVED  | R      | 0h      |                                                                                                                                                                                                                                                                 |

<!-- image -->

## Table 14-15998. UART\_SCCR Register Field Descriptions (continued)

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                 |
|-------|---------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2:0   | MAX_ITERATION | R/W    | 7h      | Number of times to repeat transmitted character, if the receiver did not acknowledge. If not acknowledged after the max value is reached, the USART transmitter will set parity error, stop and not continue until it is cleared. Reset Source: mod_g_arstn |

<!-- image -->

## 14.8.2.4.2.63 UART\_ERHR Register

## 14.8.2.4.2.63.1 UART\_ERHR Register (Offset = A4h) [reset = 0h]

Extended Receive Holding Register

Return to Summary Table

## Table 14-15999. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 00A4h         |
| UART0           | 0280 00A4h         |
| UART1           | 0281 00A4h         |
| UART2           | 0282 00A4h         |
| UART3           | 0283 00A4h         |
| UART4           | 0284 00A4h         |
| UART5           | 0285 00A4h         |
| UART6           | 0286 00A4h         |
| WKUP_UART0      | 2B30 00A4h         |

## Figure 14-7917. UART\_ERHR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | ERHR     |
| R        | R        | R        | R        | R        | R        | R        | R        |
|          |          |          | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| ERHR     | ERHR     | ERHR     | ERHR     | ERHR     | ERHR     | ERHR     | ERHR     |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-16000. UART\_ERHR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                      |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------|
| 31:9  | RESERVED | R      | 0h      |                                                                                                  |
| 8:0   | ERHR     | R      | 0h      | Extended Receive Holding Register - allows accessing the full 9bit RHR Reset Source: mod_g_arstn |

## 14.8.2.4.2.64 UART\_ETHR Register

## 14.8.2.4.2.64.1 UART\_ETHR Register (Offset = A4h) [reset = 0h]

Extended Transmit Holding Register

Return to Summary Table

## Table 14-16001. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 00A4h         |
| UART0           | 0280 00A4h         |
| UART1           | 0281 00A4h         |
| UART2           | 0282 00A4h         |
| UART3           | 0283 00A4h         |
| UART4           | 0284 00A4h         |
| UART5           | 0285 00A4h         |
| UART6           | 0286 00A4h         |
| WKUP_UART0      | 2B30 00A4h         |

## Figure 14-7918. UART\_ETHR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | ETHR     |
| R        | R        | R        | R        | R        | R        | R        | W        |
|          |          |          | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| ETHR     | ETHR     | ETHR     | ETHR     | ETHR     | ETHR     | ETHR     | ETHR     |
| W        | W        | W        | W        | W        | W        | W        | W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-16002. UART\_ETHR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------|
| 31:9  | RESERVED | R      | 0h      |                                                                                                 |
| 8:0   | ETHR     | W      | 0h      | Extended Transmit Holding Register - allows Writing the full 9bit RHR Reset Source: mod_g_arstn |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.2.4.2.65 UART\_MAR Register

## 14.8.2.4.2.65.1 UART\_MAR Register (Offset = A8h) [reset = 0h]

Multidrop Address Register

Return to Summary Table

## Table 14-16003. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 00A8h         |
| UART0           | 0280 00A8h         |
| UART1           | 0281 00A8h         |
| UART2           | 0282 00A8h         |
| UART3           | 0283 00A8h         |
| UART4           | 0284 00A8h         |
| UART5           | 0285 00A8h         |
| UART6           | 0286 00A8h         |
| WKUP_UART0      | 2B30 00A8h         |

## Figure 14-7919. UART\_MAR Name Register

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
| ADDRESS  | ADDRESS  | ADDRESS  | ADDRESS  | ADDRESS  | ADDRESS  | ADDRESS  | ADDRESS  |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-16004. UART\_MAR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                             |
|-------|----------|--------|---------|---------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                |
| 7:0   | ADDRESS  | R/W    | 0h      | Multidrop match address value Reset Source: mod_g_arstn |

## 14.8.2.4.2.66 UART\_MMR Register

## 14.8.2.4.2.66.1 UART\_MMR Register (Offset = ACh) [reset = 0h]

Multidrop Mask Register

Return to Summary Table

## Table 14-16005. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_UART0       | 04A0 00ACh         |
| UART0           | 0280 00ACh         |
| UART1           | 0281 00ACh         |
| UART2           | 0282 00ACh         |
| UART3           | 0283 00ACh         |
| UART4           | 0284 00ACh         |
| UART5           | 0285 00ACh         |
| UART6           | 0286 00ACh         |
| WKUP_UART0      | 2B30 00ACh         |

## Figure 14-7920. UART\_MMR Name Register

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
| MASK     | MASK     | MASK     | MASK     | MASK     | MASK     | MASK     | MASK     |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-16006. UART\_MMR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                       |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                          |
| 7:0   | MASK     | R/W    | 0h      | Address match masking value ? Writing a 0 to a bit means that the corresponding address bit will be ignored in matching Reset Source: mod_g_arstn |

<!-- image -->