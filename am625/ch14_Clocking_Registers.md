<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.4.2.45 ECC\_AGGR\_AGGR\_STATUS\_CLR Register

## 14.2.2.4.2.45.1 ECC\_AGGR\_AGGR\_STATUS\_CLR Register (Offset = 20Ch) [reset = 0h]

AGGR interrupt status clear Register

Return to Summary Table

## Table 14-5973. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 220Ch         |

## Figure 14-2962. ECC\_AGGR\_AGGR\_STATUS\_CLR Name Register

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

## Table 14-5974. ECC\_AGGR\_AGGR\_STATUS\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                        |
| 3:2   | TIMEOUT  | R/WD   | 0h      | interrupt status clear for svbus timeout errors |
| 1:0   | PARITY   | R/WD   | 0h      | interrupt status clear for parity errors        |

## 14.2.3 Clocking Registers

## 14.2.3.1 main\_pll\_mmr

## main\_pll\_mmr

## 14.2.3.1.1 main\_pll\_mmr Summaries

## main\_pll\_mmr Summaries

Table 14-5975. MAIN\_PLL\_MMR\_CFG Registers, Base Address=0068 0000h, Length=131072

| Offset   |   Length | Register Name                     | PLL0 Physical Address   |
|----------|----------|-----------------------------------|-------------------------|
| 0h       |       32 | MAIN_PLL_MMR_CFG_PLL0_PID         | 0068 0000h              |
| 8h       |       32 | MAIN_PLL_MMR_CFG_PLL0_CFG         | 0068 0008h              |
| 10h      |       32 | MAIN_PLL_MMR_CFG_PLL0_LOCKKEY0    | 0068 0010h              |
| 14h      |       32 | MAIN_PLL_MMR_CFG_PLL0_LOCKKEY1    | 0068 0014h              |
| 20h      |       32 | MAIN_PLL_MMR_CFG_PLL0_CTRL        | 0068 0020h              |
| 24h      |       32 | MAIN_PLL_MMR_CFG_PLL0_STAT        | 0068 0024h              |
| 30h      |       32 | MAIN_PLL_MMR_CFG_PLL0_FREQ_CTRL0  | 0068 0030h              |
| 34h      |       32 | MAIN_PLL_MMR_CFG_PLL0_FREQ_CTRL1  | 0068 0034h              |
| 38h      |       32 | MAIN_PLL_MMR_CFG_PLL0_DIV_CTRL    | 0068 0038h              |
| 40h      |       32 | MAIN_PLL_MMR_CFG_PLL0_SS_CTRL     | 0068 0040h              |
| 44h      |       32 | MAIN_PLL_MMR_CFG_PLL0_SS_SPREAD   | 0068 0044h              |
| 60h      |       32 | MAIN_PLL_MMR_CFG_PLL0_CAL_CTRL    | 0068 0060h              |
| 64h      |       32 | MAIN_PLL_MMR_CFG_PLL0_CAL_STAT    | 0068 0064h              |
| 80h      |       32 | MAIN_PLL_MMR_CFG_PLL0_HSDIV_CTRL0 | 0068 0080h              |
| 84h      |       32 | MAIN_PLL_MMR_CFG_PLL0_HSDIV_CTRL1 | 0068 0084h              |
| 88h      |       32 | MAIN_PLL_MMR_CFG_PLL0_HSDIV_CTRL2 | 0068 0088h              |
| 8Ch      |       32 | MAIN_PLL_MMR_CFG_PLL0_HSDIV_CTRL3 | 0068 008Ch              |
| 90h      |       32 | MAIN_PLL_MMR_CFG_PLL0_HSDIV_CTRL4 | 0068 0090h              |
| 94h      |       32 | MAIN_PLL_MMR_CFG_PLL0_HSDIV_CTRL5 | 0068 0094h              |
| 98h      |       32 | MAIN_PLL_MMR_CFG_PLL0_HSDIV_CTRL6 | 0068 0098h              |
| 9Ch      |       32 | MAIN_PLL_MMR_CFG_PLL0_HSDIV_CTRL7 | 0068 009Ch              |
| A0h      |       32 | MAIN_PLL_MMR_CFG_PLL0_HSDIV_CTRL8 | 0068 00A0h              |
| A4h      |       32 | MAIN_PLL_MMR_CFG_PLL0_HSDIV_CTRL9 | 0068 00A4h              |
| 1000h    |       32 | MAIN_PLL_MMR_CFG_PLL1_PID         | 0068 1000h              |
| 1008h    |       32 | MAIN_PLL_MMR_CFG_PLL1_CFG         | 0068 1008h              |
| 1010h    |       32 | MAIN_PLL_MMR_CFG_PLL1_LOCKKEY0    | 0068 1010h              |
| 1014h    |       32 | MAIN_PLL_MMR_CFG_PLL1_LOCKKEY1    | 0068 1014h              |
| 1020h    |       32 | MAIN_PLL_MMR_CFG_PLL1_CTRL        | 0068 1020h              |
| 1024h    |       32 | MAIN_PLL_MMR_CFG_PLL1_STAT        | 0068 1024h              |
| 1030h    |       32 | MAIN_PLL_MMR_CFG_PLL1_FREQ_CTRL0  | 0068 1030h              |
| 1034h    |       32 | MAIN_PLL_MMR_CFG_PLL1_FREQ_CTRL1  | 0068 1034h              |
| 1038h    |       32 | MAIN_PLL_MMR_CFG_PLL1_DIV_CTRL    | 0068 1038h              |
| 1040h    |       32 | MAIN_PLL_MMR_CFG_PLL1_SS_CTRL     | 0068 1040h              |
| 1044h    |       32 | MAIN_PLL_MMR_CFG_PLL1_SS_SPREAD   | 0068 1044h              |
| 1060h    |       32 | MAIN_PLL_MMR_CFG_PLL1_CAL_CTRL    | 0068 1060h              |
| 1064h    |       32 | MAIN_PLL_MMR_CFG_PLL1_CAL_STAT    | 0068 1064h              |
| 1080h    |       32 | MAIN_PLL_MMR_CFG_PLL1_HSDIV_CTRL0 | 0068 1080h              |
| 1084h    |       32 | MAIN_PLL_MMR_CFG_PLL1_HSDIV_CTRL1 | 0068 1084h              |

<!-- image -->

<!-- image -->

## Table 14-5975. MAIN\_PLL\_MMR\_CFG Registers, Base Address=0068 0000h, Length=131072 (continued)

| Offset   |   Length | Register Name                     | PLL0 Physical Address   |
|----------|----------|-----------------------------------|-------------------------|
| 1088h    |       32 | MAIN_PLL_MMR_CFG_PLL1_HSDIV_CTRL2 | 0068 1088h              |
| 108Ch    |       32 | MAIN_PLL_MMR_CFG_PLL1_HSDIV_CTRL3 | 0068 108Ch              |
| 1090h    |       32 | MAIN_PLL_MMR_CFG_PLL1_HSDIV_CTRL4 | 0068 1090h              |
| 1094h    |       32 | MAIN_PLL_MMR_CFG_PLL1_HSDIV_CTRL5 | 0068 1094h              |
| 1098h    |       32 | MAIN_PLL_MMR_CFG_PLL1_HSDIV_CTRL6 | 0068 1098h              |
| 2000h    |       32 | MAIN_PLL_MMR_CFG_PLL2_PID         | 0068 2000h              |
| 2008h    |       32 | MAIN_PLL_MMR_CFG_PLL2_CFG         | 0068 2008h              |
| 2010h    |       32 | MAIN_PLL_MMR_CFG_PLL2_LOCKKEY0    | 0068 2010h              |
| 2014h    |       32 | MAIN_PLL_MMR_CFG_PLL2_LOCKKEY1    | 0068 2014h              |
| 2020h    |       32 | MAIN_PLL_MMR_CFG_PLL2_CTRL        | 0068 2020h              |
| 2024h    |       32 | MAIN_PLL_MMR_CFG_PLL2_STAT        | 0068 2024h              |
| 2030h    |       32 | MAIN_PLL_MMR_CFG_PLL2_FREQ_CTRL0  | 0068 2030h              |
| 2034h    |       32 | MAIN_PLL_MMR_CFG_PLL2_FREQ_CTRL1  | 0068 2034h              |
| 2038h    |       32 | MAIN_PLL_MMR_CFG_PLL2_DIV_CTRL    | 0068 2038h              |
| 2040h    |       32 | MAIN_PLL_MMR_CFG_PLL2_SS_CTRL     | 0068 2040h              |
| 2044h    |       32 | MAIN_PLL_MMR_CFG_PLL2_SS_SPREAD   | 0068 2044h              |
| 2060h    |       32 | MAIN_PLL_MMR_CFG_PLL2_CAL_CTRL    | 0068 2060h              |
| 2064h    |       32 | MAIN_PLL_MMR_CFG_PLL2_CAL_STAT    | 0068 2064h              |
| 2080h    |       32 | MAIN_PLL_MMR_CFG_PLL2_HSDIV_CTRL0 | 0068 2080h              |
| 2084h    |       32 | MAIN_PLL_MMR_CFG_PLL2_HSDIV_CTRL1 | 0068 2084h              |
| 2088h    |       32 | MAIN_PLL_MMR_CFG_PLL2_HSDIV_CTRL2 | 0068 2088h              |
| 208Ch    |       32 | MAIN_PLL_MMR_CFG_PLL2_HSDIV_CTRL3 | 0068 208Ch              |
| 2090h    |       32 | MAIN_PLL_MMR_CFG_PLL2_HSDIV_CTRL4 | 0068 2090h              |
| 2094h    |       32 | MAIN_PLL_MMR_CFG_PLL2_HSDIV_CTRL5 | 0068 2094h              |
| 2098h    |       32 | MAIN_PLL_MMR_CFG_PLL2_HSDIV_CTRL6 | 0068 2098h              |
| 209Ch    |       32 | MAIN_PLL_MMR_CFG_PLL2_HSDIV_CTRL7 | 0068 209Ch              |
| 20A0h    |       32 | MAIN_PLL_MMR_CFG_PLL2_HSDIV_CTRL8 | 0068 20A0h              |
| 20A4h    |       32 | MAIN_PLL_MMR_CFG_PLL2_HSDIV_CTRL9 | 0068 20A4h              |
| 8000h    |       32 | MAIN_PLL_MMR_CFG_PLL8_PID         | 0068 8000h              |
| 8008h    |       32 | MAIN_PLL_MMR_CFG_PLL8_CFG         | 0068 8008h              |
| 8010h    |       32 | MAIN_PLL_MMR_CFG_PLL8_LOCKKEY0    | 0068 8010h              |
| 8014h    |       32 | MAIN_PLL_MMR_CFG_PLL8_LOCKKEY1    | 0068 8014h              |
| 8020h    |       32 | MAIN_PLL_MMR_CFG_PLL8_CTRL        | 0068 8020h              |
| 8024h    |       32 | MAIN_PLL_MMR_CFG_PLL8_STAT        | 0068 8024h              |
| 8030h    |       32 | MAIN_PLL_MMR_CFG_PLL8_FREQ_CTRL0  | 0068 8030h              |
| 8034h    |       32 | MAIN_PLL_MMR_CFG_PLL8_FREQ_CTRL1  | 0068 8034h              |
| 8038h    |       32 | MAIN_PLL_MMR_CFG_PLL8_DIV_CTRL    | 0068 8038h              |
| 8040h    |       32 | MAIN_PLL_MMR_CFG_PLL8_SS_CTRL     | 0068 8040h              |
| 8044h    |       32 | MAIN_PLL_MMR_CFG_PLL8_SS_SPREAD   | 0068 8044h              |
| 8060h    |       32 | MAIN_PLL_MMR_CFG_PLL8_CAL_CTRL    | 0068 8060h              |
| 8064h    |       32 | MAIN_PLL_MMR_CFG_PLL8_CAL_STAT    | 0068 8064h              |
| 8080h    |       32 | MAIN_PLL_MMR_CFG_PLL8_HSDIV_CTRL0 | 0068 8080h              |
| C000h    |       32 | MAIN_PLL_MMR_CFG_PLL12_PID        | 0068 C000h              |
| C008h    |       32 | MAIN_PLL_MMR_CFG_PLL12_CFG        | 0068 C008h              |
| C010h    |       32 | MAIN_PLL_MMR_CFG_PLL12_LOCKKEY0   | 0068 C010h              |

<!-- image -->

## Table 14-5975. MAIN\_PLL\_MMR\_CFG Registers, Base Address=0068 0000h, Length=131072 (continued)

| Offset   |   Length | Register Name                      | PLL0 Physical Address   |
|----------|----------|------------------------------------|-------------------------|
| C014h    |       32 | MAIN_PLL_MMR_CFG_PLL12_LOCKKEY1    | 0068 C014h              |
| C020h    |       32 | MAIN_PLL_MMR_CFG_PLL12_CTRL        | 0068 C020h              |
| C024h    |       32 | MAIN_PLL_MMR_CFG_PLL12_STAT        | 0068 C024h              |
| C030h    |       32 | MAIN_PLL_MMR_CFG_PLL12_FREQ_CTRL0  | 0068 C030h              |
| C034h    |       32 | MAIN_PLL_MMR_CFG_PLL12_FREQ_CTRL1  | 0068 C034h              |
| C038h    |       32 | MAIN_PLL_MMR_CFG_PLL12_DIV_CTRL    | 0068 C038h              |
| C040h    |       32 | MAIN_PLL_MMR_CFG_PLL12_SS_CTRL     | 0068 C040h              |
| C044h    |       32 | MAIN_PLL_MMR_CFG_PLL12_SS_SPREAD   | 0068 C044h              |
| C060h    |       32 | MAIN_PLL_MMR_CFG_PLL12_CAL_CTRL    | 0068 C060h              |
| C064h    |       32 | MAIN_PLL_MMR_CFG_PLL12_CAL_STAT    | 0068 C064h              |
| C080h    |       32 | MAIN_PLL_MMR_CFG_PLL12_HSDIV_CTRL0 | 0068 C080h              |
| F000h    |       32 | MAIN_PLL_MMR_CFG_PLL15_PID         | 0068 F000h              |
| F008h    |       32 | MAIN_PLL_MMR_CFG_PLL15_CFG         | 0068 F008h              |
| F010h    |       32 | MAIN_PLL_MMR_CFG_PLL15_LOCKKEY0    | 0068 F010h              |
| F014h    |       32 | MAIN_PLL_MMR_CFG_PLL15_LOCKKEY1    | 0068 F014h              |
| F020h    |       32 | MAIN_PLL_MMR_CFG_PLL15_CTRL        | 0068 F020h              |
| F024h    |       32 | MAIN_PLL_MMR_CFG_PLL15_STAT        | 0068 F024h              |
| F030h    |       32 | MAIN_PLL_MMR_CFG_PLL15_FREQ_CTRL0  | 0068 F030h              |
| F034h    |       32 | MAIN_PLL_MMR_CFG_PLL15_FREQ_CTRL1  | 0068 F034h              |
| F038h    |       32 | MAIN_PLL_MMR_CFG_PLL15_DIV_CTRL    | 0068 F038h              |
| F040h    |       32 | MAIN_PLL_MMR_CFG_PLL15_SS_CTRL     | 0068 F040h              |
| F044h    |       32 | MAIN_PLL_MMR_CFG_PLL15_SS_SPREAD   | 0068 F044h              |
| F060h    |       32 | MAIN_PLL_MMR_CFG_PLL15_CAL_CTRL    | 0068 F060h              |
| F064h    |       32 | MAIN_PLL_MMR_CFG_PLL15_CAL_STAT    | 0068 F064h              |
| F080h    |       32 | MAIN_PLL_MMR_CFG_PLL15_HSDIV_CTRL0 | 0068 F080h              |
| F084h    |       32 | MAIN_PLL_MMR_CFG_PLL15_HSDIV_CTRL1 | 0068 F084h              |
| 10000h   |       32 | MAIN_PLL_MMR_CFG_PLL16_PID         | 0069 0000h              |
| 10008h   |       32 | MAIN_PLL_MMR_CFG_PLL16_CFG         | 0069 0008h              |
| 10010h   |       32 | MAIN_PLL_MMR_CFG_PLL16_LOCKKEY0    | 0069 0010h              |
| 10014h   |       32 | MAIN_PLL_MMR_CFG_PLL16_LOCKKEY1    | 0069 0014h              |
| 10020h   |       32 | MAIN_PLL_MMR_CFG_PLL16_CTRL        | 0069 0020h              |
| 10024h   |       32 | MAIN_PLL_MMR_CFG_PLL16_STAT        | 0069 0024h              |
| 10030h   |       32 | MAIN_PLL_MMR_CFG_PLL16_FREQ_CTRL0  | 0069 0030h              |
| 10034h   |       32 | MAIN_PLL_MMR_CFG_PLL16_FREQ_CTRL1  | 0069 0034h              |
| 10038h   |       32 | MAIN_PLL_MMR_CFG_PLL16_DIV_CTRL    | 0069 0038h              |
| 10040h   |       32 | MAIN_PLL_MMR_CFG_PLL16_SS_CTRL     | 0069 0040h              |
| 10044h   |       32 | MAIN_PLL_MMR_CFG_PLL16_SS_SPREAD   | 0069 0044h              |
| 10060h   |       32 | MAIN_PLL_MMR_CFG_PLL16_CAL_CTRL    | 0069 0060h              |
| 10064h   |       32 | MAIN_PLL_MMR_CFG_PLL16_CAL_STAT    | 0069 0064h              |
| 10080h   |       32 | MAIN_PLL_MMR_CFG_PLL16_HSDIV_CTRL0 | 0069 0080h              |
| 11000h   |       32 | MAIN_PLL_MMR_CFG_PLL17_PID         | 0069 1000h              |
| 11008h   |       32 | MAIN_PLL_MMR_CFG_PLL17_CFG         | 0069 1008h              |
| 11010h   |       32 | MAIN_PLL_MMR_CFG_PLL17_LOCKKEY0    | 0069 1010h              |
| 11014h   |       32 | MAIN_PLL_MMR_CFG_PLL17_LOCKKEY1    | 0069 1014h              |
| 11020h   |       32 | MAIN_PLL_MMR_CFG_PLL17_CTRL        | 0069 1020h              |

<!-- image -->

## Table 14-5975. MAIN\_PLL\_MMR\_CFG Registers, Base Address=0068 0000h, Length=131072 (continued)

| Offset   |   Length | Register Name                      | PLL0 Physical Address   |
|----------|----------|------------------------------------|-------------------------|
| 11024h   |       32 | MAIN_PLL_MMR_CFG_PLL17_STAT        | 0069 1024h              |
| 11030h   |       32 | MAIN_PLL_MMR_CFG_PLL17_FREQ_CTRL0  | 0069 1030h              |
| 11034h   |       32 | MAIN_PLL_MMR_CFG_PLL17_FREQ_CTRL1  | 0069 1034h              |
| 11038h   |       32 | MAIN_PLL_MMR_CFG_PLL17_DIV_CTRL    | 0069 1038h              |
| 11040h   |       32 | MAIN_PLL_MMR_CFG_PLL17_SS_CTRL     | 0069 1040h              |
| 11044h   |       32 | MAIN_PLL_MMR_CFG_PLL17_SS_SPREAD   | 0069 1044h              |
| 11060h   |       32 | MAIN_PLL_MMR_CFG_PLL17_CAL_CTRL    | 0069 1060h              |
| 11064h   |       32 | MAIN_PLL_MMR_CFG_PLL17_CAL_STAT    | 0069 1064h              |
| 11080h   |       32 | MAIN_PLL_MMR_CFG_PLL17_HSDIV_CTRL0 | 0069 1080h              |

14.2.3.1.2 main\_pll\_mmr Registers

main\_pll\_mmr Registers

## 14.2.3.1.2.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_PID Register

## 14.2.3.1.2.1.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_PID Register (Offset = 0h) [reset = 61801001h]

Peripheral Identification Register

Return to Summary Table

Table 14-5976. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0000h         |

## Figure 14-2963. MAIN\_PLL\_MMR\_CFG\_PLL0\_PID Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SCHEME | SCHEME | BU     | BU     | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 1h     | 1h     | 2h     | 2h     | 180h   | 180h   | 180h   | 180h   |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| MISC   | MISC   | MISC   | MISC   | MISC   | MAJOR  | MAJOR  | MAJOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 2h     | 2h     | 2h     | 2h     | 2h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CUSTOM | CUSTOM | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 1h     | 1h     | 1h     | 1h     | 1h     | 1h     |

## Table 14-5977. MAIN\_PLL\_MMR\_CFG\_PLL0\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID follows new scheme Reset Source: sys_por_arst_rst_n       |
| 29:28 | BU      | R      | 2h      | Business Unit - Processors Reset Source: sys_por_arst_rst_n   |
| 27:16 | MODULE  | R      | 180h    | Module functional identifier Reset Source: sys_por_arst_rst_n |
| 15:11 | MISC    | R      | 2h      | Misc revision number Reset Source: sys_por_arst_rst_n         |
| 10:8  | MAJOR   | R      | 0h      | Major revision number Reset Source: sys_por_arst_rst_n        |
| 7:6   | CUSTOM  | R      | 0h      | custom revision number Reset Source: sys_por_arst_rst_n       |
| 5:0   | MINOR   | R      | 1h      | Minor revision number Reset Source: sys_por_arst_rst_n        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.2 MAIN\_PLL\_MMR\_CFG\_PLL0\_CFG Register

## 14.2.3.1.2.2.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_CFG Register (Offset = 8h) [reset = 3FF0801h]

pll MMR Configuration

Return to Summary Table

## Table 14-5978. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0008h         |

## Figure 14-2964. MAIN\_PLL\_MMR\_CFG\_PLL0\_CFG Name Register

| 31          | 30          | 29          | 28          | 27                        | 26          | 25          | 24              |
|-------------|-------------|-------------|-------------|---------------------------|-------------|-------------|-----------------|
| HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT               | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT     |
| 22          | 22          | 22          | 22          | 22                        | 22          | 22          | 22              |
| 21          | 21          | 21          | 21          | 21                        | 21          | 21          | 21              |
| 23 20 15    | 19          | 18          | 17          | 16                        | HSDIV_PRSNT | 14          | R 3FFh 13       |
| 12          | 12          | 12          | 12          | 12                        | 12          | 12          | 12              |
| 11          | 11          | 11          | 11          | 11                        | 11          | 11          | 11              |
| 10          | 10          | 10          | 10          | 10                        | 10          | 10          | 10              |
| 9           | 8           | RESERVED 0h | NONE        | RESERVED SSM_WVTBL NONE R | 0h          | 0h          | SSM_TYPE R 1h 7 |
| 6           | 6           | 6           | 5           | 2 0                       | 4           | 4           | 3               |
|             |             | NONE        |             |                           | 1           | 1           | R               |
|             |             |             | 0h          | 0h                        | 1h          | 1h          |                 |

## Table 14-5979. MAIN\_PLL\_MMR\_CFG\_PLL0\_CFG Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | HSDIV_PRSNT | R      | 3FFh    | High Speed Divider Presence Each bit Indicates the presence of High Speed dividers 0-15. By definition HSDIV[4:0] are connected the PLL FOUTVCO output clock and HSDIV[15:5] are connected to the PLL FOUTPOSTDIV output clock Reset Source: sys_por_arst_rst_n |
| 15:13 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 12:11 | SSM_TYPE    | R      | 1h      | Spread spectrum module presence Field values (Others are reserved): 2'b00 - SSM is not present 2'b01 - SSM is present 2'b10 - Reserved 2'b11 - Reserved Reset Source: sys_por_arst_rst_n                                                                        |
| 10:9  | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 8     | SSM_WVTBL   | R      | 0h      | Spread spectrum wave table presence 1'b0 - SSM Wave table is not present 1'b1 - SSM Wave table is present Reset Source: sys_por_arst_rst_n                                                                                                                      |
| 7:2   | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |

<!-- image -->

## Table 14-5979. MAIN\_PLL\_MMR\_CFG\_PLL0\_CFG Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1:0   | PLL_TYPE | R      | 1h      | Indicates PLL type Field values (Others are reserved): 2'b00 - Fractional PLL 2'b01 - FractionalF PLL 2'b10 - De-Skew PLL Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.3 MAIN\_PLL\_MMR\_CFG\_PLL0\_LOCKKEY0 Register

## 14.2.3.1.2.3.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_LOCKKEY0 Register (Offset = 10h) [reset = 0h]

PLL0\_LOCKKEY0 - PLL0 Lock Key 0 Register

Return to Summary Table

## Table 14-5980. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0010h         |

## Figure 14-2965. MAIN\_PLL\_MMR\_CFG\_PLL0\_LOCKKEY0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24       |
|------|------|------|------|------|------|------|----------|
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16       |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8        |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0        |
|      |      |      | KEY  |      |      |      | UNLOCKED |
|      |      |      | R/W  |      |      |      | R        |
|      |      |      | 0h   |      |      |      | 0h       |

## Table 14-5981. MAIN\_PLL\_MMR\_CFG\_PLL0\_LOCKKEY0 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | KEY      | R/W    | 0h      | Write the kick0 unlock value followed by the kick1 unlock value to unlock the write-protected Partition0 registers Reset Source: srst_n               |
| 0     | UNLOCKED | R      | 0h      | Unlock status. When set, indicates that the proper unlock sequence has been performed and the partition is unlocked for Writing. Reset Source: srst_n |

## 14.2.3.1.2.4 MAIN\_PLL\_MMR\_CFG\_PLL0\_LOCKKEY1 Register

## 14.2.3.1.2.4.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_LOCKKEY1 Register (Offset = 14h) [reset = 0h]

PLL0\_LOCKKEY1 - PLL0 Lock Key 1 RegisterAddr

Return to Summary Table

## Table 14-5982. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0014h         |

## Figure 14-2966. MAIN\_PLL\_MMR\_CFG\_PLL0\_LOCKKEY1 Name Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-5983. MAIN\_PLL\_MMR\_CFG\_PLL0\_LOCKKEY1 Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                       |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | LOCKKEY1_VAL | R/W    | 0h      | Write the kick1 unlock value after the kick0 unlock value to unlock the write-protected Partition0 registers Reset Source: srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.5 MAIN\_PLL\_MMR\_CFG\_PLL0\_CTRL Register

## 14.2.3.1.2.5.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_CTRL Register (Offset = 20h) [reset = 80010011h]

PLL0\_CTRL - PLL0 Control

Return to Summary Table

## Table 14-5984. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0020h         |

Figure 14-2967. MAIN\_PLL\_MMR\_CFG\_PLL0\_CTRL Name Register

| 31        | 30       | 29         | 28              | 27       | 26       | 25       | 24               |
|-----------|----------|------------|-----------------|----------|----------|----------|------------------|
| BYPASS_EN | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | RESERVED         |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | NONE             |
| 1h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 23        | 22       | 21         | 20              | 19       | 18       | 17       | 16               |
| RESERVED  | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | BYP_ON_LOC KLOSS |
| NONE      | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 1h               |
| 15        | 14       | 13         | 12              | 11       | 10       | 9        | 8                |
| PLL_EN    | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | INTL_BYP_EN      |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 7         | 6        | 5          | 4               | 3        | 2        | 1        | 0                |
| RESERVED  | RESERVED | CLK_4PH_EN | CLK_POSTDIV _EN | RESERVED | RESERVED | DSM_EN   | DAC_EN           |
| NONE      | NONE     | R/W        | R/W             | NONE     | NONE     | R/W      | R/W              |
| 0h        | 0h       | 0h         | 1h              | 0h       | 0h       | 0h       | 1h               |

## Table 14-5985. MAIN\_PLL\_MMR\_CFG\_PLL0\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                      |
|-------|-----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass enable. This controls the glitch-free bypass mux. The bypass_en bit should be set prior tomaking any changes to the PLL settings. 1'b0 - Synchronously select PLL and associated HSDIV clock outputs 1'b1 - Synchronously select the reference clock for all PLL and HSDIV clock outputs Reset Source: sys_por_arst_rst_n |
| 30:17 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |
| 16    | BYP_ON_LOCKLOSS | R/W    | 1h      | Bypass on loss of PLL lock. This bit controls the PLL bypass mux to automatically switch the clock source to the reference clock when the PLL losses lock. 1'b0 - Do not automatically switch to ref clock source on PLL lock loss 1'b1 - Switch to ref clock source when PLL losses lock Reset Source: sys_por_arst_rst_n       |
| 15    | PLL_EN          | R/W    | 0h      | PLL enable 1'b0 - PLL is disabled 1'b1 - PLL is enabled Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                         |
| 14:9  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

## Table 14-5985. MAIN\_PLL\_MMR\_CFG\_PLL0\_CTRL Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                     |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | INTL_BYP_EN    | R/W    | 0h      | PLL internal bypass enable. This is an asynchronous mux which can produce glitches on the outputclocks during switching. 1'b0 - Output clocks are derived from the VCO clock 1'b1 - Output clocks are derived from the FREF reference clock Reset Source: sys_por_arst_rst_n                    |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 5     | CLK_4PH_EN     | R/W    | 0h      | Enable 4-phase clock generator. This bit is ignored if clk_postdiv_en=0 1'b0 - 4-phase dividers disabled. FOUT1PHx and FOUTn clocks are held low. 1'b1 - 4-phase dividers enabled. FOUT1PH0/90/180/270 and FOUT2, FOUT3, FOUT4 clocks are enabled. Reset Source: sys_por_arst_rst_n             |
| 4     | CLK_POSTDIV_EN | R/W    | 1h      | Post divide CLK enable 1'b0 - Post divide powered down. FOUTPOSTDIV and all auxiliary PLL clocks (4-ohase and synchronous divided clocks) are held low 1'b1 - Post divide enabled. FOUTPOSTDIV, 4-phase and synchronous clocks are enabled. Reset Source: sys_por_arst_rst_n                    |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 1     | DSM_EN         | R/W    | 0h      | Delta-Sigma modulator enable 1'b0 - Delta-Sigma modulator is disabled (use integer divide mode) 1'b1 - Delta-Sigma modulator is enabled (use fractional divide mode) Reset Source: sys_por_arst_rst_n                                                                                           |
| 0     | DAC_EN         | R/W    | 1h      | Enable fractional noise canceling DAC This bit has no function (DAC is always disabled) in integer divide mode (when dsm_en=0) 1'b0 - Fractional NC DAC is disabled (for Test modes only) 1'b1 - Fractional NC DAC is enabled (ignored in integer divide mode) Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.6 MAIN\_PLL\_MMR\_CFG\_PLL0\_STAT Register

## 14.2.3.1.2.6.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_STAT Register (Offset = 24h) [reset = 0h]

PLL0\_STAT - PLL0 Status

Return to Summary Table

## Table 14-5986. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0024h         |

## Figure 14-2968. MAIN\_PLL\_MMR\_CFG\_PLL0\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | LOCK     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5987. MAIN\_PLL\_MMR\_CFG\_PLL0\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                |
| 0     | LOCK     | R      | 0h      | PLL lock status. Software should wait for lock to be asserted before clearing the PLL_CTRL_bypass_en bit 1'b0 - PLL is not locked 1'b1 - PLL is locked Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.7 MAIN\_PLL\_MMR\_CFG\_PLL0\_FREQ\_CTRL0 Register

## 14.2.3.1.2.7.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_FREQ\_CTRL0 Register (Offset = 30h) [reset = 10h]

PLL0\_FREQ\_CTRL0 - PLL0 Frequency Control 0 Register

Return to Summary Table

## Table 14-5988. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0030h         |

## Figure 14-2969. MAIN\_PLL\_MMR\_CFG\_PLL0\_FREQ\_CTRL0 Name Register

| 31        | 30       | 29                  | 28       | 27       | 26       | 25         | 24       |
|-----------|----------|---------------------|----------|----------|----------|------------|----------|
| RESERVED  | RESERVED | RESERVED            | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22        | 22       | 22                  | 22       | 22       | 22       | 22         | 22       |
| 21        | 21       | 21                  | 21       | 21       | 21       | 21         | 21       |
| 23 20 15  | 19       | 18                  | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12        | 12       | 12                  | 12       | 12       | 12       | 12         | 12       |
| 11        | 11       | 11                  | 11       | 11       | 11       | 11         | 11       |
| 10        | 10       | 10                  | 10       | 10       | 10       | 10         | 10       |
| 9 NONE 0h | 8        | RESERVED FB_DIV_INT | R/W 10h  | 7        | 6        | 5          | 4 0      |
| 3         | 3        | 3                   | 3        | 3        | 3        | 3          | 3        |
|           |          |                     |          | 2        | 2        | 2          | 2        |
|           |          |                     |          | 1        | 1        | 1          | 1        |
| 10h       |          |                     |          |          |          |            |          |

## Table 14-5989. MAIN\_PLL\_MMR\_CFG\_PLL0\_FREQ\_CTRL0 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                 |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                    |
| 11:0  | FB_DIV_INT | R/W    | 10h     | PLL feedback divider (integer portion) In Integer mode values of 16 - 3200 (dec) are supported. In Fractional mode values of 20 to 320 are supported. 12'h010 - Divide by 16 12'h011 - Divide by 17 : 12'h140 - Divide by 320 : 12'hC80 - Divide by 3200 12'hC81 - 12'hFFF - Not supported Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.8 MAIN\_PLL\_MMR\_CFG\_PLL0\_FREQ\_CTRL1 Register

## 14.2.3.1.2.8.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_FREQ\_CTRL1 Register (Offset = 34h) [reset = 0h]

PLL0\_FREQ\_CTRL1 - PLL0 Frequency Control 1 Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0034h         |

## Table 14-5990. Instance Table

## Figure 14-2970. MAIN\_PLL\_MMR\_CFG\_PLL0\_FREQ\_CTRL1 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-5991. MAIN\_PLL\_MMR\_CFG\_PLL0\_FREQ\_CTRL1 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                        |
| 23:0  | FB_DIV_FRAC | R/W    | 0h      | PLL feedback divider (fractional portion) Supports values of 0 to 0.999999940395. The total feedback divide value is (fb_div_int + fb_div_frac / (2^24)) 24'h000000 - 0 24'h000001 - .000000059605 (1/(2^24)) 24'h000002 - .000000119209 (2/(2^24)) : 24'h800000 - .500000000000 : 24'hFFFFFF - .999999940395 (1677215/(2^24)) Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.9 MAIN\_PLL\_MMR\_CFG\_PLL0\_DIV\_CTRL Register

## 14.2.3.1.2.9.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_DIV\_CTRL Register (Offset = 38h) [reset = 1020001h]

PLL0\_DIV\_CTRL - PLL0 Output Clock Divider Register

Return to Summary Table

## Table 14-5992. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0038h         |

## Figure 14-2971. MAIN\_PLL\_MMR\_CFG\_PLL0\_DIV\_CTRL Name Register

| 31       | 30       | 29       | 28       | 27      | 26      | 25        |   24 |
|----------|----------|----------|----------|---------|---------|-----------|------|
|          |          | RESERVED |          |         |         | POST_DIV2 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 1h        |      |
| 23       | 22       | 21       | 20       | 19      | 18      | 17        |   16 |
|          |          | RESERVED |          |         |         | POST_DIV1 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 2h        |      |
| 15       | 14       | 13       | 12       | 11      | 10      | 9         |    8 |
|          |          |          | RESERVED |         |         |           |      |
|          |          |          | NONE     |         |         |           |      |
|          |          |          | 0h       |         |         |           |      |
| 7        | 6        | 5        | 4        | 3       | 2       | 1         |    0 |
| RESERVED | RESERVED |          | REF_DIV  | REF_DIV | REF_DIV |           |      |
| NONE     | NONE     |          | R/W      | R/W     | R/W     |           |      |
| 0h       | 0h       |          | 1h       | 1h      | 1h      |           |      |

## Table 14-5993. MAIN\_PLL\_MMR\_CFG\_PLL0\_DIV\_CTRL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:27 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 26:24 | POST_DIV2 | R/W    | 1h      | Secondary post divider. Supports values of 1-7 Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                                                                                                                      |
| 23:19 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 18:16 | POST_DIV1 | R/W    | 2h      | Primary post divider. To ensure correct operation, post_div1 must always be programmed to a value equal to or greater that post_div2. Supports values of 1-7i Field values (Others are reserved): 3'b000 - Reserved (do not use) 3'b001 - Divide by 1 3'b010 - Divide by 2 3'b011 - Divide by 3 3'b100 - Divide by 4 3'b101 - Divide by 5 3'b110 - Divide by 6 3'b111 - Divide by 7 Reset Source: sys_por_arst_rst_n |
| 15:6  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

<!-- image -->

## Table 14-5993. MAIN\_PLL\_MMR\_CFG\_PLL0\_DIV\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:0   | REF_DIV | R/W    | 1h      | Reference clock pre-divider. Supports values of 1-63 6'b000000 - Reserved /(do not use/) 6'b000001 - Divide by 1 6'b000010 - Divide by 2 : 6'b111111 - Divide by 63 Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.10 MAIN\_PLL\_MMR\_CFG\_PLL0\_SS\_CTRL Register

## 14.2.3.1.2.10.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_SS\_CTRL Register (Offset = 40h) [reset = 80000000h]

PLL\_SS\_CTRL register for pll0

Return to Summary Table

## Table 14-5994. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0040h         |

## Figure 14-2972. MAIN\_PLL\_MMR\_CFG\_PLL0\_SS\_CTRL Name Register

| 31        | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| BYPASS_EN | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | R/W             | R/W             |
| 1h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 23        | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
|           | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | RESERVED        | RESERVED        |
|           | R/W             | R/W             | R/W             | R/W             | R/W             | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 15        | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| RESET     | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7         | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
|           | RESERVED        |                 | DOWNSPREA D_EN  |                 | RESERVED        |                 | WAVE_SEL        |
|           | NONE            |                 | R/W             |                 | NONE            |                 | R/W             |
|           | 0h              |                 | 0h              |                 | 0h              |                 | 0h              |

## Table 14-5995. MAIN\_PLL\_MMR\_CFG\_PLL0\_SS\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                    |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass the SS modulator. 1'b0 - Spread spectrum modulation is enabled 1'b1 - SSMOD is bypassed. No modulation of PLL frequency Reset Source: sys_por_arst_rst_n                                |
| 30:26 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 25:18 | WV_TBLE_MAXADDR | R/W    | 0h      | Wave table max address. Indicates the maximum number of address bits used to access the external wave table. These bits are not used if PLL_CFG_ssm_wvtbl = 0 Reset Source: sys_por_arst_rst_n |
| 17:16 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 15    | RESET           | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in reset Reset Source: sys_por_arst_rst_n                                                                                                        |
| 14:5  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 4     | DOWNSPREAD_EN   | R/W    | 0h      | Selects center spread or down spread clock variance 1'b0 - Center spread 1'b1 - Down spread Reset Source: sys_por_arst_rst_n                                                                   |
| 3:1   | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-5995. MAIN\_PLL\_MMR\_CFG\_PLL0\_SS\_CTRL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | WAVE_SEL | R/W    | 0h      | Wave pattern select External wave table should only be selected if PLL_CFG_ssm_wvtbl = 1 Field values (Others are reserved): 1'b0 - Use 128 point triangle wave table 1'b1 - Use external wave table Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.11 MAIN\_PLL\_MMR\_CFG\_PLL0\_SS\_SPREAD Register

## 14.2.3.1.2.11.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_SS\_SPREAD Register (Offset = 44h) [reset = 10001h]

PLL\_SS\_SPREAD register for pll0

Return to Summary Table

## Table 14-5996. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0044h         |

Figure 14-2973. MAIN\_PLL\_MMR\_CFG\_PLL0\_SS\_SPREAD Name Register

| 31          | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22          | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21          | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE  | 19       | 18               | 17       | 16       | RESERVED | MOD_DIV  | R/W      |
| 0h          | 0h       | 0h               | 0h       |          | 15       | 15       | 15       |
| 13          |          |                  |          | 14       |          |          | 10 8     |
|             |          |                  |          | 12       | 11       | 11       | 11       |
|             | 9        | RESERVED NONE 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2           | 2        | 2                | 2        | 2        | 2        | 2        | 2        |
| 1           | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED |          |          |          |
| SPREAD NONE |          |                  |          | R/W      |          | 0h       |          |
|             |          |                  | 1h       |          |          |          |          |

## Table 14-5997. MAIN\_PLL\_MMR\_CFG\_PLL0\_SS\_SPREAD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 19:16 | MOD_DIV  | R/W    | 1h      | Input clock divider. This divider sets the modulation frequency. Supports divide values of 1-15 Reset Source: sys_por_arst_rst_n                                                                |
| 15:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 4:0   | SPREAD   | R/W    | 1h      | Sets the spread modulation depth. The depth is spread*0.1% 5'b00000 - Reserved (don't use) 5'b00001 - 0.1% 5'b00010 - 0.2% : 5'b10000 - 1.6% : 5'b11111 - 3.1% Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.12 MAIN\_PLL\_MMR\_CFG\_PLL0\_CAL\_CTRL Register

## 14.2.3.1.2.12.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_CAL\_CTRL Register (Offset = 60h) [reset = 20000h]

PLL0\_CAL\_CTRL - PLL0 Calibration Control Register

Return to Summary Table

Table 14-5998. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0060h         |

## Figure 14-2974. MAIN\_PLL\_MMR\_CFG\_PLL0\_CAL\_CTRL Name Register

| 31      | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|---------|----------|----------|----------|----------|----------|----------|----------|
| CAL_EN  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23      | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|         | RESERVED |          | FAST_CAL | RESERVED | CAL_CNT  | CAL_CNT  | CAL_CNT  |
|         | NONE     |          | R/W      | NONE     | R/W      | R/W      | R/W      |
|         | 0h       |          | 0h       | 0h       | 2h       | 2h       | 2h       |
| 15      | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CAL_BYP | RESERVED | RESERVED | RESERVED | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | NONE     | NONE     | NONE     | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7       | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CAL_IN  | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5999. MAIN\_PLL\_MMR\_CFG\_PLL0\_CAL\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_EN   | R/W    | 0h      | Calibration enable to actively adjust for input skew 1'b0 - Disabled. Static phase offset determined by analog matching only 1'b1 - Enabled. Static phase offset adjusted by phase sensing at input Reset Source: sys_por_arst_rst_n |
| 30:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 20    | FAST_CAL | R/W    | 0h      | Fast calibration enabled 1'b0 - Normal operation 1'b1 - Used for initial calibration if initial value is not already known Reset Source: sys_por_arst_rst_n                                                                          |
| 19    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 18:16 | CAL_CNT  | R/W    | 2h      | Calibration loop programmable counter. Selects the number of PFD edges to wait after each calibration step defined by 2**cal_cnt Reset Source: sys_por_arst_rst_n                                                                    |
| 15    | CAL_BYP  | R/W    | 0h      | Calibration bypass 1'b0 - Use the calibration output to set the phase correction 1'b1 - Use the cal_in input value to set the phase correction Reset Source: sys_por_arst_rst_n                                                      |
| 14:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |

<!-- image -->

## Table 14-5999. MAIN\_PLL\_MMR\_CFG\_PLL0\_CAL\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:0  | CAL_IN  | R/W    | 0h      | Calibration input When cal_byp is 1'b0, this represents the initial condition for calibration. When cal_byp is 1'b1, this is the override value for calibration. Value is a signed integer with positive values delaying the faster path reset and negative values delaying the slower path reset. Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.13 MAIN\_PLL\_MMR\_CFG\_PLL0\_CAL\_STAT Register

## 14.2.3.1.2.13.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_CAL\_STAT Register (Offset = 64h) [reset = 0h]

PLL0\_CAL\_STAT - PLL0 Calibration Status Register

Return to Summary Table

Table 14-6000. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0064h         |

## Figure 14-2975. MAIN\_PLL\_MMR\_CFG\_PLL0\_CAL\_STAT Name Register

| 31       | 30       | 29       | 28      | 27       | 26       | 25       | 24      |
|----------|----------|----------|---------|----------|----------|----------|---------|
| CAL_LOCK |          |          |         | RESERVED |          |          |         |
| R        |          |          |         | NONE     |          |          |         |
| 0h       |          |          |         | 0h       |          |          |         |
| 23       | 22       | 21       | 20      | 19       | 18       | 17       | 16      |
| RESERVED | RESERVED | RESERVED |         | LOCK_CNT | LOCK_CNT | LOCK_CNT |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 15       | 14       | 13       | 12      | 11       | 10       | 9        | 8       |
| RESERVED | RESERVED | RESERVED |         | CAL_OUT  | CAL_OUT  | CAL_OUT  |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 7        | 6        | 5        | 4       | 3        | 2        | 1        | 0       |
| CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT | CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT |
| R        | R        | R        | R       | R        | R        | R        | R       |
| 0h       | 0h       | 0h       | 0h      | 0h       | 0h       | 0h       | 0h      |

## Table 14-6001. MAIN\_PLL\_MMR\_CFG\_PLL0\_CAL\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_LOCK | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 30:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 19:16 | LOCK_CNT | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 15:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 11:0  | CAL_OUT  | R      | 0h      | Output of the calibration block if cal_byp = 1'b0. If cal_byp = 1'b1 it is a buffer version of cal_in[11:0]. Can be used to read the phase calibration state to for later use as an override value to bypass skew calibration Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.14 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL0 Register

## 14.2.3.1.2.14.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL0 Register (Offset = 80h) [reset = 0h]

HSDIV\_CTRL0 register for pll0

Return to Summary Table

## Table 14-6002. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0080h         |

Figure 14-2976. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL0 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6003. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.15 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL1 Register

## 14.2.3.1.2.15.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL1 Register (Offset = 84h) [reset = 0h]

HSDIV\_CTRL1 register for pll0

Return to Summary Table

## Table 14-6004. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0084h         |

## Figure 14-2977. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL1 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6005. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL1 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.16 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL2 Register

## 14.2.3.1.2.16.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL2 Register (Offset = 88h) [reset = 0h]

HSDIV\_CTRL2 register for pll0

Return to Summary Table

## Table 14-6006. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0088h         |

Figure 14-2978. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL2 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6007. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.17 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL3 Register

## 14.2.3.1.2.17.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL3 Register (Offset = 8Ch) [reset = 0h]

HSDIV\_CTRL3 register for pll0

Return to Summary Table

## Table 14-6008. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 008Ch         |

## Figure 14-2979. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL3 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6009. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL3 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.18 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL4 Register

## 14.2.3.1.2.18.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL4 Register (Offset = 90h) [reset = 0h]

HSDIV\_CTRL4 register for pll0

Return to Summary Table

## Table 14-6010. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0090h         |

Figure 14-2980. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL4 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6011. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL4 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.19 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL5 Register

## 14.2.3.1.2.19.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL5 Register (Offset = 94h) [reset = 0h]

HSDIV\_CTRL5 register for pll0

Return to Summary Table

## Table 14-6012. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0094h         |

## Figure 14-2981. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL5 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6013. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL5 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.20 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL6 Register

## 14.2.3.1.2.20.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL6 Register (Offset = 98h) [reset = 0h]

HSDIV\_CTRL6 register for pll0

Return to Summary Table

## Table 14-6014. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 0098h         |

Figure 14-2982. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL6 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6015. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL6 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.21 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL7 Register

## 14.2.3.1.2.21.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL7 Register (Offset = 9Ch) [reset = 0h]

HSDIV\_CTRL7 register for pll0

Return to Summary Table

## Table 14-6016. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 009Ch         |

## Figure 14-2983. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL7 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6017. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL7 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.22 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL8 Register

## 14.2.3.1.2.22.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL8 Register (Offset = A0h) [reset = 0h]

HSDIV\_CTRL8 register for pll0

Return to Summary Table

## Table 14-6018. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 00A0h         |

Figure 14-2984. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL8 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6019. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL8 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.23 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL9 Register

## 14.2.3.1.2.23.1 MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL9 Register (Offset = A4h) [reset = 0h]

HSDIV\_CTRL9 register for pll0

Return to Summary Table

## Table 14-6020. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 00A4h         |

## Figure 14-2985. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL9 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6021. MAIN\_PLL\_MMR\_CFG\_PLL0\_HSDIV\_CTRL9 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.24 MAIN\_PLL\_MMR\_CFG\_PLL1\_PID Register

## 14.2.3.1.2.24.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_PID Register (Offset = 1000h) [reset = 61801001h]

Peripheral Identification Register

Return to Summary Table

## Table 14-6022. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1000h         |

## Figure 14-2986. MAIN\_PLL\_MMR\_CFG\_PLL1\_PID Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SCHEME | SCHEME | BU     | BU     | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 1h     | 1h     | 2h     | 2h     | 180h   | 180h   | 180h   | 180h   |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| MISC   | MISC   | MISC   | MISC   | MISC   | MAJOR  | MAJOR  | MAJOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 2h     | 2h     | 2h     | 2h     | 2h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CUSTOM | CUSTOM | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 1h     | 1h     | 1h     | 1h     | 1h     | 1h     |

## Table 14-6023. MAIN\_PLL\_MMR\_CFG\_PLL1\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID follows new scheme Reset Source: sys_por_arst_rst_n       |
| 29:28 | BU      | R      | 2h      | Business Unit - Processors Reset Source: sys_por_arst_rst_n   |
| 27:16 | MODULE  | R      | 180h    | Module functional identifier Reset Source: sys_por_arst_rst_n |
| 15:11 | MISC    | R      | 2h      | Misc revision number Reset Source: sys_por_arst_rst_n         |
| 10:8  | MAJOR   | R      | 0h      | Major revision number Reset Source: sys_por_arst_rst_n        |
| 7:6   | CUSTOM  | R      | 0h      | custom revision number Reset Source: sys_por_arst_rst_n       |
| 5:0   | MINOR   | R      | 1h      | Minor revision number Reset Source: sys_por_arst_rst_n        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.25 MAIN\_PLL\_MMR\_CFG\_PLL1\_CFG Register

## 14.2.3.1.2.25.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_CFG Register (Offset = 1008h) [reset = 7F0801h]

pll MMR Configuration

Return to Summary Table

## Table 14-6024. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1008h         |

## Figure 14-2987. MAIN\_PLL\_MMR\_CFG\_PLL1\_CFG Name Register

| 31          | 30          | 29          | 28          | 27                        | 26          | 25          | 24              |
|-------------|-------------|-------------|-------------|---------------------------|-------------|-------------|-----------------|
| HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT               | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT     |
| 22          | 22          | 22          | 22          | 22                        | 22          | 22          | 22              |
| 21          | 21          | 21          | 21          | 21                        | 21          | 21          | 21              |
| 23 20 15    | 19          | 18          | 17          | 16                        | HSDIV_PRSNT | 14          | R 7Fh 13        |
| 12          | 12          | 12          | 12          | 12                        | 12          | 12          | 12              |
| 11          | 11          | 11          | 11          | 11                        | 11          | 11          | 11              |
| 10          | 10          | 10          | 10          | 10                        | 10          | 10          | 10              |
| 9           | 8           | RESERVED 0h | NONE        | RESERVED SSM_WVTBL NONE R | 0h          | 0h          | SSM_TYPE R 1h 7 |
| 6           | 6           | 6           | 5           | 2 0                       | 4           | 4           | 3               |
|             |             | NONE        |             |                           | 1           | 1           | R               |
|             |             |             | 0h          | 0h                        | 1h          | 1h          |                 |

## Table 14-6025. MAIN\_PLL\_MMR\_CFG\_PLL1\_CFG Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | HSDIV_PRSNT | R      | 7Fh     | High Speed Divider Presence Each bit Indicates the presence of High Speed dividers 0-15. By definition HSDIV[4:0] are connected the PLL FOUTVCO output clock and HSDIV[15:5] are connected to the PLL FOUTPOSTDIV output clock Reset Source: sys_por_arst_rst_n |
| 15:13 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 12:11 | SSM_TYPE    | R      | 1h      | Spread spectrum module presence Field values (Others are reserved): 2'b00 - SSM is not present 2'b01 - SSM is present 2'b10 - Reserved 2'b11 - Reserved Reset Source: sys_por_arst_rst_n                                                                        |
| 10:9  | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 8     | SSM_WVTBL   | R      | 0h      | Spread spectrum wave table presence 1'b0 - SSM Wave table is not present 1'b1 - SSM Wave table is present Reset Source: sys_por_arst_rst_n                                                                                                                      |
| 7:2   | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |

<!-- image -->

## Table 14-6025. MAIN\_PLL\_MMR\_CFG\_PLL1\_CFG Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1:0   | PLL_TYPE | R      | 1h      | Indicates PLL type Field values (Others are reserved): 2'b00 - Fractional PLL 2'b01 - FractionalF PLL 2'b10 - De-Skew PLL Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.26 MAIN\_PLL\_MMR\_CFG\_PLL1\_LOCKKEY0 Register

## 14.2.3.1.2.26.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_LOCKKEY0 Register (Offset = 1010h) [reset = 0h]

PLL1\_LOCKKEY0 - PLL1 Lock Key 0 Register

Return to Summary Table

## Table 14-6026. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1010h         |

## Figure 14-2988. MAIN\_PLL\_MMR\_CFG\_PLL1\_LOCKKEY0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24       |
|------|------|------|------|------|------|------|----------|
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16       |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8        |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0        |
|      |      |      | KEY  |      |      |      | UNLOCKED |
|      |      |      | R/W  |      |      |      | R        |
|      |      |      | 0h   |      |      |      | 0h       |

## Table 14-6027. MAIN\_PLL\_MMR\_CFG\_PLL1\_LOCKKEY0 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | KEY      | R/W    | 0h      | Write the kick0 unlock value followed by the kick1 unlock value to unlock the write-protected Partition1 registers Reset Source: srst_n               |
| 0     | UNLOCKED | R      | 0h      | Unlock status. When set, indicates that the proper unlock sequence has been performed and the partition is unlocked for Writing. Reset Source: srst_n |

## 14.2.3.1.2.27 MAIN\_PLL\_MMR\_CFG\_PLL1\_LOCKKEY1 Register

## 14.2.3.1.2.27.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_LOCKKEY1 Register (Offset = 1014h) [reset = 0h]

PLL1\_LOCKKEY1 - PLL1 Lock Key 1 RegisterAddr

Return to Summary Table

## Table 14-6028. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1014h         |

## Figure 14-2989. MAIN\_PLL\_MMR\_CFG\_PLL1\_LOCKKEY1 Name Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-6029. MAIN\_PLL\_MMR\_CFG\_PLL1\_LOCKKEY1 Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                       |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | LOCKKEY1_VAL | R/W    | 0h      | Write the kick1 unlock value after the kick0 unlock value to unlock the write-protected Partition1 registers Reset Source: srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.28 MAIN\_PLL\_MMR\_CFG\_PLL1\_CTRL Register

## 14.2.3.1.2.28.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_CTRL Register (Offset = 1020h) [reset = 80010011h]

PLL1\_CTRL - PLL1 Control

Return to Summary Table

## Table 14-6030. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1020h         |

Figure 14-2990. MAIN\_PLL\_MMR\_CFG\_PLL1\_CTRL Name Register

| 31        | 30       | 29         | 28              | 27       | 26       | 25       | 24               |
|-----------|----------|------------|-----------------|----------|----------|----------|------------------|
| BYPASS_EN | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | RESERVED         |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | NONE             |
| 1h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 23        | 22       | 21         | 20              | 19       | 18       | 17       | 16               |
| RESERVED  | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | BYP_ON_LOC KLOSS |
| NONE      | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 1h               |
| 15        | 14       | 13         | 12              | 11       | 10       | 9        | 8                |
| PLL_EN    | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | INTL_BYP_EN      |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 7         | 6        | 5          | 4               | 3        | 2        | 1        | 0                |
| RESERVED  | RESERVED | CLK_4PH_EN | CLK_POSTDIV _EN | RESERVED | RESERVED | DSM_EN   | DAC_EN           |
| NONE      | NONE     | R/W        | R/W             | NONE     | NONE     | R/W      | R/W              |
| 0h        | 0h       | 0h         | 1h              | 0h       | 0h       | 0h       | 1h               |

## Table 14-6031. MAIN\_PLL\_MMR\_CFG\_PLL1\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                      |
|-------|-----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass enable. This controls the glitch-free bypass mux. The bypass_en bit should be set prior tomaking any changes to the PLL settings. 1'b0 - Synchronously select PLL and associated HSDIV clock outputs 1'b1 - Synchronously select the reference clock for all PLL and HSDIV clock outputs Reset Source: sys_por_arst_rst_n |
| 30:17 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |
| 16    | BYP_ON_LOCKLOSS | R/W    | 1h      | Bypass on loss of PLL lock. This bit controls the PLL bypass mux to automatically switch the clock source to the reference clock when the PLL losses lock. 1'b0 - Do not automatically switch to ref clock source on PLL lock loss 1'b1 - Switch to ref clock source when PLL losses lock Reset Source: sys_por_arst_rst_n       |
| 15    | PLL_EN          | R/W    | 0h      | PLL enable 1'b0 - PLL is disabled 1'b1 - PLL is enabled Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                         |
| 14:9  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

## Table 14-6031. MAIN\_PLL\_MMR\_CFG\_PLL1\_CTRL Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                     |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | INTL_BYP_EN    | R/W    | 0h      | PLL internal bypass enable. This is an asynchronous mux which can produce glitches on the outputclocks during switching. 1'b0 - Output clocks are derived from the VCO clock 1'b1 - Output clocks are derived from the FREF reference clock Reset Source: sys_por_arst_rst_n                    |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 5     | CLK_4PH_EN     | R/W    | 0h      | Enable 4-phase clock generator. This bit is ignored if clk_postdiv_en=0 1'b0 - 4-phase dividers disabled. FOUT1PHx and FOUTn clocks are held low. 1'b1 - 4-phase dividers enabled. FOUT1PH0/90/180/270 and FOUT2, FOUT3, FOUT4 clocks are enabled. Reset Source: sys_por_arst_rst_n             |
| 4     | CLK_POSTDIV_EN | R/W    | 1h      | Post divide CLK enable 1'b0 - Post divide powered down. FOUTPOSTDIV and all auxiliary PLL clocks (4-ohase and synchronous divided clocks) are held low 1'b1 - Post divide enabled. FOUTPOSTDIV, 4-phase and synchronous clocks are enabled. Reset Source: sys_por_arst_rst_n                    |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 1     | DSM_EN         | R/W    | 0h      | Delta-Sigma modulator enable 1'b0 - Delta-Sigma modulator is disabled (use integer divide mode) 1'b1 - Delta-Sigma modulator is enabled (use fractional divide mode) Reset Source: sys_por_arst_rst_n                                                                                           |
| 0     | DAC_EN         | R/W    | 1h      | Enable fractional noise canceling DAC This bit has no function (DAC is always disabled) in integer divide mode (when dsm_en=0) 1'b0 - Fractional NC DAC is disabled (for Test modes only) 1'b1 - Fractional NC DAC is enabled (ignored in integer divide mode) Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.29 MAIN\_PLL\_MMR\_CFG\_PLL1\_STAT Register

## 14.2.3.1.2.29.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_STAT Register (Offset = 1024h) [reset = 0h]

PLL1\_STAT - PLL1 Status

Return to Summary Table

## Table 14-6032. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1024h         |

## Figure 14-2991. MAIN\_PLL\_MMR\_CFG\_PLL1\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | LOCK     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6033. MAIN\_PLL\_MMR\_CFG\_PLL1\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                |
| 0     | LOCK     | R      | 0h      | PLL lock status. Software should wait for lock to be asserted before clearing the PLL_CTRL_bypass_en bit 1'b0 - PLL is not locked 1'b1 - PLL is locked Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.30 MAIN\_PLL\_MMR\_CFG\_PLL1\_FREQ\_CTRL0 Register

## 14.2.3.1.2.30.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_FREQ\_CTRL0 Register (Offset = 1030h) [reset = 10h]

PLL0\_FREQ\_CTRL0 - PLL1 Frequency Control 1 Register

Return to Summary Table

## Table 14-6034. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1030h         |

## Figure 14-2992. MAIN\_PLL\_MMR\_CFG\_PLL1\_FREQ\_CTRL0 Name Register

| 31        | 30       | 29                  | 28       | 27       | 26       | 25         | 24       |
|-----------|----------|---------------------|----------|----------|----------|------------|----------|
| RESERVED  | RESERVED | RESERVED            | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22        | 22       | 22                  | 22       | 22       | 22       | 22         | 22       |
| 21        | 21       | 21                  | 21       | 21       | 21       | 21         | 21       |
| 23 20 15  | 19       | 18                  | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12        | 12       | 12                  | 12       | 12       | 12       | 12         | 12       |
| 11        | 11       | 11                  | 11       | 11       | 11       | 11         | 11       |
| 10        | 10       | 10                  | 10       | 10       | 10       | 10         | 10       |
| 9 NONE 0h | 8        | RESERVED FB_DIV_INT | R/W 10h  | 7        | 6        | 5          | 4 0      |
| 3         | 3        | 3                   | 3        | 3        | 3        | 3          | 3        |
|           |          |                     |          | 2        | 2        | 2          | 2        |
|           |          |                     |          | 1        | 1        | 1          | 1        |
| 10h       |          |                     |          |          |          |            |          |

## Table 14-6035. MAIN\_PLL\_MMR\_CFG\_PLL1\_FREQ\_CTRL0 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                 |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                    |
| 11:0  | FB_DIV_INT | R/W    | 10h     | PLL feedback divider (integer portion) In Integer mode values of 16 - 3200 (dec) are supported. In Fractional mode values of 20 to 320 are supported. 12'h010 - Divide by 16 12'h011 - Divide by 17 : 12'h140 - Divide by 320 : 12'hC80 - Divide by 3200 12'hC81 - 12'hFFF - Not supported Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.31 MAIN\_PLL\_MMR\_CFG\_PLL1\_FREQ\_CTRL1 Register

## 14.2.3.1.2.31.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_FREQ\_CTRL1 Register (Offset = 1034h) [reset = 0h]

PLL1\_FREQ\_CTRL1 - PLL0 Frequency Control 1 Register

Return to Summary Table

## Table 14-6036. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1034h         |

## Figure 14-2993. MAIN\_PLL\_MMR\_CFG\_PLL1\_FREQ\_CTRL1 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-6037. MAIN\_PLL\_MMR\_CFG\_PLL1\_FREQ\_CTRL1 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                        |
| 23:0  | FB_DIV_FRAC | R/W    | 0h      | PLL feedback divider (fractional portion) Supports values of 0 to 0.999999940395. The total feedback divide value is (fb_div_int + fb_div_frac / (2^24)) 24'h000000 - 0 24'h000001 - .000000059605 (1/(2^24)) 24'h000002 - .000000119209 (2/(2^24)) : 24'h800000 - .500000000000 : 24'hFFFFFF - .999999940395 (1677215/(2^24)) Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.32 MAIN\_PLL\_MMR\_CFG\_PLL1\_DIV\_CTRL Register

14.2.3.1.2.32.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_DIV\_CTRL Register (Offset = 1038h) [reset = 1020001h]

PLL1\_DIV\_CTRL - PLL1 Output Clock Divider Register

Return to Summary Table

## Table 14-6038. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1038h         |

## Figure 14-2994. MAIN\_PLL\_MMR\_CFG\_PLL1\_DIV\_CTRL Name Register

| 31       | 30       | 29       | 28       | 27      | 26      | 25        |   24 |
|----------|----------|----------|----------|---------|---------|-----------|------|
|          |          | RESERVED |          |         |         | POST_DIV2 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 1h        |      |
| 23       | 22       | 21       | 20       | 19      | 18      | 17        |   16 |
|          |          | RESERVED |          |         |         | POST_DIV1 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 2h        |      |
| 15       | 14       | 13       | 12       | 11      | 10      | 9         |    8 |
|          |          |          | RESERVED |         |         |           |      |
|          |          |          | NONE     |         |         |           |      |
|          |          |          | 0h       |         |         |           |      |
| 7        | 6        | 5        | 4        | 3       | 2       | 1         |    0 |
| RESERVED | RESERVED |          | REF_DIV  | REF_DIV | REF_DIV |           |      |
| NONE     | NONE     |          | R/W      | R/W     | R/W     |           |      |
| 0h       | 0h       |          | 1h       | 1h      | 1h      |           |      |

## Table 14-6039. MAIN\_PLL\_MMR\_CFG\_PLL1\_DIV\_CTRL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:27 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 26:24 | POST_DIV2 | R/W    | 1h      | Secondary post divider. Supports values of 1-7 Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                                                                                                                      |
| 23:19 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 18:16 | POST_DIV1 | R/W    | 2h      | Primary post divider. To ensure correct operation, post_div1 must always be programmed to a value equal to or greater that post_div2. Supports values of 1-7i Field values (Others are reserved): 3'b000 - Reserved (do not use) 3'b001 - Divide by 1 3'b010 - Divide by 2 3'b011 - Divide by 3 3'b100 - Divide by 4 3'b101 - Divide by 5 3'b110 - Divide by 6 3'b111 - Divide by 7 Reset Source: sys_por_arst_rst_n |
| 15:6  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

<!-- image -->

## Table 14-6039. MAIN\_PLL\_MMR\_CFG\_PLL1\_DIV\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:0   | REF_DIV | R/W    | 1h      | Reference clock pre-divider. Supports values of 1-63 6'b000000 - Reserved /(do not use/) 6'b000001 - Divide by 1 6'b000010 - Divide by 2 : 6'b111111 - Divide by 63 Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.33 MAIN\_PLL\_MMR\_CFG\_PLL1\_SS\_CTRL Register

## 14.2.3.1.2.33.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_SS\_CTRL Register (Offset = 1040h) [reset = 80000000h]

PLL\_SS\_CTRL register for pll1

Return to Summary Table

## Table 14-6040. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1040h         |

## Figure 14-2995. MAIN\_PLL\_MMR\_CFG\_PLL1\_SS\_CTRL Name Register

| 31        | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| BYPASS_EN | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | R/W             | R/W             |
| 1h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 23        | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
|           | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | RESERVED        | RESERVED        |
|           | R/W             | R/W             | R/W             | R/W             | R/W             | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 15        | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| RESET     | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7         | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
|           | RESERVED        |                 | DOWNSPREA D_EN  |                 | RESERVED        |                 | WAVE_SEL        |
|           | NONE            |                 | R/W             |                 | NONE            |                 | R/W             |
|           | 0h              |                 | 0h              |                 | 0h              |                 | 0h              |

## Table 14-6041. MAIN\_PLL\_MMR\_CFG\_PLL1\_SS\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                    |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass the SS modulator. 1'b0 - Spread spectrum modulation is enabled 1'b1 - SSMOD is bypassed. No modulation of PLL frequency Reset Source: sys_por_arst_rst_n                                |
| 30:26 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 25:18 | WV_TBLE_MAXADDR | R/W    | 0h      | Wave table max address. Indicates the maximum number of address bits used to access the external wave table. These bits are not used if PLL_CFG_ssm_wvtbl = 0 Reset Source: sys_por_arst_rst_n |
| 17:16 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 15    | RESET           | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in reset Reset Source: sys_por_arst_rst_n                                                                                                        |
| 14:5  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 4     | DOWNSPREAD_EN   | R/W    | 0h      | Selects center spread or down spread clock variance 1'b0 - Center spread 1'b1 - Down spread Reset Source: sys_por_arst_rst_n                                                                   |
| 3:1   | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-6041. MAIN\_PLL\_MMR\_CFG\_PLL1\_SS\_CTRL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | WAVE_SEL | R/W    | 0h      | Wave pattern select External wave table should only be selected if PLL_CFG_ssm_wvtbl = 1 Field values (Others are reserved): 1'b0 - Use 128 point triangle wave table 1'b1 - Use external wave table Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.34 MAIN\_PLL\_MMR\_CFG\_PLL1\_SS\_SPREAD Register

## 14.2.3.1.2.34.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_SS\_SPREAD Register (Offset = 1044h) [reset = 10001h]

PLL\_SS\_SPREAD register for pll1

Return to Summary Table

## Table 14-6042. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1044h         |

Figure 14-2996. MAIN\_PLL\_MMR\_CFG\_PLL1\_SS\_SPREAD Name Register

| 31          | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22          | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21          | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE  | 19       | 18               | 17       | 16       | RESERVED | MOD_DIV  | R/W      |
| 0h          | 0h       | 0h               | 0h       |          | 15       | 15       | 15       |
| 13          |          |                  |          | 14       |          |          | 10 8     |
|             |          |                  |          | 12       | 11       | 11       | 11       |
|             | 9        | RESERVED NONE 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2           | 2        | 2                | 2        | 2        | 2        | 2        | 2        |
| 1           | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED |          |          |          |
| SPREAD NONE |          |                  |          | R/W      |          | 0h       |          |
|             |          |                  | 1h       |          |          |          |          |

## Table 14-6043. MAIN\_PLL\_MMR\_CFG\_PLL1\_SS\_SPREAD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 19:16 | MOD_DIV  | R/W    | 1h      | Input clock divider. This divider sets the modulation frequency. Supports divide values of 1-15 Reset Source: sys_por_arst_rst_n                                                                |
| 15:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 4:0   | SPREAD   | R/W    | 1h      | Sets the spread modulation depth. The depth is spread*0.1% 5'b00000 - Reserved (don't use) 5'b00001 - 0.1% 5'b00010 - 0.2% : 5'b10000 - 1.6% : 5'b11111 - 3.1% Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.35 MAIN\_PLL\_MMR\_CFG\_PLL1\_CAL\_CTRL Register

## 14.2.3.1.2.35.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_CAL\_CTRL Register (Offset = 1060h) [reset = 20000h]

PLL1\_CAL\_CTRL - PLL1 Calibration Control Register

Return to Summary Table

Table 14-6044. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1060h         |

## Figure 14-2997. MAIN\_PLL\_MMR\_CFG\_PLL1\_CAL\_CTRL Name Register

| 31      | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|---------|----------|----------|----------|----------|----------|----------|----------|
| CAL_EN  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23      | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|         | RESERVED |          | FAST_CAL | RESERVED | CAL_CNT  | CAL_CNT  | CAL_CNT  |
|         | NONE     |          | R/W      | NONE     | R/W      | R/W      | R/W      |
|         | 0h       |          | 0h       | 0h       | 2h       | 2h       | 2h       |
| 15      | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CAL_BYP | RESERVED | RESERVED | RESERVED | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | NONE     | NONE     | NONE     | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7       | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CAL_IN  | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6045. MAIN\_PLL\_MMR\_CFG\_PLL1\_CAL\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_EN   | R/W    | 0h      | Calibration enable to actively adjust for input skew 1'b0 - Disabled. Static phase offset determined by analog matching only 1'b1 - Enabled. Static phase offset adjusted by phase sensing at input Reset Source: sys_por_arst_rst_n |
| 30:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 20    | FAST_CAL | R/W    | 0h      | Fast calibration enabled 1'b0 - Normal operation 1'b1 - Used for initial calibration if initial value is not already known Reset Source: sys_por_arst_rst_n                                                                          |
| 19    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 18:16 | CAL_CNT  | R/W    | 2h      | Calibration loop programmable counter. Selects the number of PFD edges to wait after each calibration step defined by 2**cal_cnt Reset Source: sys_por_arst_rst_n                                                                    |
| 15    | CAL_BYP  | R/W    | 0h      | Calibration bypass 1'b0 - Use the calibration output to set the phase correction 1'b1 - Use the cal_in input value to set the phase correction Reset Source: sys_por_arst_rst_n                                                      |
| 14:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |

<!-- image -->

## Table 14-6045. MAIN\_PLL\_MMR\_CFG\_PLL1\_CAL\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:0  | CAL_IN  | R/W    | 0h      | Calibration input When cal_byp is 1'b0, this represents the initial condition for calibration. When cal_byp is 1'b1, this is the override value for calibration. Value is a signed integer with positive values delaying the faster path reset and negative values delaying the slower path reset. Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.36 MAIN\_PLL\_MMR\_CFG\_PLL1\_CAL\_STAT Register

## 14.2.3.1.2.36.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_CAL\_STAT Register (Offset = 1064h) [reset = 0h]

PLL1\_CAL\_STAT - PLL1 Calibration Status Register

Return to Summary Table

Table 14-6046. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1064h         |

## Figure 14-2998. MAIN\_PLL\_MMR\_CFG\_PLL1\_CAL\_STAT Name Register

| 31       | 30       | 29       | 28      | 27       | 26       | 25       | 24      |
|----------|----------|----------|---------|----------|----------|----------|---------|
| CAL_LOCK |          |          |         | RESERVED |          |          |         |
| R        |          |          |         | NONE     |          |          |         |
| 0h       |          |          |         | 0h       |          |          |         |
| 23       | 22       | 21       | 20      | 19       | 18       | 17       | 16      |
| RESERVED | RESERVED | RESERVED |         | LOCK_CNT | LOCK_CNT | LOCK_CNT |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 15       | 14       | 13       | 12      | 11       | 10       | 9        | 8       |
| RESERVED | RESERVED | RESERVED |         | CAL_OUT  | CAL_OUT  | CAL_OUT  |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 7        | 6        | 5        | 4       | 3        | 2        | 1        | 0       |
| CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT | CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT |
| R        | R        | R        | R       | R        | R        | R        | R       |
| 0h       | 0h       | 0h       | 0h      | 0h       | 0h       | 0h       | 0h      |

## Table 14-6047. MAIN\_PLL\_MMR\_CFG\_PLL1\_CAL\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_LOCK | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 30:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 19:16 | LOCK_CNT | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 15:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 11:0  | CAL_OUT  | R      | 0h      | Output of the calibration block if cal_byp = 1'b0. If cal_byp = 1'b1 it is a buffer version of cal_in[11:0]. Can be used to read the phase calibration state to for later use as an override value to bypass skew calibration Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.37 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL0 Register

## 14.2.3.1.2.37.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL0 Register (Offset = 1080h) [reset = 0h]

HSDIV\_CTRL0 register for pll1

Return to Summary Table

## Table 14-6048. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1080h         |

Figure 14-2999. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL0 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6049. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.38 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL1 Register

## 14.2.3.1.2.38.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL1 Register (Offset = 1084h) [reset = 0h]

HSDIV\_CTRL1 register for pll1

Return to Summary Table

## Table 14-6050. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1084h         |

## Figure 14-3000. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL1 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6051. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL1 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.39 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL2 Register

## 14.2.3.1.2.39.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL2 Register (Offset = 1088h) [reset = 0h]

HSDIV\_CTRL2 register for pll1

Return to Summary Table

## Table 14-6052. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1088h         |

Figure 14-3001. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL2 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6053. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.40 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL3 Register

## 14.2.3.1.2.40.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL3 Register (Offset = 108Ch) [reset = 0h]

HSDIV\_CTRL3 register for pll1

Return to Summary Table

## Table 14-6054. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 108Ch         |

## Figure 14-3002. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL3 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6055. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL3 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.41 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL4 Register

## 14.2.3.1.2.41.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL4 Register (Offset = 1090h) [reset = 0h]

HSDIV\_CTRL4 register for pll1

Return to Summary Table

## Table 14-6056. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1090h         |

Figure 14-3003. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL4 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6057. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL4 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.42 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL5 Register

## 14.2.3.1.2.42.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL5 Register (Offset = 1094h) [reset = 0h]

HSDIV\_CTRL5 register for pll1

Return to Summary Table

## Table 14-6058. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1094h         |

## Figure 14-3004. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL5 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6059. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL5 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.43 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL6 Register

## 14.2.3.1.2.43.1 MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL6 Register (Offset = 1098h) [reset = 0h]

HSDIV\_CTRL6 register for pll1

Return to Summary Table

## Table 14-6060. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 1098h         |

Figure 14-3005. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL6 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6061. MAIN\_PLL\_MMR\_CFG\_PLL1\_HSDIV\_CTRL6 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

14.2.3.1.2.44 MAIN\_PLL\_MMR\_CFG\_PLL2\_PID Register

## 14.2.3.1.2.44.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_PID Register (Offset = 2000h) [reset = 61801001h]

Peripheral Identification Register

Return to Summary Table

Table 14-6062. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2000h         |

## Figure 14-3006. MAIN\_PLL\_MMR\_CFG\_PLL2\_PID Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SCHEME | SCHEME | BU     | BU     | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 1h     | 1h     | 2h     | 2h     | 180h   | 180h   | 180h   | 180h   |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| MISC   | MISC   | MISC   | MISC   | MISC   | MAJOR  | MAJOR  | MAJOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 2h     | 2h     | 2h     | 2h     | 2h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CUSTOM | CUSTOM | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 1h     | 1h     | 1h     | 1h     | 1h     | 1h     |

## Table 14-6063. MAIN\_PLL\_MMR\_CFG\_PLL2\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID follows new scheme Reset Source: sys_por_arst_rst_n       |
| 29:28 | BU      | R      | 2h      | Business Unit - Processors Reset Source: sys_por_arst_rst_n   |
| 27:16 | MODULE  | R      | 180h    | Module functional identifier Reset Source: sys_por_arst_rst_n |
| 15:11 | MISC    | R      | 2h      | Misc revision number Reset Source: sys_por_arst_rst_n         |
| 10:8  | MAJOR   | R      | 0h      | Major revision number Reset Source: sys_por_arst_rst_n        |
| 7:6   | CUSTOM  | R      | 0h      | custom revision number Reset Source: sys_por_arst_rst_n       |
| 5:0   | MINOR   | R      | 1h      | Minor revision number Reset Source: sys_por_arst_rst_n        |

## 14.2.3.1.2.45 MAIN\_PLL\_MMR\_CFG\_PLL2\_CFG Register

## 14.2.3.1.2.45.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_CFG Register (Offset = 2008h) [reset = 3FF0801h]

pll MMR Configuration

Return to Summary Table

## Table 14-6064. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2008h         |

## Figure 14-3007. MAIN\_PLL\_MMR\_CFG\_PLL2\_CFG Name Register

| 31          | 30          | 29          | 28          | 27                        | 26          | 25          | 24              |
|-------------|-------------|-------------|-------------|---------------------------|-------------|-------------|-----------------|
| HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT               | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT     |
| 22          | 22          | 22          | 22          | 22                        | 22          | 22          | 22              |
| 21          | 21          | 21          | 21          | 21                        | 21          | 21          | 21              |
| 23 20 15    | 19          | 18          | 17          | 16                        | HSDIV_PRSNT | 14          | R 3FFh 13       |
| 12          | 12          | 12          | 12          | 12                        | 12          | 12          | 12              |
| 11          | 11          | 11          | 11          | 11                        | 11          | 11          | 11              |
| 10          | 10          | 10          | 10          | 10                        | 10          | 10          | 10              |
| 9           | 8           | RESERVED 0h | NONE        | RESERVED SSM_WVTBL NONE R | 0h          | 0h          | SSM_TYPE R 1h 7 |
| 6           | 6           | 6           | 5           | 2 0                       | 4           | 4           | 3               |
|             |             | NONE        |             |                           | 1           | 1           | R               |
|             |             |             | 0h          | 0h                        | 1h          | 1h          |                 |

## Table 14-6065. MAIN\_PLL\_MMR\_CFG\_PLL2\_CFG Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | HSDIV_PRSNT | R      | 3FFh    | High Speed Divider Presence Each bit Indicates the presence of High Speed dividers 0-15. By definition HSDIV[4:0] are connected the PLL FOUTVCO output clock and HSDIV[15:5] are connected to the PLL FOUTPOSTDIV output clock Reset Source: sys_por_arst_rst_n |
| 15:13 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 12:11 | SSM_TYPE    | R      | 1h      | Spread spectrum module presence Field values (Others are reserved): 2'b00 - SSM is not present 2'b01 - SSM is present 2'b10 - Reserved 2'b11 - Reserved Reset Source: sys_por_arst_rst_n                                                                        |
| 10:9  | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 8     | SSM_WVTBL   | R      | 0h      | Spread spectrum wave table presence 1'b0 - SSM Wave table is not present 1'b1 - SSM Wave table is present Reset Source: sys_por_arst_rst_n                                                                                                                      |
| 7:2   | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-6065. MAIN\_PLL\_MMR\_CFG\_PLL2\_CFG Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1:0   | PLL_TYPE | R      | 1h      | Indicates PLL type Field values (Others are reserved): 2'b00 - Fractional PLL 2'b01 - FractionalF PLL 2'b10 - De-Skew PLL Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.46 MAIN\_PLL\_MMR\_CFG\_PLL2\_LOCKKEY0 Register

## 14.2.3.1.2.46.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_LOCKKEY0 Register (Offset = 2010h) [reset = 0h]

PLL2\_LOCKKEY0 - PLL2 Lock Key 0 Register

Return to Summary Table

## Table 14-6066. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2010h         |

## Figure 14-3008. MAIN\_PLL\_MMR\_CFG\_PLL2\_LOCKKEY0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24       |
|------|------|------|------|------|------|------|----------|
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16       |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8        |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0        |
|      |      |      | KEY  |      |      |      | UNLOCKED |
|      |      |      | R/W  |      |      |      | R        |
|      |      |      | 0h   |      |      |      | 0h       |

## Table 14-6067. MAIN\_PLL\_MMR\_CFG\_PLL2\_LOCKKEY0 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | KEY      | R/W    | 0h      | Write the kick0 unlock value followed by the kick1 unlock value to unlock the write-protected Partition2 registers Reset Source: srst_n               |
| 0     | UNLOCKED | R      | 0h      | Unlock status. When set, indicates that the proper unlock sequence has been performed and the partition is unlocked for Writing. Reset Source: srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.47 MAIN\_PLL\_MMR\_CFG\_PLL2\_LOCKKEY1 Register

## 14.2.3.1.2.47.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_LOCKKEY1 Register (Offset = 2014h) [reset = 0h]

PLL2\_LOCKKEY1 - PLL2 Lock Key 1 RegisterAddr

Return to Summary Table

## Table 14-6068. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2014h         |

## Figure 14-3009. MAIN\_PLL\_MMR\_CFG\_PLL2\_LOCKKEY1 Name Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-6069. MAIN\_PLL\_MMR\_CFG\_PLL2\_LOCKKEY1 Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                       |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | LOCKKEY1_VAL | R/W    | 0h      | Write the kick1 unlock value after the kick0 unlock value to unlock the write-protected Partition2 registers Reset Source: srst_n |

## 14.2.3.1.2.48 MAIN\_PLL\_MMR\_CFG\_PLL2\_CTRL Register

## 14.2.3.1.2.48.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_CTRL Register (Offset = 2020h) [reset = 80010011h]

PLL2\_CTRL - PLL2 Control

Return to Summary Table

## Table 14-6070. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2020h         |

Figure 14-3010. MAIN\_PLL\_MMR\_CFG\_PLL2\_CTRL Name Register

| 31        | 30       | 29         | 28              | 27       | 26       | 25       | 24               |
|-----------|----------|------------|-----------------|----------|----------|----------|------------------|
| BYPASS_EN | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | RESERVED         |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | NONE             |
| 1h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 23        | 22       | 21         | 20              | 19       | 18       | 17       | 16               |
| RESERVED  | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | BYP_ON_LOC KLOSS |
| NONE      | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 1h               |
| 15        | 14       | 13         | 12              | 11       | 10       | 9        | 8                |
| PLL_EN    | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | INTL_BYP_EN      |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 7         | 6        | 5          | 4               | 3        | 2        | 1        | 0                |
| RESERVED  | RESERVED | CLK_4PH_EN | CLK_POSTDIV _EN | RESERVED | RESERVED | DSM_EN   | DAC_EN           |
| NONE      | NONE     | R/W        | R/W             | NONE     | NONE     | R/W      | R/W              |
| 0h        | 0h       | 0h         | 1h              | 0h       | 0h       | 0h       | 1h               |

## Table 14-6071. MAIN\_PLL\_MMR\_CFG\_PLL2\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                      |
|-------|-----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass enable. This controls the glitch-free bypass mux. The bypass_en bit should be set prior tomaking any changes to the PLL settings. 1'b0 - Synchronously select PLL and associated HSDIV clock outputs 1'b1 - Synchronously select the reference clock for all PLL and HSDIV clock outputs Reset Source: sys_por_arst_rst_n |
| 30:17 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |
| 16    | BYP_ON_LOCKLOSS | R/W    | 1h      | Bypass on loss of PLL lock. This bit controls the PLL bypass mux to automatically switch the clock source to the reference clock when the PLL losses lock. 1'b0 - Do not automatically switch to ref clock source on PLL lock loss 1'b1 - Switch to ref clock source when PLL losses lock Reset Source: sys_por_arst_rst_n       |
| 15    | PLL_EN          | R/W    | 0h      | PLL enable 1'b0 - PLL is disabled 1'b1 - PLL is enabled Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                         |
| 14:9  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-6071. MAIN\_PLL\_MMR\_CFG\_PLL2\_CTRL Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                     |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | INTL_BYP_EN    | R/W    | 0h      | PLL internal bypass enable. This is an asynchronous mux which can produce glitches on the outputclocks during switching. 1'b0 - Output clocks are derived from the VCO clock 1'b1 - Output clocks are derived from the FREF reference clock Reset Source: sys_por_arst_rst_n                    |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 5     | CLK_4PH_EN     | R/W    | 0h      | Enable 4-phase clock generator. This bit is ignored if clk_postdiv_en=0 1'b0 - 4-phase dividers disabled. FOUT1PHx and FOUTn clocks are held low. 1'b1 - 4-phase dividers enabled. FOUT1PH0/90/180/270 and FOUT2, FOUT3, FOUT4 clocks are enabled. Reset Source: sys_por_arst_rst_n             |
| 4     | CLK_POSTDIV_EN | R/W    | 1h      | Post divide CLK enable 1'b0 - Post divide powered down. FOUTPOSTDIV and all auxiliary PLL clocks (4-ohase and synchronous divided clocks) are held low 1'b1 - Post divide enabled. FOUTPOSTDIV, 4-phase and synchronous clocks are enabled. Reset Source: sys_por_arst_rst_n                    |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 1     | DSM_EN         | R/W    | 0h      | Delta-Sigma modulator enable 1'b0 - Delta-Sigma modulator is disabled (use integer divide mode) 1'b1 - Delta-Sigma modulator is enabled (use fractional divide mode) Reset Source: sys_por_arst_rst_n                                                                                           |
| 0     | DAC_EN         | R/W    | 1h      | Enable fractional noise canceling DAC This bit has no function (DAC is always disabled) in integer divide mode (when dsm_en=0) 1'b0 - Fractional NC DAC is disabled (for Test modes only) 1'b1 - Fractional NC DAC is enabled (ignored in integer divide mode) Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.49 MAIN\_PLL\_MMR\_CFG\_PLL2\_STAT Register

## 14.2.3.1.2.49.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_STAT Register (Offset = 2024h) [reset = 0h]

PLL2\_STAT - PLL2 Status

Return to Summary Table

## Table 14-6072. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2024h         |

## Figure 14-3011. MAIN\_PLL\_MMR\_CFG\_PLL2\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | LOCK     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6073. MAIN\_PLL\_MMR\_CFG\_PLL2\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                |
| 0     | LOCK     | R      | 0h      | PLL lock status. Software should wait for lock to be asserted before clearing the PLL_CTRL_bypass_en bit 1'b0 - PLL is not locked 1'b1 - PLL is locked Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.50 MAIN\_PLL\_MMR\_CFG\_PLL2\_FREQ\_CTRL0 Register

## 14.2.3.1.2.50.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_FREQ\_CTRL0 Register (Offset = 2030h) [reset = 10h]

PLL0\_FREQ\_CTRL0 - PLL2 Frequency Control 2 Register

Return to Summary Table

## Table 14-6074. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2030h         |

## Figure 14-3012. MAIN\_PLL\_MMR\_CFG\_PLL2\_FREQ\_CTRL0 Name Register

| 31        | 30       | 29                  | 28       | 27       | 26       | 25         | 24       |
|-----------|----------|---------------------|----------|----------|----------|------------|----------|
| RESERVED  | RESERVED | RESERVED            | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22        | 22       | 22                  | 22       | 22       | 22       | 22         | 22       |
| 21        | 21       | 21                  | 21       | 21       | 21       | 21         | 21       |
| 23 20 15  | 19       | 18                  | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12        | 12       | 12                  | 12       | 12       | 12       | 12         | 12       |
| 11        | 11       | 11                  | 11       | 11       | 11       | 11         | 11       |
| 10        | 10       | 10                  | 10       | 10       | 10       | 10         | 10       |
| 9 NONE 0h | 8        | RESERVED FB_DIV_INT | R/W 10h  | 7        | 6        | 5          | 4 0      |
| 3         | 3        | 3                   | 3        | 3        | 3        | 3          | 3        |
|           |          |                     |          | 2        | 2        | 2          | 2        |
|           |          |                     |          | 1        | 1        | 1          | 1        |
| 10h       |          |                     |          |          |          |            |          |

## Table 14-6075. MAIN\_PLL\_MMR\_CFG\_PLL2\_FREQ\_CTRL0 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                 |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                    |
| 11:0  | FB_DIV_INT | R/W    | 10h     | PLL feedback divider (integer portion) In Integer mode values of 16 - 3200 (dec) are supported. In Fractional mode values of 20 to 320 are supported. 12'h010 - Divide by 16 12'h011 - Divide by 17 : 12'h140 - Divide by 320 : 12'hC80 - Divide by 3200 12'hC81 - 12'hFFF - Not supported Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.51 MAIN\_PLL\_MMR\_CFG\_PLL2\_FREQ\_CTRL1 Register

## 14.2.3.1.2.51.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_FREQ\_CTRL1 Register (Offset = 2034h) [reset = 0h]

PLL2\_FREQ\_CTRL1 - PLL0 Frequency Control 1 Register

Return to Summary Table

## Table 14-6076. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2034h         |

## Figure 14-3013. MAIN\_PLL\_MMR\_CFG\_PLL2\_FREQ\_CTRL1 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-6077. MAIN\_PLL\_MMR\_CFG\_PLL2\_FREQ\_CTRL1 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                        |
| 23:0  | FB_DIV_FRAC | R/W    | 0h      | PLL feedback divider (fractional portion) Supports values of 0 to 0.999999940395. The total feedback divide value is (fb_div_int + fb_div_frac / (2^24)) 24'h000000 - 0 24'h000001 - .000000059605 (1/(2^24)) 24'h000002 - .000000119209 (2/(2^24)) : 24'h800000 - .500000000000 : 24'hFFFFFF - .999999940395 (1677215/(2^24)) Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.52 MAIN\_PLL\_MMR\_CFG\_PLL2\_DIV\_CTRL Register

## 14.2.3.1.2.52.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_DIV\_CTRL Register (Offset = 2038h) [reset = 1020001h]

PLL2\_DIV\_CTRL - PLL2 Output Clock Divider Register

Return to Summary Table

## Table 14-6078. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2038h         |

## Figure 14-3014. MAIN\_PLL\_MMR\_CFG\_PLL2\_DIV\_CTRL Name Register

| 31       | 30       | 29       | 28       | 27      | 26      | 25        |   24 |
|----------|----------|----------|----------|---------|---------|-----------|------|
|          |          | RESERVED |          |         |         | POST_DIV2 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 1h        |      |
| 23       | 22       | 21       | 20       | 19      | 18      | 17        |   16 |
|          |          | RESERVED |          |         |         | POST_DIV1 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 2h        |      |
| 15       | 14       | 13       | 12       | 11      | 10      | 9         |    8 |
|          |          |          | RESERVED |         |         |           |      |
|          |          |          | NONE     |         |         |           |      |
|          |          |          | 0h       |         |         |           |      |
| 7        | 6        | 5        | 4        | 3       | 2       | 1         |    0 |
| RESERVED | RESERVED |          | REF_DIV  | REF_DIV | REF_DIV |           |      |
| NONE     | NONE     |          | R/W      | R/W     | R/W     |           |      |
| 0h       | 0h       |          | 1h       | 1h      | 1h      |           |      |

## Table 14-6079. MAIN\_PLL\_MMR\_CFG\_PLL2\_DIV\_CTRL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:27 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 26:24 | POST_DIV2 | R/W    | 1h      | Secondary post divider. Supports values of 1-7 Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                                                                                                                      |
| 23:19 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 18:16 | POST_DIV1 | R/W    | 2h      | Primary post divider. To ensure correct operation, post_div1 must always be programmed to a value equal to or greater that post_div2. Supports values of 1-7i Field values (Others are reserved): 3'b000 - Reserved (do not use) 3'b001 - Divide by 1 3'b010 - Divide by 2 3'b011 - Divide by 3 3'b100 - Divide by 4 3'b101 - Divide by 5 3'b110 - Divide by 6 3'b111 - Divide by 7 Reset Source: sys_por_arst_rst_n |
| 15:6  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

## Table 14-6079. MAIN\_PLL\_MMR\_CFG\_PLL2\_DIV\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:0   | REF_DIV | R/W    | 1h      | Reference clock pre-divider. Supports values of 1-63 6'b000000 - Reserved /(do not use/) 6'b000001 - Divide by 1 6'b000010 - Divide by 2 : 6'b111111 - Divide by 63 Reset Source: sys_por_arst_rst_n |

<!-- image -->

14.2.3.1.2.53 MAIN\_PLL\_MMR\_CFG\_PLL2\_SS\_CTRL Register

## 14.2.3.1.2.53.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_SS\_CTRL Register (Offset = 2040h) [reset = 80000000h]

PLL\_SS\_CTRL register for pll2

Return to Summary Table

## Table 14-6080. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2040h         |

## Figure 14-3015. MAIN\_PLL\_MMR\_CFG\_PLL2\_SS\_CTRL Name Register

| 31        | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| BYPASS_EN | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | R/W             | R/W             |
| 1h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 23        | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
|           | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | RESERVED        | RESERVED        |
|           | R/W             | R/W             | R/W             | R/W             | R/W             | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 15        | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| RESET     | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7         | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
|           | RESERVED        |                 | DOWNSPREA D_EN  |                 | RESERVED        |                 | WAVE_SEL        |
|           | NONE            |                 | R/W             |                 | NONE            |                 | R/W             |
|           | 0h              |                 | 0h              |                 | 0h              |                 | 0h              |

## Table 14-6081. MAIN\_PLL\_MMR\_CFG\_PLL2\_SS\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                    |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass the SS modulator. 1'b0 - Spread spectrum modulation is enabled 1'b1 - SSMOD is bypassed. No modulation of PLL frequency Reset Source: sys_por_arst_rst_n                                |
| 30:26 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 25:18 | WV_TBLE_MAXADDR | R/W    | 0h      | Wave table max address. Indicates the maximum number of address bits used to access the external wave table. These bits are not used if PLL_CFG_ssm_wvtbl = 0 Reset Source: sys_por_arst_rst_n |
| 17:16 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 15    | RESET           | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in reset Reset Source: sys_por_arst_rst_n                                                                                                        |
| 14:5  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 4     | DOWNSPREAD_EN   | R/W    | 0h      | Selects center spread or down spread clock variance 1'b0 - Center spread 1'b1 - Down spread Reset Source: sys_por_arst_rst_n                                                                   |
| 3:1   | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |

<!-- image -->

## Table 14-6081. MAIN\_PLL\_MMR\_CFG\_PLL2\_SS\_CTRL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | WAVE_SEL | R/W    | 0h      | Wave pattern select External wave table should only be selected if PLL_CFG_ssm_wvtbl = 1 Field values (Others are reserved): 1'b0 - Use 128 point triangle wave table 1'b1 - Use external wave table Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.54 MAIN\_PLL\_MMR\_CFG\_PLL2\_SS\_SPREAD Register

## 14.2.3.1.2.54.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_SS\_SPREAD Register (Offset = 2044h) [reset = 10001h]

PLL\_SS\_SPREAD register for pll2

Return to Summary Table

## Table 14-6082. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2044h         |

## Figure 14-3016. MAIN\_PLL\_MMR\_CFG\_PLL2\_SS\_SPREAD Name Register

| 31          | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22          | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21          | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE  | 19       | 18               | 17       | 16       | RESERVED | MOD_DIV  | R/W      |
| 0h          | 0h       | 0h               | 0h       |          | 15       | 15       | 15       |
| 13          |          |                  |          | 14       |          |          | 10 8     |
|             |          |                  |          | 12       | 11       | 11       | 11       |
|             | 9        | RESERVED NONE 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2           | 2        | 2                | 2        | 2        | 2        | 2        | 2        |
| 1           | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED |          |          |          |
| SPREAD NONE |          |                  |          | R/W      |          | 0h       |          |
|             |          |                  | 1h       |          |          |          |          |

## Table 14-6083. MAIN\_PLL\_MMR\_CFG\_PLL2\_SS\_SPREAD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 19:16 | MOD_DIV  | R/W    | 1h      | Input clock divider. This divider sets the modulation frequency. Supports divide values of 1-15 Reset Source: sys_por_arst_rst_n                                                                |
| 15:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 4:0   | SPREAD   | R/W    | 1h      | Sets the spread modulation depth. The depth is spread*0.1% 5'b00000 - Reserved (don't use) 5'b00001 - 0.1% 5'b00010 - 0.2% : 5'b10000 - 1.6% : 5'b11111 - 3.1% Reset Source: sys_por_arst_rst_n |

14.2.3.1.2.55 MAIN\_PLL\_MMR\_CFG\_PLL2\_CAL\_CTRL Register

## 14.2.3.1.2.55.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_CAL\_CTRL Register (Offset = 2060h) [reset = 20000h]

PLL2\_CAL\_CTRL - PLL2 Calibration Control Register

Return to Summary Table

Table 14-6084. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2060h         |

## Figure 14-3017. MAIN\_PLL\_MMR\_CFG\_PLL2\_CAL\_CTRL Name Register

| 31      | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|---------|----------|----------|----------|----------|----------|----------|----------|
| CAL_EN  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23      | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|         | RESERVED |          | FAST_CAL | RESERVED | CAL_CNT  | CAL_CNT  | CAL_CNT  |
|         | NONE     |          | R/W      | NONE     | R/W      | R/W      | R/W      |
|         | 0h       |          | 0h       | 0h       | 2h       | 2h       | 2h       |
| 15      | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CAL_BYP | RESERVED | RESERVED | RESERVED | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | NONE     | NONE     | NONE     | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7       | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CAL_IN  | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6085. MAIN\_PLL\_MMR\_CFG\_PLL2\_CAL\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_EN   | R/W    | 0h      | Calibration enable to actively adjust for input skew 1'b0 - Disabled. Static phase offset determined by analog matching only 1'b1 - Enabled. Static phase offset adjusted by phase sensing at input Reset Source: sys_por_arst_rst_n |
| 30:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 20    | FAST_CAL | R/W    | 0h      | Fast calibration enabled 1'b0 - Normal operation 1'b1 - Used for initial calibration if initial value is not already known Reset Source: sys_por_arst_rst_n                                                                          |
| 19    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 18:16 | CAL_CNT  | R/W    | 2h      | Calibration loop programmable counter. Selects the number of PFD edges to wait after each calibration step defined by 2**cal_cnt Reset Source: sys_por_arst_rst_n                                                                    |
| 15    | CAL_BYP  | R/W    | 0h      | Calibration bypass 1'b0 - Use the calibration output to set the phase correction 1'b1 - Use the cal_in input value to set the phase correction Reset Source: sys_por_arst_rst_n                                                      |
| 14:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |

<!-- image -->

<!-- image -->

## Table 14-6085. MAIN\_PLL\_MMR\_CFG\_PLL2\_CAL\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:0  | CAL_IN  | R/W    | 0h      | Calibration input When cal_byp is 1'b0, this represents the initial condition for calibration. When cal_byp is 1'b1, this is the override value for calibration. Value is a signed integer with positive values delaying the faster path reset and negative values delaying the slower path reset. Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.56 MAIN\_PLL\_MMR\_CFG\_PLL2\_CAL\_STAT Register

## 14.2.3.1.2.56.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_CAL\_STAT Register (Offset = 2064h) [reset = 0h]

PLL2\_CAL\_STAT - PLL2 Calibration Status Register

Return to Summary Table

Table 14-6086. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2064h         |

## Figure 14-3018. MAIN\_PLL\_MMR\_CFG\_PLL2\_CAL\_STAT Name Register

| 31       | 30       | 29       | 28      | 27       | 26       | 25       | 24      |
|----------|----------|----------|---------|----------|----------|----------|---------|
| CAL_LOCK |          |          |         | RESERVED |          |          |         |
| R        |          |          |         | NONE     |          |          |         |
| 0h       |          |          |         | 0h       |          |          |         |
| 23       | 22       | 21       | 20      | 19       | 18       | 17       | 16      |
| RESERVED | RESERVED | RESERVED |         | LOCK_CNT | LOCK_CNT | LOCK_CNT |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 15       | 14       | 13       | 12      | 11       | 10       | 9        | 8       |
| RESERVED | RESERVED | RESERVED |         | CAL_OUT  | CAL_OUT  | CAL_OUT  |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 7        | 6        | 5        | 4       | 3        | 2        | 1        | 0       |
| CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT | CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT |
| R        | R        | R        | R       | R        | R        | R        | R       |
| 0h       | 0h       | 0h       | 0h      | 0h       | 0h       | 0h       | 0h      |

## Table 14-6087. MAIN\_PLL\_MMR\_CFG\_PLL2\_CAL\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_LOCK | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 30:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 19:16 | LOCK_CNT | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 15:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 11:0  | CAL_OUT  | R      | 0h      | Output of the calibration block if cal_byp = 1'b0. If cal_byp = 1'b1 it is a buffer version of cal_in[11:0]. Can be used to read the phase calibration state to for later use as an override value to bypass skew calibration Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.57 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL0 Register

## 14.2.3.1.2.57.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL0 Register (Offset = 2080h) [reset = 0h]

HSDIV\_CTRL0 register for pll2

Return to Summary Table

## Table 14-6088. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2080h         |

## Figure 14-3019. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL0 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6089. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.58 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL1 Register

## 14.2.3.1.2.58.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL1 Register (Offset = 2084h) [reset = 0h]

HSDIV\_CTRL1 register for pll2

Return to Summary Table

## Table 14-6090. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2084h         |

Figure 14-3020. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL1 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6091. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL1 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.59 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL2 Register

## 14.2.3.1.2.59.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL2 Register (Offset = 2088h) [reset = 0h]

HSDIV\_CTRL2 register for pll2

Return to Summary Table

## Table 14-6092. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2088h         |

## Figure 14-3021. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL2 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6093. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.60 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL3 Register

## 14.2.3.1.2.60.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL3 Register (Offset = 208Ch) [reset = 0h]

HSDIV\_CTRL3 register for pll2

Return to Summary Table

## Table 14-6094. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 208Ch         |

Figure 14-3022. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL3 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6095. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL3 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.61 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL4 Register

## 14.2.3.1.2.61.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL4 Register (Offset = 2090h) [reset = 0h]

HSDIV\_CTRL4 register for pll2

Return to Summary Table

## Table 14-6096. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2090h         |

## Figure 14-3023. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL4 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6097. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL4 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.62 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL5 Register

## 14.2.3.1.2.62.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL5 Register (Offset = 2094h) [reset = 0h]

HSDIV\_CTRL5 register for pll2

Return to Summary Table

## Table 14-6098. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2094h         |

Figure 14-3024. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL5 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6099. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL5 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.63 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL6 Register

## 14.2.3.1.2.63.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL6 Register (Offset = 2098h) [reset = 0h]

HSDIV\_CTRL6 register for pll2

Return to Summary Table

## Table 14-6100. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 2098h         |

## Figure 14-3025. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL6 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6101. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL6 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.64 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL7 Register

## 14.2.3.1.2.64.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL7 Register (Offset = 209Ch) [reset = 0h]

HSDIV\_CTRL7 register for pll2

Return to Summary Table

## Table 14-6102. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 209Ch         |

Figure 14-3026. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL7 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6103. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL7 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.65 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL8 Register

## 14.2.3.1.2.65.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL8 Register (Offset = 20A0h) [reset = 0h]

HSDIV\_CTRL8 register for pll2

Return to Summary Table

## Table 14-6104. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 20A0h         |

## Figure 14-3027. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL8 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6105. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL8 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.66 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL9 Register

## 14.2.3.1.2.66.1 MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL9 Register (Offset = 20A4h) [reset = 0h]

HSDIV\_CTRL9 register for pll2

Return to Summary Table

## Table 14-6106. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 20A4h         |

Figure 14-3028. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL9 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6107. MAIN\_PLL\_MMR\_CFG\_PLL2\_HSDIV\_CTRL9 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

14.2.3.1.2.67 MAIN\_PLL\_MMR\_CFG\_PLL8\_PID Register

## 14.2.3.1.2.67.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_PID Register (Offset = 8000h) [reset = 61801001h]

Peripheral Identification Register

Return to Summary Table

## Table 14-6108. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8000h         |

## Figure 14-3029. MAIN\_PLL\_MMR\_CFG\_PLL8\_PID Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SCHEME | SCHEME | BU     | BU     | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 1h     | 1h     | 2h     | 2h     | 180h   | 180h   | 180h   | 180h   |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| MISC   | MISC   | MISC   | MISC   | MISC   | MAJOR  | MAJOR  | MAJOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 2h     | 2h     | 2h     | 2h     | 2h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CUSTOM | CUSTOM | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 1h     | 1h     | 1h     | 1h     | 1h     | 1h     |

## Table 14-6109. MAIN\_PLL\_MMR\_CFG\_PLL8\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID follows new scheme Reset Source: sys_por_arst_rst_n       |
| 29:28 | BU      | R      | 2h      | Business Unit - Processors Reset Source: sys_por_arst_rst_n   |
| 27:16 | MODULE  | R      | 180h    | Module functional identifier Reset Source: sys_por_arst_rst_n |
| 15:11 | MISC    | R      | 2h      | Misc revision number Reset Source: sys_por_arst_rst_n         |
| 10:8  | MAJOR   | R      | 0h      | Major revision number Reset Source: sys_por_arst_rst_n        |
| 7:6   | CUSTOM  | R      | 0h      | custom revision number Reset Source: sys_por_arst_rst_n       |
| 5:0   | MINOR   | R      | 1h      | Minor revision number Reset Source: sys_por_arst_rst_n        |

## 14.2.3.1.2.68 MAIN\_PLL\_MMR\_CFG\_PLL8\_CFG Register

## 14.2.3.1.2.68.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_CFG Register (Offset = 8008h) [reset = 10801h]

pll MMR Configuration

Return to Summary Table

## Table 14-6110. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8008h         |

## Figure 14-3030. MAIN\_PLL\_MMR\_CFG\_PLL8\_CFG Name Register

| 31          | 30          | 29          | 28          | 27                        | 26          | 25          | 24              |
|-------------|-------------|-------------|-------------|---------------------------|-------------|-------------|-----------------|
| HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT               | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT     |
| 22          | 22          | 22          | 22          | 22                        | 22          | 22          | 22              |
| 21          | 21          | 21          | 21          | 21                        | 21          | 21          | 21              |
| 23 20 15    | 19          | 18          | 17          | 16                        | HSDIV_PRSNT | 14          | R 1h 13         |
| 12          | 12          | 12          | 12          | 12                        | 12          | 12          | 12              |
| 11          | 11          | 11          | 11          | 11                        | 11          | 11          | 11              |
| 10          | 10          | 10          | 10          | 10                        | 10          | 10          | 10              |
| 9           | 8           | RESERVED 0h | NONE        | RESERVED SSM_WVTBL NONE R | 0h          | 0h          | SSM_TYPE R 1h 7 |
| 6           | 6           | 6           | 5           | 2 0                       | 4           | 4           | 3               |
|             |             | NONE        |             |                           | 1           | 1           | R               |
|             |             |             | 0h          | 0h                        | 1h          | 1h          |                 |

## Table 14-6111. MAIN\_PLL\_MMR\_CFG\_PLL8\_CFG Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | HSDIV_PRSNT | R      | 1h      | High Speed Divider Presence Each bit Indicates the presence of High Speed dividers 0-15. By definition HSDIV[4:0] are connected the PLL FOUTVCO output clock and HSDIV[15:5] are connected to the PLL FOUTPOSTDIV output clock Reset Source: sys_por_arst_rst_n |
| 15:13 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 12:11 | SSM_TYPE    | R      | 1h      | Spread spectrum module presence Field values (Others are reserved): 2'b00 - SSM is not present 2'b01 - SSM is present 2'b10 - Reserved 2'b11 - Reserved Reset Source: sys_por_arst_rst_n                                                                        |
| 10:9  | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 8     | SSM_WVTBL   | R      | 0h      | Spread spectrum wave table presence 1'b0 - SSM Wave table is not present 1'b1 - SSM Wave table is present Reset Source: sys_por_arst_rst_n                                                                                                                      |
| 7:2   | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-6111. MAIN\_PLL\_MMR\_CFG\_PLL8\_CFG Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1:0   | PLL_TYPE | R      | 1h      | Indicates PLL type Field values (Others are reserved): 2'b00 - Fractional PLL 2'b01 - FractionalF PLL 2'b10 - De-Skew PLL Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.69 MAIN\_PLL\_MMR\_CFG\_PLL8\_LOCKKEY0 Register

## 14.2.3.1.2.69.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_LOCKKEY0 Register (Offset = 8010h) [reset = 0h]

PLL8\_LOCKKEY0 - PLL8 Lock Key 0 Register

Return to Summary Table

## Table 14-6112. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8010h         |

## Figure 14-3031. MAIN\_PLL\_MMR\_CFG\_PLL8\_LOCKKEY0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24       |
|------|------|------|------|------|------|------|----------|
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16       |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8        |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0        |
|      |      |      | KEY  |      |      |      | UNLOCKED |
|      |      |      | R/W  |      |      |      | R        |
|      |      |      | 0h   |      |      |      | 0h       |

## Table 14-6113. MAIN\_PLL\_MMR\_CFG\_PLL8\_LOCKKEY0 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | KEY      | R/W    | 0h      | Write the kick0 unlock value followed by the kick1 unlock value to unlock the write-protected Partition8 registers Reset Source: srst_n               |
| 0     | UNLOCKED | R      | 0h      | Unlock status. When set, indicates that the proper unlock sequence has been performed and the partition is unlocked for Writing. Reset Source: srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.70 MAIN\_PLL\_MMR\_CFG\_PLL8\_LOCKKEY1 Register

## 14.2.3.1.2.70.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_LOCKKEY1 Register (Offset = 8014h) [reset = 0h]

PLL8\_LOCKKEY1 - PLL8 Lock Key 1 RegisterAddr

Return to Summary Table

## Table 14-6114. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8014h         |

## Figure 14-3032. MAIN\_PLL\_MMR\_CFG\_PLL8\_LOCKKEY1 Name Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-6115. MAIN\_PLL\_MMR\_CFG\_PLL8\_LOCKKEY1 Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                       |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | LOCKKEY1_VAL | R/W    | 0h      | Write the kick1 unlock value after the kick0 unlock value to unlock the write-protected Partition8 registers Reset Source: srst_n |

## 14.2.3.1.2.71 MAIN\_PLL\_MMR\_CFG\_PLL8\_CTRL Register

## 14.2.3.1.2.71.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_CTRL Register (Offset = 8020h) [reset = 80010011h]

PLL8\_CTRL - PLL8 Control

Return to Summary Table

## Table 14-6116. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8020h         |

Figure 14-3033. MAIN\_PLL\_MMR\_CFG\_PLL8\_CTRL Name Register

| 31        | 30       | 29         | 28              | 27       | 26       | 25       | 24               |
|-----------|----------|------------|-----------------|----------|----------|----------|------------------|
| BYPASS_EN | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | RESERVED         |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | NONE             |
| 1h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 23        | 22       | 21         | 20              | 19       | 18       | 17       | 16               |
| RESERVED  | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | BYP_ON_LOC KLOSS |
| NONE      | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 1h               |
| 15        | 14       | 13         | 12              | 11       | 10       | 9        | 8                |
| PLL_EN    | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | INTL_BYP_EN      |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 7         | 6        | 5          | 4               | 3        | 2        | 1        | 0                |
| RESERVED  | RESERVED | CLK_4PH_EN | CLK_POSTDIV _EN | RESERVED | RESERVED | DSM_EN   | DAC_EN           |
| NONE      | NONE     | R/W        | R/W             | NONE     | NONE     | R/W      | R/W              |
| 0h        | 0h       | 0h         | 1h              | 0h       | 0h       | 0h       | 1h               |

## Table 14-6117. MAIN\_PLL\_MMR\_CFG\_PLL8\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                      |
|-------|-----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass enable. This controls the glitch-free bypass mux. The bypass_en bit should be set prior tomaking any changes to the PLL settings. 1'b0 - Synchronously select PLL and associated HSDIV clock outputs 1'b1 - Synchronously select the reference clock for all PLL and HSDIV clock outputs Reset Source: sys_por_arst_rst_n |
| 30:17 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |
| 16    | BYP_ON_LOCKLOSS | R/W    | 1h      | Bypass on loss of PLL lock. This bit controls the PLL bypass mux to automatically switch the clock source to the reference clock when the PLL losses lock. 1'b0 - Do not automatically switch to ref clock source on PLL lock loss 1'b1 - Switch to ref clock source when PLL losses lock Reset Source: sys_por_arst_rst_n       |
| 15    | PLL_EN          | R/W    | 0h      | PLL enable 1'b0 - PLL is disabled 1'b1 - PLL is enabled Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                         |
| 14:9  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-6117. MAIN\_PLL\_MMR\_CFG\_PLL8\_CTRL Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                     |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | INTL_BYP_EN    | R/W    | 0h      | PLL internal bypass enable. This is an asynchronous mux which can produce glitches on the outputclocks during switching. 1'b0 - Output clocks are derived from the VCO clock 1'b1 - Output clocks are derived from the FREF reference clock Reset Source: sys_por_arst_rst_n                    |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 5     | CLK_4PH_EN     | R/W    | 0h      | Enable 4-phase clock generator. This bit is ignored if clk_postdiv_en=0 1'b0 - 4-phase dividers disabled. FOUT1PHx and FOUTn clocks are held low. 1'b1 - 4-phase dividers enabled. FOUT1PH0/90/180/270 and FOUT2, FOUT3, FOUT4 clocks are enabled. Reset Source: sys_por_arst_rst_n             |
| 4     | CLK_POSTDIV_EN | R/W    | 1h      | Post divide CLK enable 1'b0 - Post divide powered down. FOUTPOSTDIV and all auxiliary PLL clocks (4-ohase and synchronous divided clocks) are held low 1'b1 - Post divide enabled. FOUTPOSTDIV, 4-phase and synchronous clocks are enabled. Reset Source: sys_por_arst_rst_n                    |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 1     | DSM_EN         | R/W    | 0h      | Delta-Sigma modulator enable 1'b0 - Delta-Sigma modulator is disabled (use integer divide mode) 1'b1 - Delta-Sigma modulator is enabled (use fractional divide mode) Reset Source: sys_por_arst_rst_n                                                                                           |
| 0     | DAC_EN         | R/W    | 1h      | Enable fractional noise canceling DAC This bit has no function (DAC is always disabled) in integer divide mode (when dsm_en=0) 1'b0 - Fractional NC DAC is disabled (for Test modes only) 1'b1 - Fractional NC DAC is enabled (ignored in integer divide mode) Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.72 MAIN\_PLL\_MMR\_CFG\_PLL8\_STAT Register

## 14.2.3.1.2.72.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_STAT Register (Offset = 8024h) [reset = 0h]

PLL8\_STAT - PLL8 Status

Return to Summary Table

## Table 14-6118. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8024h         |

## Figure 14-3034. MAIN\_PLL\_MMR\_CFG\_PLL8\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | LOCK     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6119. MAIN\_PLL\_MMR\_CFG\_PLL8\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                |
| 0     | LOCK     | R      | 0h      | PLL lock status. Software should wait for lock to be asserted before clearing the PLL_CTRL_bypass_en bit 1'b0 - PLL is not locked 1'b1 - PLL is locked Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.73 MAIN\_PLL\_MMR\_CFG\_PLL8\_FREQ\_CTRL0 Register

## 14.2.3.1.2.73.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_FREQ\_CTRL0 Register (Offset = 8030h) [reset = 10h]

PLL0\_FREQ\_CTRL0 - PLL8 Frequency Control 8 Register

Return to Summary Table

## Table 14-6120. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8030h         |

## Figure 14-3035. MAIN\_PLL\_MMR\_CFG\_PLL8\_FREQ\_CTRL0 Name Register

| 31        | 30       | 29                  | 28       | 27       | 26       | 25         | 24       |
|-----------|----------|---------------------|----------|----------|----------|------------|----------|
| RESERVED  | RESERVED | RESERVED            | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22        | 22       | 22                  | 22       | 22       | 22       | 22         | 22       |
| 21        | 21       | 21                  | 21       | 21       | 21       | 21         | 21       |
| 23 20 15  | 19       | 18                  | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12        | 12       | 12                  | 12       | 12       | 12       | 12         | 12       |
| 11        | 11       | 11                  | 11       | 11       | 11       | 11         | 11       |
| 10        | 10       | 10                  | 10       | 10       | 10       | 10         | 10       |
| 9 NONE 0h | 8        | RESERVED FB_DIV_INT | R/W 10h  | 7        | 6        | 5          | 4 0      |
| 3         | 3        | 3                   | 3        | 3        | 3        | 3          | 3        |
|           |          |                     |          | 2        | 2        | 2          | 2        |
|           |          |                     |          | 1        | 1        | 1          | 1        |
| 10h       |          |                     |          |          |          |            |          |

## Table 14-6121. MAIN\_PLL\_MMR\_CFG\_PLL8\_FREQ\_CTRL0 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                 |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                    |
| 11:0  | FB_DIV_INT | R/W    | 10h     | PLL feedback divider (integer portion) In Integer mode values of 16 - 3200 (dec) are supported. In Fractional mode values of 20 to 320 are supported. 12'h010 - Divide by 16 12'h011 - Divide by 17 : 12'h140 - Divide by 320 : 12'hC80 - Divide by 3200 12'hC81 - 12'hFFF - Not supported Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.74 MAIN\_PLL\_MMR\_CFG\_PLL8\_FREQ\_CTRL1 Register

## 14.2.3.1.2.74.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_FREQ\_CTRL1 Register (Offset = 8034h) [reset = 0h]

PLL8\_FREQ\_CTRL1 - PLL0 Frequency Control 1 Register

Return to Summary Table

## Table 14-6122. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8034h         |

## Figure 14-3036. MAIN\_PLL\_MMR\_CFG\_PLL8\_FREQ\_CTRL1 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-6123. MAIN\_PLL\_MMR\_CFG\_PLL8\_FREQ\_CTRL1 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                        |
| 23:0  | FB_DIV_FRAC | R/W    | 0h      | PLL feedback divider (fractional portion) Supports values of 0 to 0.999999940395. The total feedback divide value is (fb_div_int + fb_div_frac / (2^24)) 24'h000000 - 0 24'h000001 - .000000059605 (1/(2^24)) 24'h000002 - .000000119209 (2/(2^24)) : 24'h800000 - .500000000000 : 24'hFFFFFF - .999999940395 (1677215/(2^24)) Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.75 MAIN\_PLL\_MMR\_CFG\_PLL8\_DIV\_CTRL Register

## 14.2.3.1.2.75.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_DIV\_CTRL Register (Offset = 8038h) [reset = 1020001h]

PLL8\_DIV\_CTRL - PLL8 Output Clock Divider Register

Return to Summary Table

## Table 14-6124. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8038h         |

## Figure 14-3037. MAIN\_PLL\_MMR\_CFG\_PLL8\_DIV\_CTRL Name Register

| 31       | 30       | 29       | 28       | 27      | 26      | 25        |   24 |
|----------|----------|----------|----------|---------|---------|-----------|------|
|          |          | RESERVED |          |         |         | POST_DIV2 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 1h        |      |
| 23       | 22       | 21       | 20       | 19      | 18      | 17        |   16 |
|          |          | RESERVED |          |         |         | POST_DIV1 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 2h        |      |
| 15       | 14       | 13       | 12       | 11      | 10      | 9         |    8 |
|          |          |          | RESERVED |         |         |           |      |
|          |          |          | NONE     |         |         |           |      |
|          |          |          | 0h       |         |         |           |      |
| 7        | 6        | 5        | 4        | 3       | 2       | 1         |    0 |
| RESERVED | RESERVED |          | REF_DIV  | REF_DIV | REF_DIV |           |      |
| NONE     | NONE     |          | R/W      | R/W     | R/W     |           |      |
| 0h       | 0h       |          | 1h       | 1h      | 1h      |           |      |

## Table 14-6125. MAIN\_PLL\_MMR\_CFG\_PLL8\_DIV\_CTRL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:27 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 26:24 | POST_DIV2 | R/W    | 1h      | Secondary post divider. Supports values of 1-7 Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                                                                                                                      |
| 23:19 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 18:16 | POST_DIV1 | R/W    | 2h      | Primary post divider. To ensure correct operation, post_div1 must always be programmed to a value equal to or greater that post_div2. Supports values of 1-7i Field values (Others are reserved): 3'b000 - Reserved (do not use) 3'b001 - Divide by 1 3'b010 - Divide by 2 3'b011 - Divide by 3 3'b100 - Divide by 4 3'b101 - Divide by 5 3'b110 - Divide by 6 3'b111 - Divide by 7 Reset Source: sys_por_arst_rst_n |
| 15:6  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

## Table 14-6125. MAIN\_PLL\_MMR\_CFG\_PLL8\_DIV\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:0   | REF_DIV | R/W    | 1h      | Reference clock pre-divider. Supports values of 1-63 6'b000000 - Reserved /(do not use/) 6'b000001 - Divide by 1 6'b000010 - Divide by 2 : 6'b111111 - Divide by 63 Reset Source: sys_por_arst_rst_n |

<!-- image -->

14.2.3.1.2.76 MAIN\_PLL\_MMR\_CFG\_PLL8\_SS\_CTRL Register

## 14.2.3.1.2.76.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_SS\_CTRL Register (Offset = 8040h) [reset = 80000001h]

PLL\_SS\_CTRL register for pll8

Return to Summary Table

## Table 14-6126. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8040h         |

## Figure 14-3038. MAIN\_PLL\_MMR\_CFG\_PLL8\_SS\_CTRL Name Register

| 31        | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| BYPASS_EN | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | R/W             | R/W             |
| 1h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 23        | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
|           | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | RESERVED        | RESERVED        |
|           | R/W             | R/W             | R/W             | R/W             | R/W             | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 15        | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| RESET     | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7         | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
|           | RESERVED        |                 | DOWNSPREA D_EN  |                 | RESERVED        |                 | WAVE_SEL        |
|           | NONE            |                 | R/W             |                 | NONE            |                 | R/W             |
|           | 0h              |                 | 0h              |                 | 0h              |                 | 1h              |

## Table 14-6127. MAIN\_PLL\_MMR\_CFG\_PLL8\_SS\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                    |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass the SS modulator. 1'b0 - Spread spectrum modulation is enabled 1'b1 - SSMOD is bypassed. No modulation of PLL frequency Reset Source: sys_por_arst_rst_n                                |
| 30:26 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 25:18 | WV_TBLE_MAXADDR | R/W    | 0h      | Wave table max address. Indicates the maximum number of address bits used to access the external wave table. These bits are not used if PLL_CFG_ssm_wvtbl = 0 Reset Source: sys_por_arst_rst_n |
| 17:16 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 15    | RESET           | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in reset Reset Source: sys_por_arst_rst_n                                                                                                        |
| 14:5  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 4     | DOWNSPREAD_EN   | R/W    | 0h      | Selects center spread or down spread clock variance 1'b0 - Center spread 1'b1 - Down spread Reset Source: sys_por_arst_rst_n                                                                   |
| 3:1   | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |

<!-- image -->

## Table 14-6127. MAIN\_PLL\_MMR\_CFG\_PLL8\_SS\_CTRL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | WAVE_SEL | R/W    | 1h      | Wave pattern select External wave table should only be selected if PLL_CFG_ssm_wvtbl = 1 Field values (Others are reserved): 1'b0 - Use 128 point triangle wave table 1'b1 - Use external wave table Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.77 MAIN\_PLL\_MMR\_CFG\_PLL8\_SS\_SPREAD Register

## 14.2.3.1.2.77.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_SS\_SPREAD Register (Offset = 8044h) [reset = 10001h]

PLL\_SS\_SPREAD register for pll8

Return to Summary Table

## Table 14-6128. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8044h         |

## Figure 14-3039. MAIN\_PLL\_MMR\_CFG\_PLL8\_SS\_SPREAD Name Register

| 31          | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22          | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21          | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE  | 19       | 18               | 17       | 16       | RESERVED | MOD_DIV  | R/W      |
| 0h          | 0h       | 0h               | 0h       |          | 15       | 15       | 15       |
| 13          |          |                  |          | 14       |          |          | 10 8     |
|             |          |                  |          | 12       | 11       | 11       | 11       |
|             | 9        | RESERVED NONE 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2           | 2        | 2                | 2        | 2        | 2        | 2        | 2        |
| 1           | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED |          |          |          |
| SPREAD NONE |          |                  |          | R/W      |          | 0h       |          |
|             |          |                  | 1h       |          |          |          |          |

## Table 14-6129. MAIN\_PLL\_MMR\_CFG\_PLL8\_SS\_SPREAD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 19:16 | MOD_DIV  | R/W    | 1h      | Input clock divider. This divider sets the modulation frequency. Supports divide values of 1-15 Reset Source: sys_por_arst_rst_n                                                                |
| 15:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 4:0   | SPREAD   | R/W    | 1h      | Sets the spread modulation depth. The depth is spread*0.1% 5'b00000 - Reserved (don't use) 5'b00001 - 0.1% 5'b00010 - 0.2% : 5'b10000 - 1.6% : 5'b11111 - 3.1% Reset Source: sys_por_arst_rst_n |

14.2.3.1.2.78 MAIN\_PLL\_MMR\_CFG\_PLL8\_CAL\_CTRL Register

## 14.2.3.1.2.78.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_CAL\_CTRL Register (Offset = 8060h) [reset = 20000h]

PLL8\_CAL\_CTRL - PLL8 Calibration Control Register

Return to Summary Table

Table 14-6130. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8060h         |

## Figure 14-3040. MAIN\_PLL\_MMR\_CFG\_PLL8\_CAL\_CTRL Name Register

| 31      | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|---------|----------|----------|----------|----------|----------|----------|----------|
| CAL_EN  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23      | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|         | RESERVED |          | FAST_CAL | RESERVED | CAL_CNT  | CAL_CNT  | CAL_CNT  |
|         | NONE     |          | R/W      | NONE     | R/W      | R/W      | R/W      |
|         | 0h       |          | 0h       | 0h       | 2h       | 2h       | 2h       |
| 15      | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CAL_BYP | RESERVED | RESERVED | RESERVED | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | NONE     | NONE     | NONE     | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7       | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CAL_IN  | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6131. MAIN\_PLL\_MMR\_CFG\_PLL8\_CAL\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_EN   | R/W    | 0h      | Calibration enable to actively adjust for input skew 1'b0 - Disabled. Static phase offset determined by analog matching only 1'b1 - Enabled. Static phase offset adjusted by phase sensing at input Reset Source: sys_por_arst_rst_n |
| 30:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 20    | FAST_CAL | R/W    | 0h      | Fast calibration enabled 1'b0 - Normal operation 1'b1 - Used for initial calibration if initial value is not already known Reset Source: sys_por_arst_rst_n                                                                          |
| 19    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 18:16 | CAL_CNT  | R/W    | 2h      | Calibration loop programmable counter. Selects the number of PFD edges to wait after each calibration step defined by 2**cal_cnt Reset Source: sys_por_arst_rst_n                                                                    |
| 15    | CAL_BYP  | R/W    | 0h      | Calibration bypass 1'b0 - Use the calibration output to set the phase correction 1'b1 - Use the cal_in input value to set the phase correction Reset Source: sys_por_arst_rst_n                                                      |
| 14:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |

<!-- image -->

<!-- image -->

## Table 14-6131. MAIN\_PLL\_MMR\_CFG\_PLL8\_CAL\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:0  | CAL_IN  | R/W    | 0h      | Calibration input When cal_byp is 1'b0, this represents the initial condition for calibration. When cal_byp is 1'b1, this is the override value for calibration. Value is a signed integer with positive values delaying the faster path reset and negative values delaying the slower path reset. Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.79 MAIN\_PLL\_MMR\_CFG\_PLL8\_CAL\_STAT Register

## 14.2.3.1.2.79.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_CAL\_STAT Register (Offset = 8064h) [reset = 0h]

PLL8\_CAL\_STAT - PLL8 Calibration Status Register

Return to Summary Table

Table 14-6132. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8064h         |

## Figure 14-3041. MAIN\_PLL\_MMR\_CFG\_PLL8\_CAL\_STAT Name Register

| 31       | 30       | 29       | 28      | 27       | 26       | 25       | 24      |
|----------|----------|----------|---------|----------|----------|----------|---------|
| CAL_LOCK |          |          |         | RESERVED |          |          |         |
| R        |          |          |         | NONE     |          |          |         |
| 0h       |          |          |         | 0h       |          |          |         |
| 23       | 22       | 21       | 20      | 19       | 18       | 17       | 16      |
| RESERVED | RESERVED | RESERVED |         | LOCK_CNT | LOCK_CNT | LOCK_CNT |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 15       | 14       | 13       | 12      | 11       | 10       | 9        | 8       |
| RESERVED | RESERVED | RESERVED |         | CAL_OUT  | CAL_OUT  | CAL_OUT  |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 7        | 6        | 5        | 4       | 3        | 2        | 1        | 0       |
| CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT | CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT |
| R        | R        | R        | R       | R        | R        | R        | R       |
| 0h       | 0h       | 0h       | 0h      | 0h       | 0h       | 0h       | 0h      |

## Table 14-6133. MAIN\_PLL\_MMR\_CFG\_PLL8\_CAL\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_LOCK | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 30:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 19:16 | LOCK_CNT | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 15:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 11:0  | CAL_OUT  | R      | 0h      | Output of the calibration block if cal_byp = 1'b0. If cal_byp = 1'b1 it is a buffer version of cal_in[11:0]. Can be used to read the phase calibration state to for later use as an override value to bypass skew calibration Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.80 MAIN\_PLL\_MMR\_CFG\_PLL8\_HSDIV\_CTRL0 Register

## 14.2.3.1.2.80.1 MAIN\_PLL\_MMR\_CFG\_PLL8\_HSDIV\_CTRL0 Register (Offset = 8080h) [reset = 0h]

HSDIV\_CTRL0 register for pll8

Return to Summary Table

## Table 14-6134. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 8080h         |

## Figure 14-3042. MAIN\_PLL\_MMR\_CFG\_PLL8\_HSDIV\_CTRL0 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6135. MAIN\_PLL\_MMR\_CFG\_PLL8\_HSDIV\_CTRL0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.81 MAIN\_PLL\_MMR\_CFG\_PLL12\_PID Register

## 14.2.3.1.2.81.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_PID Register (Offset = C000h) [reset = 61801001h]

Peripheral Identification Register

Return to Summary Table

## Table 14-6136. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C000h         |

## Figure 14-3043. MAIN\_PLL\_MMR\_CFG\_PLL12\_PID Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SCHEME | SCHEME | BU     | BU     | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 1h     | 1h     | 2h     | 2h     | 180h   | 180h   | 180h   | 180h   |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| MISC   | MISC   | MISC   | MISC   | MISC   | MAJOR  | MAJOR  | MAJOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 2h     | 2h     | 2h     | 2h     | 2h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CUSTOM | CUSTOM | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 1h     | 1h     | 1h     | 1h     | 1h     | 1h     |

## Table 14-6137. MAIN\_PLL\_MMR\_CFG\_PLL12\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID follows new scheme Reset Source: sys_por_arst_rst_n       |
| 29:28 | BU      | R      | 2h      | Business Unit - Processors Reset Source: sys_por_arst_rst_n   |
| 27:16 | MODULE  | R      | 180h    | Module functional identifier Reset Source: sys_por_arst_rst_n |
| 15:11 | MISC    | R      | 2h      | Misc revision number Reset Source: sys_por_arst_rst_n         |
| 10:8  | MAJOR   | R      | 0h      | Major revision number Reset Source: sys_por_arst_rst_n        |
| 7:6   | CUSTOM  | R      | 0h      | custom revision number Reset Source: sys_por_arst_rst_n       |
| 5:0   | MINOR   | R      | 1h      | Minor revision number Reset Source: sys_por_arst_rst_n        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.82 MAIN\_PLL\_MMR\_CFG\_PLL12\_CFG Register

## 14.2.3.1.2.82.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_CFG Register (Offset = C008h) [reset = 10801h]

pll MMR Configuration

Return to Summary Table

## Table 14-6138. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C008h         |

## Figure 14-3044. MAIN\_PLL\_MMR\_CFG\_PLL12\_CFG Name Register

| 31          | 30          | 29          | 28          | 27                        | 26          | 25          | 24              |
|-------------|-------------|-------------|-------------|---------------------------|-------------|-------------|-----------------|
| HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT               | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT     |
| 22          | 22          | 22          | 22          | 22                        | 22          | 22          | 22              |
| 21          | 21          | 21          | 21          | 21                        | 21          | 21          | 21              |
| 23 20 15    | 19          | 18          | 17          | 16                        | HSDIV_PRSNT | 14          | R 1h 13         |
| 12          | 12          | 12          | 12          | 12                        | 12          | 12          | 12              |
| 11          | 11          | 11          | 11          | 11                        | 11          | 11          | 11              |
| 10          | 10          | 10          | 10          | 10                        | 10          | 10          | 10              |
| 9           | 8           | RESERVED 0h | NONE        | RESERVED SSM_WVTBL NONE R | 0h          | 0h          | SSM_TYPE R 1h 7 |
| 6           | 6           | 6           | 5           | 2 0                       | 4           | 4           | 3               |
|             |             | NONE        |             |                           | 1           | 1           | R               |
|             |             |             | 0h          | 0h                        | 1h          | 1h          |                 |

## Table 14-6139. MAIN\_PLL\_MMR\_CFG\_PLL12\_CFG Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | HSDIV_PRSNT | R      | 1h      | High Speed Divider Presence Each bit Indicates the presence of High Speed dividers 0-15. By definition HSDIV[4:0] are connected the PLL FOUTVCO output clock and HSDIV[15:5] are connected to the PLL FOUTPOSTDIV output clock Reset Source: sys_por_arst_rst_n |
| 15:13 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 12:11 | SSM_TYPE    | R      | 1h      | Spread spectrum module presence Field values (Others are reserved): 2'b00 - SSM is not present 2'b01 - SSM is present 2'b10 - Reserved 2'b11 - Reserved Reset Source: sys_por_arst_rst_n                                                                        |
| 10:9  | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 8     | SSM_WVTBL   | R      | 0h      | Spread spectrum wave table presence 1'b0 - SSM Wave table is not present 1'b1 - SSM Wave table is present Reset Source: sys_por_arst_rst_n                                                                                                                      |
| 7:2   | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |

<!-- image -->

## Table 14-6139. MAIN\_PLL\_MMR\_CFG\_PLL12\_CFG Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1:0   | PLL_TYPE | R      | 1h      | Indicates PLL type Field values (Others are reserved): 2'b00 - Fractional PLL 2'b01 - FractionalF PLL 2'b10 - De-Skew PLL Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.83 MAIN\_PLL\_MMR\_CFG\_PLL12\_LOCKKEY0 Register

## 14.2.3.1.2.83.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_LOCKKEY0 Register (Offset = C010h) [reset = 0h]

PLL12\_LOCKKEY0 - PLL12 Lock Key 0 Register

Return to Summary Table

## Table 14-6140. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C010h         |

## Figure 14-3045. MAIN\_PLL\_MMR\_CFG\_PLL12\_LOCKKEY0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24       |
|------|------|------|------|------|------|------|----------|
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16       |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8        |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0        |
|      |      |      | KEY  |      |      |      | UNLOCKED |
|      |      |      | R/W  |      |      |      | R        |
|      |      |      | 0h   |      |      |      | 0h       |

## Table 14-6141. MAIN\_PLL\_MMR\_CFG\_PLL12\_LOCKKEY0 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | KEY      | R/W    | 0h      | Write the kick0 unlock value followed by the kick1 unlock value to unlock the write-protected Partition12 registers Reset Source: srst_n              |
| 0     | UNLOCKED | R      | 0h      | Unlock status. When set, indicates that the proper unlock sequence has been performed and the partition is unlocked for Writing. Reset Source: srst_n |

## 14.2.3.1.2.84 MAIN\_PLL\_MMR\_CFG\_PLL12\_LOCKKEY1 Register

## 14.2.3.1.2.84.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_LOCKKEY1 Register (Offset = C014h) [reset = 0h]

PLL12\_LOCKKEY1 - PLL12 Lock Key 1 RegisterAddr

Return to Summary Table

## Table 14-6142. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C014h         |

## Figure 14-3046. MAIN\_PLL\_MMR\_CFG\_PLL12\_LOCKKEY1 Name Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-6143. MAIN\_PLL\_MMR\_CFG\_PLL12\_LOCKKEY1 Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                        |
|-------|--------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | LOCKKEY1_VAL | R/W    | 0h      | Write the kick1 unlock value after the kick0 unlock value to unlock the write-protected Partition12 registers Reset Source: srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.85 MAIN\_PLL\_MMR\_CFG\_PLL12\_CTRL Register

## 14.2.3.1.2.85.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_CTRL Register (Offset = C020h) [reset = 80010011h]

PLL12\_CTRL - PLL12 Control

Return to Summary Table

## Table 14-6144. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C020h         |

## Figure 14-3047. MAIN\_PLL\_MMR\_CFG\_PLL12\_CTRL Name Register

| 31        | 30       | 29         | 28              | 27       | 26       | 25       | 24               |
|-----------|----------|------------|-----------------|----------|----------|----------|------------------|
| BYPASS_EN | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | RESERVED         |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | NONE             |
| 1h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 23        | 22       | 21         | 20              | 19       | 18       | 17       | 16               |
| RESERVED  | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | BYP_ON_LOC KLOSS |
| NONE      | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 1h               |
| 15        | 14       | 13         | 12              | 11       | 10       | 9        | 8                |
| PLL_EN    | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | INTL_BYP_EN      |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 7         | 6        | 5          | 4               | 3        | 2        | 1        | 0                |
| RESERVED  | RESERVED | CLK_4PH_EN | CLK_POSTDIV _EN | RESERVED | RESERVED | DSM_EN   | DAC_EN           |
| NONE      | NONE     | R/W        | R/W             | NONE     | NONE     | R/W      | R/W              |
| 0h        | 0h       | 0h         | 1h              | 0h       | 0h       | 0h       | 1h               |

## Table 14-6145. MAIN\_PLL\_MMR\_CFG\_PLL12\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                      |
|-------|-----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass enable. This controls the glitch-free bypass mux. The bypass_en bit should be set prior tomaking any changes to the PLL settings. 1'b0 - Synchronously select PLL and associated HSDIV clock outputs 1'b1 - Synchronously select the reference clock for all PLL and HSDIV clock outputs Reset Source: sys_por_arst_rst_n |
| 30:17 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |
| 16    | BYP_ON_LOCKLOSS | R/W    | 1h      | Bypass on loss of PLL lock. This bit controls the PLL bypass mux to automatically switch the clock source to the reference clock when the PLL losses lock. 1'b0 - Do not automatically switch to ref clock source on PLL lock loss 1'b1 - Switch to ref clock source when PLL losses lock Reset Source: sys_por_arst_rst_n       |
| 15    | PLL_EN          | R/W    | 0h      | PLL enable 1'b0 - PLL is disabled 1'b1 - PLL is enabled Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                         |
| 14:9  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

## Table 14-6145. MAIN\_PLL\_MMR\_CFG\_PLL12\_CTRL Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                     |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | INTL_BYP_EN    | R/W    | 0h      | PLL internal bypass enable. This is an asynchronous mux which can produce glitches on the outputclocks during switching. 1'b0 - Output clocks are derived from the VCO clock 1'b1 - Output clocks are derived from the FREF reference clock Reset Source: sys_por_arst_rst_n                    |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 5     | CLK_4PH_EN     | R/W    | 0h      | Enable 4-phase clock generator. This bit is ignored if clk_postdiv_en=0 1'b0 - 4-phase dividers disabled. FOUT1PHx and FOUTn clocks are held low. 1'b1 - 4-phase dividers enabled. FOUT1PH0/90/180/270 and FOUT2, FOUT3, FOUT4 clocks are enabled. Reset Source: sys_por_arst_rst_n             |
| 4     | CLK_POSTDIV_EN | R/W    | 1h      | Post divide CLK enable 1'b0 - Post divide powered down. FOUTPOSTDIV and all auxiliary PLL clocks (4-ohase and synchronous divided clocks) are held low 1'b1 - Post divide enabled. FOUTPOSTDIV, 4-phase and synchronous clocks are enabled. Reset Source: sys_por_arst_rst_n                    |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 1     | DSM_EN         | R/W    | 0h      | Delta-Sigma modulator enable 1'b0 - Delta-Sigma modulator is disabled (use integer divide mode) 1'b1 - Delta-Sigma modulator is enabled (use fractional divide mode) Reset Source: sys_por_arst_rst_n                                                                                           |
| 0     | DAC_EN         | R/W    | 1h      | Enable fractional noise canceling DAC This bit has no function (DAC is always disabled) in integer divide mode (when dsm_en=0) 1'b0 - Fractional NC DAC is disabled (for Test modes only) 1'b1 - Fractional NC DAC is enabled (ignored in integer divide mode) Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.86 MAIN\_PLL\_MMR\_CFG\_PLL12\_STAT Register

## 14.2.3.1.2.86.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_STAT Register (Offset = C024h) [reset = 0h]

PLL12\_STAT - PLL12 Status

Return to Summary Table

## Table 14-6146. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C024h         |

## Figure 14-3048. MAIN\_PLL\_MMR\_CFG\_PLL12\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | LOCK     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6147. MAIN\_PLL\_MMR\_CFG\_PLL12\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                |
| 0     | LOCK     | R      | 0h      | PLL lock status. Software should wait for lock to be asserted before clearing the PLL_CTRL_bypass_en bit 1'b0 - PLL is not locked 1'b1 - PLL is locked Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.87 MAIN\_PLL\_MMR\_CFG\_PLL12\_FREQ\_CTRL0 Register

## 14.2.3.1.2.87.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_FREQ\_CTRL0 Register (Offset = C030h) [reset = 10h]

PLL0\_FREQ\_CTRL0 - PLL12 Frequency Control 12 Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C030h         |

## Table 14-6148. Instance Table

## Figure 14-3049. MAIN\_PLL\_MMR\_CFG\_PLL12\_FREQ\_CTRL0 Name Register

| 31        | 30       | 29                  | 28       | 27       | 26       | 25         | 24       |
|-----------|----------|---------------------|----------|----------|----------|------------|----------|
| RESERVED  | RESERVED | RESERVED            | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22        | 22       | 22                  | 22       | 22       | 22       | 22         | 22       |
| 21        | 21       | 21                  | 21       | 21       | 21       | 21         | 21       |
| 23 20 15  | 19       | 18                  | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12        | 12       | 12                  | 12       | 12       | 12       | 12         | 12       |
| 11        | 11       | 11                  | 11       | 11       | 11       | 11         | 11       |
| 10        | 10       | 10                  | 10       | 10       | 10       | 10         | 10       |
| 9 NONE 0h | 8        | RESERVED FB_DIV_INT | R/W 10h  | 7        | 6        | 5          | 4 0      |
| 3         | 3        | 3                   | 3        | 3        | 3        | 3          | 3        |
|           |          |                     |          | 2        | 2        | 2          | 2        |
|           |          |                     |          | 1        | 1        | 1          | 1        |
| 10h       |          |                     |          |          |          |            |          |

## Table 14-6149. MAIN\_PLL\_MMR\_CFG\_PLL12\_FREQ\_CTRL0 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                 |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                    |
| 11:0  | FB_DIV_INT | R/W    | 10h     | PLL feedback divider (integer portion) In Integer mode values of 16 - 3200 (dec) are supported. In Fractional mode values of 20 to 320 are supported. 12'h010 - Divide by 16 12'h011 - Divide by 17 : 12'h140 - Divide by 320 : 12'hC80 - Divide by 3200 12'hC81 - 12'hFFF - Not supported Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.88 MAIN\_PLL\_MMR\_CFG\_PLL12\_FREQ\_CTRL1 Register

## 14.2.3.1.2.88.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_FREQ\_CTRL1 Register (Offset = C034h) [reset = 0h]

PLL12\_FREQ\_CTRL1 - PLL0 Frequency Control 1 Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C034h         |

## Table 14-6150. Instance Table

## Figure 14-3050. MAIN\_PLL\_MMR\_CFG\_PLL12\_FREQ\_CTRL1 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-6151. MAIN\_PLL\_MMR\_CFG\_PLL12\_FREQ\_CTRL1 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                        |
| 23:0  | FB_DIV_FRAC | R/W    | 0h      | PLL feedback divider (fractional portion) Supports values of 0 to 0.999999940395. The total feedback divide value is (fb_div_int + fb_div_frac / (2^24)) 24'h000000 - 0 24'h000001 - .000000059605 (1/(2^24)) 24'h000002 - .000000119209 (2/(2^24)) : 24'h800000 - .500000000000 : 24'hFFFFFF - .999999940395 (1677215/(2^24)) Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.89 MAIN\_PLL\_MMR\_CFG\_PLL12\_DIV\_CTRL Register

## 14.2.3.1.2.89.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_DIV\_CTRL Register (Offset = C038h) [reset = 1020001h]

PLL12\_DIV\_CTRL - PLL12 Output Clock Divider Register

Return to Summary Table

## Table 14-6152. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C038h         |

## Figure 14-3051. MAIN\_PLL\_MMR\_CFG\_PLL12\_DIV\_CTRL Name Register

| 31       | 30       | 29       | 28       | 27      | 26      | 25        |   24 |
|----------|----------|----------|----------|---------|---------|-----------|------|
|          |          | RESERVED |          |         |         | POST_DIV2 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 1h        |      |
| 23       | 22       | 21       | 20       | 19      | 18      | 17        |   16 |
|          |          | RESERVED |          |         |         | POST_DIV1 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 2h        |      |
| 15       | 14       | 13       | 12       | 11      | 10      | 9         |    8 |
|          |          |          | RESERVED |         |         |           |      |
|          |          |          | NONE     |         |         |           |      |
|          |          |          | 0h       |         |         |           |      |
| 7        | 6        | 5        | 4        | 3       | 2       | 1         |    0 |
| RESERVED | RESERVED |          | REF_DIV  | REF_DIV | REF_DIV |           |      |
| NONE     | NONE     |          | R/W      | R/W     | R/W     |           |      |
| 0h       | 0h       |          | 1h       | 1h      | 1h      |           |      |

## Table 14-6153. MAIN\_PLL\_MMR\_CFG\_PLL12\_DIV\_CTRL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:27 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 26:24 | POST_DIV2 | R/W    | 1h      | Secondary post divider. Supports values of 1-7 Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                                                                                                                      |
| 23:19 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 18:16 | POST_DIV1 | R/W    | 2h      | Primary post divider. To ensure correct operation, post_div1 must always be programmed to a value equal to or greater that post_div2. Supports values of 1-7i Field values (Others are reserved): 3'b000 - Reserved (do not use) 3'b001 - Divide by 1 3'b010 - Divide by 2 3'b011 - Divide by 3 3'b100 - Divide by 4 3'b101 - Divide by 5 3'b110 - Divide by 6 3'b111 - Divide by 7 Reset Source: sys_por_arst_rst_n |
| 15:6  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

<!-- image -->

## Table 14-6153. MAIN\_PLL\_MMR\_CFG\_PLL12\_DIV\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:0   | REF_DIV | R/W    | 1h      | Reference clock pre-divider. Supports values of 1-63 6'b000000 - Reserved /(do not use/) 6'b000001 - Divide by 1 6'b000010 - Divide by 2 : 6'b111111 - Divide by 63 Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.90 MAIN\_PLL\_MMR\_CFG\_PLL12\_SS\_CTRL Register

## 14.2.3.1.2.90.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_SS\_CTRL Register (Offset = C040h) [reset = 80000000h]

PLL\_SS\_CTRL register for pll12

Return to Summary Table

## Table 14-6154. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C040h         |

## Figure 14-3052. MAIN\_PLL\_MMR\_CFG\_PLL12\_SS\_CTRL Name Register

| 31        | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| BYPASS_EN | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | R/W             | R/W             |
| 1h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 23        | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
|           | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | RESERVED        | RESERVED        |
|           | R/W             | R/W             | R/W             | R/W             | R/W             | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 15        | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| RESET     | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7         | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
|           | RESERVED        |                 | DOWNSPREA D_EN  |                 | RESERVED        |                 | WAVE_SEL        |
|           | NONE            |                 | R/W             |                 | NONE            |                 | R/W             |
|           | 0h              |                 | 0h              |                 | 0h              |                 | 0h              |

## Table 14-6155. MAIN\_PLL\_MMR\_CFG\_PLL12\_SS\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                    |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass the SS modulator. 1'b0 - Spread spectrum modulation is enabled 1'b1 - SSMOD is bypassed. No modulation of PLL frequency Reset Source: sys_por_arst_rst_n                                |
| 30:26 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 25:18 | WV_TBLE_MAXADDR | R/W    | 0h      | Wave table max address. Indicates the maximum number of address bits used to access the external wave table. These bits are not used if PLL_CFG_ssm_wvtbl = 0 Reset Source: sys_por_arst_rst_n |
| 17:16 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 15    | RESET           | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in reset Reset Source: sys_por_arst_rst_n                                                                                                        |
| 14:5  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 4     | DOWNSPREAD_EN   | R/W    | 0h      | Selects center spread or down spread clock variance 1'b0 - Center spread 1'b1 - Down spread Reset Source: sys_por_arst_rst_n                                                                   |
| 3:1   | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |

<!-- image -->

<!-- image -->

## Table 14-6155. MAIN\_PLL\_MMR\_CFG\_PLL12\_SS\_CTRL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | WAVE_SEL | R/W    | 0h      | Wave pattern select External wave table should only be selected if PLL_CFG_ssm_wvtbl = 1 Field values (Others are reserved): 1'b0 - Use 128 point triangle wave table 1'b1 - Use external wave table Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.91 MAIN\_PLL\_MMR\_CFG\_PLL12\_SS\_SPREAD Register

## 14.2.3.1.2.91.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_SS\_SPREAD Register (Offset = C044h) [reset = 10001h]

PLL\_SS\_SPREAD register for pll12

Return to Summary Table

## Table 14-6156. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C044h         |

## Figure 14-3053. MAIN\_PLL\_MMR\_CFG\_PLL12\_SS\_SPREAD Name Register

| 31          | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22          | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21          | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE  | 19       | 18               | 17       | 16       | RESERVED | MOD_DIV  | R/W      |
| 0h          | 0h       | 0h               | 0h       |          | 15       | 15       | 15       |
| 13          |          |                  |          | 14       |          |          | 10 8     |
|             |          |                  |          | 12       | 11       | 11       | 11       |
|             | 9        | RESERVED NONE 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2           | 2        | 2                | 2        | 2        | 2        | 2        | 2        |
| 1           | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED |          |          |          |
| SPREAD NONE |          |                  |          | R/W      |          | 0h       |          |
|             |          |                  | 1h       |          |          |          |          |

## Table 14-6157. MAIN\_PLL\_MMR\_CFG\_PLL12\_SS\_SPREAD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 19:16 | MOD_DIV  | R/W    | 1h      | Input clock divider. This divider sets the modulation frequency. Supports divide values of 1-15 Reset Source: sys_por_arst_rst_n                                                                |
| 15:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 4:0   | SPREAD   | R/W    | 1h      | Sets the spread modulation depth. The depth is spread*0.1% 5'b00000 - Reserved (don't use) 5'b00001 - 0.1% 5'b00010 - 0.2% : 5'b10000 - 1.6% : 5'b11111 - 3.1% Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.92 MAIN\_PLL\_MMR\_CFG\_PLL12\_CAL\_CTRL Register

## 14.2.3.1.2.92.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_CAL\_CTRL Register (Offset = C060h) [reset = 20000h]

PLL12\_CAL\_CTRL - PLL12 Calibration Control Register

Return to Summary Table

## Table 14-6158. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C060h         |

Figure 14-3054. MAIN\_PLL\_MMR\_CFG\_PLL12\_CAL\_CTRL Name Register

| 31      | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|---------|----------|----------|----------|----------|----------|----------|----------|
| CAL_EN  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23      | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|         | RESERVED |          | FAST_CAL | RESERVED | CAL_CNT  | CAL_CNT  | CAL_CNT  |
|         | NONE     |          | R/W      | NONE     | R/W      | R/W      | R/W      |
|         | 0h       |          | 0h       | 0h       | 2h       | 2h       | 2h       |
| 15      | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CAL_BYP | RESERVED | RESERVED | RESERVED | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | NONE     | NONE     | NONE     | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7       | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CAL_IN  | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6159. MAIN\_PLL\_MMR\_CFG\_PLL12\_CAL\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_EN   | R/W    | 0h      | Calibration enable to actively adjust for input skew 1'b0 - Disabled. Static phase offset determined by analog matching only 1'b1 - Enabled. Static phase offset adjusted by phase sensing at input Reset Source: sys_por_arst_rst_n |
| 30:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 20    | FAST_CAL | R/W    | 0h      | Fast calibration enabled 1'b0 - Normal operation 1'b1 - Used for initial calibration if initial value is not already known Reset Source: sys_por_arst_rst_n                                                                          |
| 19    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 18:16 | CAL_CNT  | R/W    | 2h      | Calibration loop programmable counter. Selects the number of PFD edges to wait after each calibration step defined by 2**cal_cnt Reset Source: sys_por_arst_rst_n                                                                    |
| 15    | CAL_BYP  | R/W    | 0h      | Calibration bypass 1'b0 - Use the calibration output to set the phase correction 1'b1 - Use the cal_in input value to set the phase correction Reset Source: sys_por_arst_rst_n                                                      |
| 14:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |

<!-- image -->

## Table 14-6159. MAIN\_PLL\_MMR\_CFG\_PLL12\_CAL\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:0  | CAL_IN  | R/W    | 0h      | Calibration input When cal_byp is 1'b0, this represents the initial condition for calibration. When cal_byp is 1'b1, this is the override value for calibration. Value is a signed integer with positive values delaying the faster path reset and negative values delaying the slower path reset. Reset Source: sys_por_arst_rst_n |

<!-- image -->

14.2.3.1.2.93 MAIN\_PLL\_MMR\_CFG\_PLL12\_CAL\_STAT Register

## 14.2.3.1.2.93.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_CAL\_STAT Register (Offset = C064h) [reset = 0h]

PLL12\_CAL\_STAT - PLL12 Calibration Status Register

Return to Summary Table

## Table 14-6160. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C064h         |

Figure 14-3055. MAIN\_PLL\_MMR\_CFG\_PLL12\_CAL\_STAT Name Register

| 31       | 30       | 29       | 28      | 27       | 26       | 25       | 24      |
|----------|----------|----------|---------|----------|----------|----------|---------|
| CAL_LOCK |          |          |         | RESERVED |          |          |         |
| R        |          |          |         | NONE     |          |          |         |
| 0h       |          |          |         | 0h       |          |          |         |
| 23       | 22       | 21       | 20      | 19       | 18       | 17       | 16      |
| RESERVED | RESERVED | RESERVED |         | LOCK_CNT | LOCK_CNT | LOCK_CNT |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 15       | 14       | 13       | 12      | 11       | 10       | 9        | 8       |
| RESERVED | RESERVED | RESERVED |         | CAL_OUT  | CAL_OUT  | CAL_OUT  |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 7        | 6        | 5        | 4       | 3        | 2        | 1        | 0       |
| CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT | CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT |
| R        | R        | R        | R       | R        | R        | R        | R       |
| 0h       | 0h       | 0h       | 0h      | 0h       | 0h       | 0h       | 0h      |

## Table 14-6161. MAIN\_PLL\_MMR\_CFG\_PLL12\_CAL\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_LOCK | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 30:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 19:16 | LOCK_CNT | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 15:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 11:0  | CAL_OUT  | R      | 0h      | Output of the calibration block if cal_byp = 1'b0. If cal_byp = 1'b1 it is a buffer version of cal_in[11:0]. Can be used to read the phase calibration state to for later use as an override value to bypass skew calibration Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.94 MAIN\_PLL\_MMR\_CFG\_PLL12\_HSDIV\_CTRL0 Register

## 14.2.3.1.2.94.1 MAIN\_PLL\_MMR\_CFG\_PLL12\_HSDIV\_CTRL0 Register (Offset = C080h) [reset = 0h]

HSDIV\_CTRL0 register for pll12

Return to Summary Table

## Table 14-6162. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 C080h         |

Figure 14-3056. MAIN\_PLL\_MMR\_CFG\_PLL12\_HSDIV\_CTRL0 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6163. MAIN\_PLL\_MMR\_CFG\_PLL12\_HSDIV\_CTRL0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

14.2.3.1.2.95 MAIN\_PLL\_MMR\_CFG\_PLL15\_PID Register

## 14.2.3.1.2.95.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_PID Register (Offset = F000h) [reset = 61801001h]

Peripheral Identification Register

Return to Summary Table

## Table 14-6164. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F000h         |

## Figure 14-3057. MAIN\_PLL\_MMR\_CFG\_PLL15\_PID Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SCHEME | SCHEME | BU     | BU     | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 1h     | 1h     | 2h     | 2h     | 180h   | 180h   | 180h   | 180h   |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| MISC   | MISC   | MISC   | MISC   | MISC   | MAJOR  | MAJOR  | MAJOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 2h     | 2h     | 2h     | 2h     | 2h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CUSTOM | CUSTOM | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 1h     | 1h     | 1h     | 1h     | 1h     | 1h     |

## Table 14-6165. MAIN\_PLL\_MMR\_CFG\_PLL15\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID follows new scheme Reset Source: sys_por_arst_rst_n       |
| 29:28 | BU      | R      | 2h      | Business Unit - Processors Reset Source: sys_por_arst_rst_n   |
| 27:16 | MODULE  | R      | 180h    | Module functional identifier Reset Source: sys_por_arst_rst_n |
| 15:11 | MISC    | R      | 2h      | Misc revision number Reset Source: sys_por_arst_rst_n         |
| 10:8  | MAJOR   | R      | 0h      | Major revision number Reset Source: sys_por_arst_rst_n        |
| 7:6   | CUSTOM  | R      | 0h      | custom revision number Reset Source: sys_por_arst_rst_n       |
| 5:0   | MINOR   | R      | 1h      | Minor revision number Reset Source: sys_por_arst_rst_n        |

## 14.2.3.1.2.96 MAIN\_PLL\_MMR\_CFG\_PLL15\_CFG Register

## 14.2.3.1.2.96.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_CFG Register (Offset = F008h) [reset = 30801h]

pll MMR Configuration

Return to Summary Table

## Table 14-6166. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F008h         |

## Figure 14-3058. MAIN\_PLL\_MMR\_CFG\_PLL15\_CFG Name Register

| 31          | 30          | 29          | 28          | 27                        | 26          | 25          | 24              |
|-------------|-------------|-------------|-------------|---------------------------|-------------|-------------|-----------------|
| HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT               | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT     |
| 22          | 22          | 22          | 22          | 22                        | 22          | 22          | 22              |
| 21          | 21          | 21          | 21          | 21                        | 21          | 21          | 21              |
| 23 20 15    | 19          | 18          | 17          | 16 10                     | HSDIV_PRSNT | 14          | R 3h 13         |
| 12          | 12          | 12          | 12          | 12                        | 12          | 12          | 12              |
| 11          | 11          | 11          | 11          | 11                        | 11          | 11          | 11              |
| 9           | 8           | RESERVED 0h | NONE        | RESERVED SSM_WVTBL NONE R | 0h          | 0h          | SSM_TYPE R 1h 7 |
| 6           | 6           | 6           | 5           | 2 0                       | 4           | 4           | 3               |
|             |             | NONE        |             |                           | 1           | 1           | R               |
|             |             |             | 0h          | 0h                        | 1h          | 1h          |                 |

## Table 14-6167. MAIN\_PLL\_MMR\_CFG\_PLL15\_CFG Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | HSDIV_PRSNT | R      | 3h      | High Speed Divider Presence Each bit Indicates the presence of High Speed dividers 0-15. By definition HSDIV[4:0] are connected the PLL FOUTVCO output clock and HSDIV[15:5] are connected to the PLL FOUTPOSTDIV output clock Reset Source: sys_por_arst_rst_n |
| 15:13 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 12:11 | SSM_TYPE    | R      | 1h      | Spread spectrum module presence Field values (Others are reserved): 2'b00 - SSM is not present 2'b01 - SSM is present 2'b10 - Reserved 2'b11 - Reserved Reset Source: sys_por_arst_rst_n                                                                        |
| 10:9  | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 8     | SSM_WVTBL   | R      | 0h      | Spread spectrum wave table presence 1'b0 - SSM Wave table is not present 1'b1 - SSM Wave table is present Reset Source: sys_por_arst_rst_n                                                                                                                      |
| 7:2   | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-6167. MAIN\_PLL\_MMR\_CFG\_PLL15\_CFG Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1:0   | PLL_TYPE | R      | 1h      | Indicates PLL type Field values (Others are reserved): 2'b00 - Fractional PLL 2'b01 - FractionalF PLL 2'b10 - De-Skew PLL Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.97 MAIN\_PLL\_MMR\_CFG\_PLL15\_LOCKKEY0 Register

## 14.2.3.1.2.97.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_LOCKKEY0 Register (Offset = F010h) [reset = 0h]

PLL15\_LOCKKEY0 - PLL15 Lock Key 0 Register

Return to Summary Table

## Table 14-6168. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F010h         |

Figure 14-3059. MAIN\_PLL\_MMR\_CFG\_PLL15\_LOCKKEY0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24       |
|------|------|------|------|------|------|------|----------|
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16       |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8        |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0        |
|      |      |      | KEY  |      |      |      | UNLOCKED |
|      |      |      | R/W  |      |      |      | R        |
|      |      |      | 0h   |      |      |      | 0h       |

## Table 14-6169. MAIN\_PLL\_MMR\_CFG\_PLL15\_LOCKKEY0 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | KEY      | R/W    | 0h      | Write the kick0 unlock value followed by the kick1 unlock value to unlock the write-protected Partition15 registers Reset Source: srst_n              |
| 0     | UNLOCKED | R      | 0h      | Unlock status. When set, indicates that the proper unlock sequence has been performed and the partition is unlocked for Writing. Reset Source: srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.98 MAIN\_PLL\_MMR\_CFG\_PLL15\_LOCKKEY1 Register

## 14.2.3.1.2.98.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_LOCKKEY1 Register (Offset = F014h) [reset = 0h]

PLL15\_LOCKKEY1 - PLL15 Lock Key 1 RegisterAddr

Return to Summary Table

## Table 14-6170. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F014h         |

## Figure 14-3060. MAIN\_PLL\_MMR\_CFG\_PLL15\_LOCKKEY1 Name Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-6171. MAIN\_PLL\_MMR\_CFG\_PLL15\_LOCKKEY1 Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                        |
|-------|--------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | LOCKKEY1_VAL | R/W    | 0h      | Write the kick1 unlock value after the kick0 unlock value to unlock the write-protected Partition15 registers Reset Source: srst_n |

## 14.2.3.1.2.99 MAIN\_PLL\_MMR\_CFG\_PLL15\_CTRL Register

## 14.2.3.1.2.99.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_CTRL Register (Offset = F020h) [reset = 80010011h]

PLL15\_CTRL - PLL15 Control

Return to Summary Table

## Table 14-6172. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F020h         |

## Figure 14-3061. MAIN\_PLL\_MMR\_CFG\_PLL15\_CTRL Name Register

| 31        | 30       | 29         | 28              | 27       | 26       | 25       | 24               |
|-----------|----------|------------|-----------------|----------|----------|----------|------------------|
| BYPASS_EN | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | RESERVED         |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | NONE             |
| 1h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 23        | 22       | 21         | 20              | 19       | 18       | 17       | 16               |
| RESERVED  | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | BYP_ON_LOC KLOSS |
| NONE      | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 1h               |
| 15        | 14       | 13         | 12              | 11       | 10       | 9        | 8                |
| PLL_EN    | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | INTL_BYP_EN      |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 7         | 6        | 5          | 4               | 3        | 2        | 1        | 0                |
| RESERVED  | RESERVED | CLK_4PH_EN | CLK_POSTDIV _EN | RESERVED | RESERVED | DSM_EN   | DAC_EN           |
| NONE      | NONE     | R/W        | R/W             | NONE     | NONE     | R/W      | R/W              |
| 0h        | 0h       | 0h         | 1h              | 0h       | 0h       | 0h       | 1h               |

## Table 14-6173. MAIN\_PLL\_MMR\_CFG\_PLL15\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                      |
|-------|-----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass enable. This controls the glitch-free bypass mux. The bypass_en bit should be set prior tomaking any changes to the PLL settings. 1'b0 - Synchronously select PLL and associated HSDIV clock outputs 1'b1 - Synchronously select the reference clock for all PLL and HSDIV clock outputs Reset Source: sys_por_arst_rst_n |
| 30:17 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |
| 16    | BYP_ON_LOCKLOSS | R/W    | 1h      | Bypass on loss of PLL lock. This bit controls the PLL bypass mux to automatically switch the clock source to the reference clock when the PLL losses lock. 1'b0 - Do not automatically switch to ref clock source on PLL lock loss 1'b1 - Switch to ref clock source when PLL losses lock Reset Source: sys_por_arst_rst_n       |
| 15    | PLL_EN          | R/W    | 0h      | PLL enable 1'b0 - PLL is disabled 1'b1 - PLL is enabled Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                         |
| 14:9  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-6173. MAIN\_PLL\_MMR\_CFG\_PLL15\_CTRL Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                     |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | INTL_BYP_EN    | R/W    | 0h      | PLL internal bypass enable. This is an asynchronous mux which can produce glitches on the outputclocks during switching. 1'b0 - Output clocks are derived from the VCO clock 1'b1 - Output clocks are derived from the FREF reference clock Reset Source: sys_por_arst_rst_n                    |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 5     | CLK_4PH_EN     | R/W    | 0h      | Enable 4-phase clock generator. This bit is ignored if clk_postdiv_en=0 1'b0 - 4-phase dividers disabled. FOUT1PHx and FOUTn clocks are held low. 1'b1 - 4-phase dividers enabled. FOUT1PH0/90/180/270 and FOUT2, FOUT3, FOUT4 clocks are enabled. Reset Source: sys_por_arst_rst_n             |
| 4     | CLK_POSTDIV_EN | R/W    | 1h      | Post divide CLK enable 1'b0 - Post divide powered down. FOUTPOSTDIV and all auxiliary PLL clocks (4-ohase and synchronous divided clocks) are held low 1'b1 - Post divide enabled. FOUTPOSTDIV, 4-phase and synchronous clocks are enabled. Reset Source: sys_por_arst_rst_n                    |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 1     | DSM_EN         | R/W    | 0h      | Delta-Sigma modulator enable 1'b0 - Delta-Sigma modulator is disabled (use integer divide mode) 1'b1 - Delta-Sigma modulator is enabled (use fractional divide mode) Reset Source: sys_por_arst_rst_n                                                                                           |
| 0     | DAC_EN         | R/W    | 1h      | Enable fractional noise canceling DAC This bit has no function (DAC is always disabled) in integer divide mode (when dsm_en=0) 1'b0 - Fractional NC DAC is disabled (for Test modes only) 1'b1 - Fractional NC DAC is enabled (ignored in integer divide mode) Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.100 MAIN\_PLL\_MMR\_CFG\_PLL15\_STAT Register

## 14.2.3.1.2.100.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_STAT Register (Offset = F024h) [reset = 0h]

PLL15\_STAT - PLL15 Status

Return to Summary Table

## Table 14-6174. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F024h         |

## Figure 14-3062. MAIN\_PLL\_MMR\_CFG\_PLL15\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | LOCK     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6175. MAIN\_PLL\_MMR\_CFG\_PLL15\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                |
| 0     | LOCK     | R      | 0h      | PLL lock status. Software should wait for lock to be asserted before clearing the PLL_CTRL_bypass_en bit 1'b0 - PLL is not locked 1'b1 - PLL is locked Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.101 MAIN\_PLL\_MMR\_CFG\_PLL15\_FREQ\_CTRL0 Register

## 14.2.3.1.2.101.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_FREQ\_CTRL0 Register (Offset = F030h) [reset = 10h]

PLL0\_FREQ\_CTRL0 - PLL15 Frequency Control 15 Register

Return to Summary Table

## Table 14-6176. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F030h         |

Figure 14-3063. MAIN\_PLL\_MMR\_CFG\_PLL15\_FREQ\_CTRL0 Name Register

| 31        | 30       | 29                  | 28       | 27       | 26       | 25         | 24       |
|-----------|----------|---------------------|----------|----------|----------|------------|----------|
| RESERVED  | RESERVED | RESERVED            | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22        | 22       | 22                  | 22       | 22       | 22       | 22         | 22       |
| 21        | 21       | 21                  | 21       | 21       | 21       | 21         | 21       |
| 23 20 15  | 19       | 18                  | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12        | 12       | 12                  | 12       | 12       | 12       | 12         | 12       |
| 11        | 11       | 11                  | 11       | 11       | 11       | 11         | 11       |
| 10        | 10       | 10                  | 10       | 10       | 10       | 10         | 10       |
| 9 NONE 0h | 8        | RESERVED FB_DIV_INT | R/W 10h  | 7        | 6        | 5          | 4 0      |
| 3         | 3        | 3                   | 3        | 3        | 3        | 3          | 3        |
|           |          |                     |          | 2        | 2        | 2          | 2        |
|           |          |                     |          | 1        | 1        | 1          | 1        |
| 10h       |          |                     |          |          |          |            |          |

## Table 14-6177. MAIN\_PLL\_MMR\_CFG\_PLL15\_FREQ\_CTRL0 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                 |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                    |
| 11:0  | FB_DIV_INT | R/W    | 10h     | PLL feedback divider (integer portion) In Integer mode values of 16 - 3200 (dec) are supported. In Fractional mode values of 20 to 320 are supported. 12'h010 - Divide by 16 12'h011 - Divide by 17 : 12'h140 - Divide by 320 : 12'hC80 - Divide by 3200 12'hC81 - 12'hFFF - Not supported Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.102 MAIN\_PLL\_MMR\_CFG\_PLL15\_FREQ\_CTRL1 Register

## 14.2.3.1.2.102.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_FREQ\_CTRL1 Register (Offset = F034h) [reset = 0h]

PLL15\_FREQ\_CTRL1 - PLL0 Frequency Control 1 Register

Return to Summary Table

## Table 14-6178. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F034h         |

## Figure 14-3064. MAIN\_PLL\_MMR\_CFG\_PLL15\_FREQ\_CTRL1 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-6179. MAIN\_PLL\_MMR\_CFG\_PLL15\_FREQ\_CTRL1 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                        |
| 23:0  | FB_DIV_FRAC | R/W    | 0h      | PLL feedback divider (fractional portion) Supports values of 0 to 0.999999940395. The total feedback divide value is (fb_div_int + fb_div_frac / (2^24)) 24'h000000 - 0 24'h000001 - .000000059605 (1/(2^24)) 24'h000002 - .000000119209 (2/(2^24)) : 24'h800000 - .500000000000 : 24'hFFFFFF - .999999940395 (1677215/(2^24)) Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.103 MAIN\_PLL\_MMR\_CFG\_PLL15\_DIV\_CTRL Register

## 14.2.3.1.2.103.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_DIV\_CTRL Register (Offset = F038h) [reset = 1020001h]

PLL15\_DIV\_CTRL - PLL15 Output Clock Divider Register

Return to Summary Table

## Table 14-6180. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F038h         |

## Figure 14-3065. MAIN\_PLL\_MMR\_CFG\_PLL15\_DIV\_CTRL Name Register

| 31       | 30       | 29       | 28       | 27      | 26      | 25        |   24 |
|----------|----------|----------|----------|---------|---------|-----------|------|
|          |          | RESERVED |          |         |         | POST_DIV2 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 1h        |      |
| 23       | 22       | 21       | 20       | 19      | 18      | 17        |   16 |
|          |          | RESERVED |          |         |         | POST_DIV1 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 2h        |      |
| 15       | 14       | 13       | 12       | 11      | 10      | 9         |    8 |
|          |          |          | RESERVED |         |         |           |      |
|          |          |          | NONE     |         |         |           |      |
|          |          |          | 0h       |         |         |           |      |
| 7        | 6        | 5        | 4        | 3       | 2       | 1         |    0 |
| RESERVED | RESERVED |          | REF_DIV  | REF_DIV | REF_DIV |           |      |
| NONE     | NONE     |          | R/W      | R/W     | R/W     |           |      |
| 0h       | 0h       |          | 1h       | 1h      | 1h      |           |      |

## Table 14-6181. MAIN\_PLL\_MMR\_CFG\_PLL15\_DIV\_CTRL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:27 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 26:24 | POST_DIV2 | R/W    | 1h      | Secondary post divider. Supports values of 1-7 Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                                                                                                                      |
| 23:19 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 18:16 | POST_DIV1 | R/W    | 2h      | Primary post divider. To ensure correct operation, post_div1 must always be programmed to a value equal to or greater that post_div2. Supports values of 1-7i Field values (Others are reserved): 3'b000 - Reserved (do not use) 3'b001 - Divide by 1 3'b010 - Divide by 2 3'b011 - Divide by 3 3'b100 - Divide by 4 3'b101 - Divide by 5 3'b110 - Divide by 6 3'b111 - Divide by 7 Reset Source: sys_por_arst_rst_n |
| 15:6  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

## Table 14-6181. MAIN\_PLL\_MMR\_CFG\_PLL15\_DIV\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:0   | REF_DIV | R/W    | 1h      | Reference clock pre-divider. Supports values of 1-63 6'b000000 - Reserved /(do not use/) 6'b000001 - Divide by 1 6'b000010 - Divide by 2 : 6'b111111 - Divide by 63 Reset Source: sys_por_arst_rst_n |

<!-- image -->

14.2.3.1.2.104 MAIN\_PLL\_MMR\_CFG\_PLL15\_SS\_CTRL Register

## 14.2.3.1.2.104.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_SS\_CTRL Register (Offset = F040h) [reset = 80000000h]

PLL\_SS\_CTRL register for pll15

Return to Summary Table

## Table 14-6182. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F040h         |

## Figure 14-3066. MAIN\_PLL\_MMR\_CFG\_PLL15\_SS\_CTRL Name Register

| 31        | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| BYPASS_EN | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | R/W             | R/W             |
| 1h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 23        | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
|           | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | RESERVED        | RESERVED        |
|           | R/W             | R/W             | R/W             | R/W             | R/W             | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 15        | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| RESET     | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7         | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
|           | RESERVED        |                 | DOWNSPREA D_EN  |                 | RESERVED        |                 | WAVE_SEL        |
|           | NONE            |                 | R/W             |                 | NONE            |                 | R/W             |
|           | 0h              |                 | 0h              |                 | 0h              |                 | 0h              |

## Table 14-6183. MAIN\_PLL\_MMR\_CFG\_PLL15\_SS\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                    |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass the SS modulator. 1'b0 - Spread spectrum modulation is enabled 1'b1 - SSMOD is bypassed. No modulation of PLL frequency Reset Source: sys_por_arst_rst_n                                |
| 30:26 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 25:18 | WV_TBLE_MAXADDR | R/W    | 0h      | Wave table max address. Indicates the maximum number of address bits used to access the external wave table. These bits are not used if PLL_CFG_ssm_wvtbl = 0 Reset Source: sys_por_arst_rst_n |
| 17:16 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 15    | RESET           | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in reset Reset Source: sys_por_arst_rst_n                                                                                                        |
| 14:5  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 4     | DOWNSPREAD_EN   | R/W    | 0h      | Selects center spread or down spread clock variance 1'b0 - Center spread 1'b1 - Down spread Reset Source: sys_por_arst_rst_n                                                                   |
| 3:1   | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |

<!-- image -->

## Table 14-6183. MAIN\_PLL\_MMR\_CFG\_PLL15\_SS\_CTRL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | WAVE_SEL | R/W    | 0h      | Wave pattern select External wave table should only be selected if PLL_CFG_ssm_wvtbl = 1 Field values (Others are reserved): 1'b0 - Use 128 point triangle wave table 1'b1 - Use external wave table Reset Source: sys_por_arst_rst_n |

<!-- image -->

14.2.3.1.2.105 MAIN\_PLL\_MMR\_CFG\_PLL15\_SS\_SPREAD Register

## 14.2.3.1.2.105.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_SS\_SPREAD Register (Offset = F044h) [reset = 10001h]

PLL\_SS\_SPREAD register for pll15

Return to Summary Table

## Table 14-6184. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F044h         |

## Figure 14-3067. MAIN\_PLL\_MMR\_CFG\_PLL15\_SS\_SPREAD Name Register

| 31          | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22          | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21          | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE  | 19       | 18               | 17       | 16       | RESERVED | MOD_DIV  | R/W      |
| 0h          | 0h       | 0h               | 0h       |          | 15       | 15       | 15       |
| 13          |          |                  |          | 14       |          |          | 10 8     |
|             |          |                  |          | 12       | 11       | 11       | 11       |
|             | 9        | RESERVED NONE 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2           | 2        | 2                | 2        | 2        | 2        | 2        | 2        |
| 1           | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED |          |          |          |
| SPREAD NONE |          |                  |          | R/W      |          | 0h       |          |
|             |          |                  | 1h       |          |          |          |          |

## Table 14-6185. MAIN\_PLL\_MMR\_CFG\_PLL15\_SS\_SPREAD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 19:16 | MOD_DIV  | R/W    | 1h      | Input clock divider. This divider sets the modulation frequency. Supports divide values of 1-15 Reset Source: sys_por_arst_rst_n                                                                |
| 15:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 4:0   | SPREAD   | R/W    | 1h      | Sets the spread modulation depth. The depth is spread*0.1% 5'b00000 - Reserved (don't use) 5'b00001 - 0.1% 5'b00010 - 0.2% : 5'b10000 - 1.6% : 5'b11111 - 3.1% Reset Source: sys_por_arst_rst_n |

14.2.3.1.2.106 MAIN\_PLL\_MMR\_CFG\_PLL15\_CAL\_CTRL Register

## 14.2.3.1.2.106.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_CAL\_CTRL Register (Offset = F060h) [reset = 20000h]

PLL15\_CAL\_CTRL - PLL15 Calibration Control Register

Return to Summary Table

Table 14-6186. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F060h         |

Figure 14-3068. MAIN\_PLL\_MMR\_CFG\_PLL15\_CAL\_CTRL Name Register

| 31      | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|---------|----------|----------|----------|----------|----------|----------|----------|
| CAL_EN  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23      | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|         | RESERVED |          | FAST_CAL | RESERVED | CAL_CNT  | CAL_CNT  | CAL_CNT  |
|         | NONE     |          | R/W      | NONE     | R/W      | R/W      | R/W      |
|         | 0h       |          | 0h       | 0h       | 2h       | 2h       | 2h       |
| 15      | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CAL_BYP | RESERVED | RESERVED | RESERVED | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | NONE     | NONE     | NONE     | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7       | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CAL_IN  | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6187. MAIN\_PLL\_MMR\_CFG\_PLL15\_CAL\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_EN   | R/W    | 0h      | Calibration enable to actively adjust for input skew 1'b0 - Disabled. Static phase offset determined by analog matching only 1'b1 - Enabled. Static phase offset adjusted by phase sensing at input Reset Source: sys_por_arst_rst_n |
| 30:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 20    | FAST_CAL | R/W    | 0h      | Fast calibration enabled 1'b0 - Normal operation 1'b1 - Used for initial calibration if initial value is not already known Reset Source: sys_por_arst_rst_n                                                                          |
| 19    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 18:16 | CAL_CNT  | R/W    | 2h      | Calibration loop programmable counter. Selects the number of PFD edges to wait after each calibration step defined by 2**cal_cnt Reset Source: sys_por_arst_rst_n                                                                    |
| 15    | CAL_BYP  | R/W    | 0h      | Calibration bypass 1'b0 - Use the calibration output to set the phase correction 1'b1 - Use the cal_in input value to set the phase correction Reset Source: sys_por_arst_rst_n                                                      |
| 14:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |

<!-- image -->

<!-- image -->

## Table 14-6187. MAIN\_PLL\_MMR\_CFG\_PLL15\_CAL\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:0  | CAL_IN  | R/W    | 0h      | Calibration input When cal_byp is 1'b0, this represents the initial condition for calibration. When cal_byp is 1'b1, this is the override value for calibration. Value is a signed integer with positive values delaying the faster path reset and negative values delaying the slower path reset. Reset Source: sys_por_arst_rst_n |

14.2.3.1.2.107 MAIN\_PLL\_MMR\_CFG\_PLL15\_CAL\_STAT Register

## 14.2.3.1.2.107.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_CAL\_STAT Register (Offset = F064h) [reset = 0h]

PLL15\_CAL\_STAT - PLL15 Calibration Status Register

Return to Summary Table

Table 14-6188. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F064h         |

Figure 14-3069. MAIN\_PLL\_MMR\_CFG\_PLL15\_CAL\_STAT Name Register

| 31       | 30       | 29       | 28      | 27       | 26       | 25       | 24      |
|----------|----------|----------|---------|----------|----------|----------|---------|
| CAL_LOCK |          |          |         | RESERVED |          |          |         |
| R        |          |          |         | NONE     |          |          |         |
| 0h       |          |          |         | 0h       |          |          |         |
| 23       | 22       | 21       | 20      | 19       | 18       | 17       | 16      |
| RESERVED | RESERVED | RESERVED |         | LOCK_CNT | LOCK_CNT | LOCK_CNT |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 15       | 14       | 13       | 12      | 11       | 10       | 9        | 8       |
| RESERVED | RESERVED | RESERVED |         | CAL_OUT  | CAL_OUT  | CAL_OUT  |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 7        | 6        | 5        | 4       | 3        | 2        | 1        | 0       |
| CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT | CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT |
| R        | R        | R        | R       | R        | R        | R        | R       |
| 0h       | 0h       | 0h       | 0h      | 0h       | 0h       | 0h       | 0h      |

## Table 14-6189. MAIN\_PLL\_MMR\_CFG\_PLL15\_CAL\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_LOCK | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 30:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 19:16 | LOCK_CNT | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 15:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 11:0  | CAL_OUT  | R      | 0h      | Output of the calibration block if cal_byp = 1'b0. If cal_byp = 1'b1 it is a buffer version of cal_in[11:0]. Can be used to read the phase calibration state to for later use as an override value to bypass skew calibration Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.108 MAIN\_PLL\_MMR\_CFG\_PLL15\_HSDIV\_CTRL0 Register

## 14.2.3.1.2.108.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_HSDIV\_CTRL0 Register (Offset = F080h) [reset = 8000h]

HSDIV\_CTRL0 register for pll15

Return to Summary Table

## Table 14-6190. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F080h         |

## Figure 14-3070. MAIN\_PLL\_MMR\_CFG\_PLL15\_HSDIV\_CTRL0 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 1h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6191. MAIN\_PLL\_MMR\_CFG\_PLL15\_HSDIV\_CTRL0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 1h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.109 MAIN\_PLL\_MMR\_CFG\_PLL15\_HSDIV\_CTRL1 Register

## 14.2.3.1.2.109.1 MAIN\_PLL\_MMR\_CFG\_PLL15\_HSDIV\_CTRL1 Register (Offset = F084h) [reset = 0h]

HSDIV\_CTRL1 register for pll15

Return to Summary Table

## Table 14-6192. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0068 F084h         |

## Figure 14-3071. MAIN\_PLL\_MMR\_CFG\_PLL15\_HSDIV\_CTRL1 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6193. MAIN\_PLL\_MMR\_CFG\_PLL15\_HSDIV\_CTRL1 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.110 MAIN\_PLL\_MMR\_CFG\_PLL16\_PID Register

## 14.2.3.1.2.110.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_PID Register (Offset = 10000h) [reset = 61801001h]

Peripheral Identification Register

Return to Summary Table

## Table 14-6194. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0000h         |

## Figure 14-3072. MAIN\_PLL\_MMR\_CFG\_PLL16\_PID Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SCHEME | SCHEME | BU     | BU     | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 1h     | 1h     | 2h     | 2h     | 180h   | 180h   | 180h   | 180h   |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| MISC   | MISC   | MISC   | MISC   | MISC   | MAJOR  | MAJOR  | MAJOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 2h     | 2h     | 2h     | 2h     | 2h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CUSTOM | CUSTOM | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 1h     | 1h     | 1h     | 1h     | 1h     | 1h     |

## Table 14-6195. MAIN\_PLL\_MMR\_CFG\_PLL16\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID follows new scheme Reset Source: sys_por_arst_rst_n       |
| 29:28 | BU      | R      | 2h      | Business Unit - Processors Reset Source: sys_por_arst_rst_n   |
| 27:16 | MODULE  | R      | 180h    | Module functional identifier Reset Source: sys_por_arst_rst_n |
| 15:11 | MISC    | R      | 2h      | Misc revision number Reset Source: sys_por_arst_rst_n         |
| 10:8  | MAJOR   | R      | 0h      | Major revision number Reset Source: sys_por_arst_rst_n        |
| 7:6   | CUSTOM  | R      | 0h      | custom revision number Reset Source: sys_por_arst_rst_n       |
| 5:0   | MINOR   | R      | 1h      | Minor revision number Reset Source: sys_por_arst_rst_n        |

## 14.2.3.1.2.111 MAIN\_PLL\_MMR\_CFG\_PLL16\_CFG Register

## 14.2.3.1.2.111.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_CFG Register (Offset = 10008h) [reset = 10801h]

pll MMR Configuration

Return to Summary Table

## Table 14-6196. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0008h         |

## Figure 14-3073. MAIN\_PLL\_MMR\_CFG\_PLL16\_CFG Name Register

| 31          | 30          | 29          | 28          | 27                        | 26          | 25          | 24              |
|-------------|-------------|-------------|-------------|---------------------------|-------------|-------------|-----------------|
| HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT               | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT     |
| 22          | 22          | 22          | 22          | 22                        | 22          | 22          | 22              |
| 21          | 21          | 21          | 21          | 21                        | 21          | 21          | 21              |
| 23 20 15    | 19          | 18          | 17          | 16 10                     | HSDIV_PRSNT | 14          | R 1h 13         |
| 12          | 12          | 12          | 12          | 12                        | 12          | 12          | 12              |
| 11          | 11          | 11          | 11          | 11                        | 11          | 11          | 11              |
| 9           | 8           | RESERVED 0h | NONE        | RESERVED SSM_WVTBL NONE R | 0h          | 0h          | SSM_TYPE R 1h 7 |
| 6           | 6           | 6           | 5           | 2 0                       | 4           | 4           | 3               |
|             |             | NONE        |             |                           | 1           | 1           | R               |
|             |             |             | 0h          | 0h                        | 1h          | 1h          |                 |

## Table 14-6197. MAIN\_PLL\_MMR\_CFG\_PLL16\_CFG Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | HSDIV_PRSNT | R      | 1h      | High Speed Divider Presence Each bit Indicates the presence of High Speed dividers 0-15. By definition HSDIV[4:0] are connected the PLL FOUTVCO output clock and HSDIV[15:5] are connected to the PLL FOUTPOSTDIV output clock Reset Source: sys_por_arst_rst_n |
| 15:13 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 12:11 | SSM_TYPE    | R      | 1h      | Spread spectrum module presence Field values (Others are reserved): 2'b00 - SSM is not present 2'b01 - SSM is present 2'b10 - Reserved 2'b11 - Reserved Reset Source: sys_por_arst_rst_n                                                                        |
| 10:9  | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 8     | SSM_WVTBL   | R      | 0h      | Spread spectrum wave table presence 1'b0 - SSM Wave table is not present 1'b1 - SSM Wave table is present Reset Source: sys_por_arst_rst_n                                                                                                                      |
| 7:2   | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-6197. MAIN\_PLL\_MMR\_CFG\_PLL16\_CFG Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1:0   | PLL_TYPE | R      | 1h      | Indicates PLL type Field values (Others are reserved): 2'b00 - Fractional PLL 2'b01 - FractionalF PLL 2'b10 - De-Skew PLL Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.112 MAIN\_PLL\_MMR\_CFG\_PLL16\_LOCKKEY0 Register

## 14.2.3.1.2.112.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_LOCKKEY0 Register (Offset = 10010h) [reset = 0h]

PLL16\_LOCKKEY0 - PLL16 Lock Key 0 Register

Return to Summary Table

## Table 14-6198. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0010h         |

Figure 14-3074. MAIN\_PLL\_MMR\_CFG\_PLL16\_LOCKKEY0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24       |
|------|------|------|------|------|------|------|----------|
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16       |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8        |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0        |
|      |      |      | KEY  |      |      |      | UNLOCKED |
|      |      |      | R/W  |      |      |      | R        |
|      |      |      | 0h   |      |      |      | 0h       |

## Table 14-6199. MAIN\_PLL\_MMR\_CFG\_PLL16\_LOCKKEY0 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | KEY      | R/W    | 0h      | Write the kick0 unlock value followed by the kick1 unlock value to unlock the write-protected Partition16 registers Reset Source: srst_n              |
| 0     | UNLOCKED | R      | 0h      | Unlock status. When set, indicates that the proper unlock sequence has been performed and the partition is unlocked for Writing. Reset Source: srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.113 MAIN\_PLL\_MMR\_CFG\_PLL16\_LOCKKEY1 Register

## 14.2.3.1.2.113.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_LOCKKEY1 Register (Offset = 10014h) [reset = 0h]

PLL16\_LOCKKEY1 - PLL16 Lock Key 1 RegisterAddr

Return to Summary Table

## Table 14-6200. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0014h         |

## Figure 14-3075. MAIN\_PLL\_MMR\_CFG\_PLL16\_LOCKKEY1 Name Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-6201. MAIN\_PLL\_MMR\_CFG\_PLL16\_LOCKKEY1 Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                        |
|-------|--------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | LOCKKEY1_VAL | R/W    | 0h      | Write the kick1 unlock value after the kick0 unlock value to unlock the write-protected Partition16 registers Reset Source: srst_n |

## 14.2.3.1.2.114 MAIN\_PLL\_MMR\_CFG\_PLL16\_CTRL Register

## 14.2.3.1.2.114.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_CTRL Register (Offset = 10020h) [reset = 80010011h]

PLL16\_CTRL - PLL16 Control

Return to Summary Table

## Table 14-6202. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0020h         |

## Figure 14-3076. MAIN\_PLL\_MMR\_CFG\_PLL16\_CTRL Name Register

| 31        | 30       | 29         | 28              | 27       | 26       | 25       | 24               |
|-----------|----------|------------|-----------------|----------|----------|----------|------------------|
| BYPASS_EN | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | RESERVED         |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | NONE             |
| 1h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 23        | 22       | 21         | 20              | 19       | 18       | 17       | 16               |
| RESERVED  | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | BYP_ON_LOC KLOSS |
| NONE      | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 1h               |
| 15        | 14       | 13         | 12              | 11       | 10       | 9        | 8                |
| PLL_EN    | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | INTL_BYP_EN      |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 7         | 6        | 5          | 4               | 3        | 2        | 1        | 0                |
| RESERVED  | RESERVED | CLK_4PH_EN | CLK_POSTDIV _EN | RESERVED | RESERVED | DSM_EN   | DAC_EN           |
| NONE      | NONE     | R/W        | R/W             | NONE     | NONE     | R/W      | R/W              |
| 0h        | 0h       | 0h         | 1h              | 0h       | 0h       | 0h       | 1h               |

## Table 14-6203. MAIN\_PLL\_MMR\_CFG\_PLL16\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                      |
|-------|-----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass enable. This controls the glitch-free bypass mux. The bypass_en bit should be set prior tomaking any changes to the PLL settings. 1'b0 - Synchronously select PLL and associated HSDIV clock outputs 1'b1 - Synchronously select the reference clock for all PLL and HSDIV clock outputs Reset Source: sys_por_arst_rst_n |
| 30:17 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |
| 16    | BYP_ON_LOCKLOSS | R/W    | 1h      | Bypass on loss of PLL lock. This bit controls the PLL bypass mux to automatically switch the clock source to the reference clock when the PLL losses lock. 1'b0 - Do not automatically switch to ref clock source on PLL lock loss 1'b1 - Switch to ref clock source when PLL losses lock Reset Source: sys_por_arst_rst_n       |
| 15    | PLL_EN          | R/W    | 0h      | PLL enable 1'b0 - PLL is disabled 1'b1 - PLL is enabled Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                         |
| 14:9  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-6203. MAIN\_PLL\_MMR\_CFG\_PLL16\_CTRL Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                     |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | INTL_BYP_EN    | R/W    | 0h      | PLL internal bypass enable. This is an asynchronous mux which can produce glitches on the outputclocks during switching. 1'b0 - Output clocks are derived from the VCO clock 1'b1 - Output clocks are derived from the FREF reference clock Reset Source: sys_por_arst_rst_n                    |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 5     | CLK_4PH_EN     | R/W    | 0h      | Enable 4-phase clock generator. This bit is ignored if clk_postdiv_en=0 1'b0 - 4-phase dividers disabled. FOUT1PHx and FOUTn clocks are held low. 1'b1 - 4-phase dividers enabled. FOUT1PH0/90/180/270 and FOUT2, FOUT3, FOUT4 clocks are enabled. Reset Source: sys_por_arst_rst_n             |
| 4     | CLK_POSTDIV_EN | R/W    | 1h      | Post divide CLK enable 1'b0 - Post divide powered down. FOUTPOSTDIV and all auxiliary PLL clocks (4-ohase and synchronous divided clocks) are held low 1'b1 - Post divide enabled. FOUTPOSTDIV, 4-phase and synchronous clocks are enabled. Reset Source: sys_por_arst_rst_n                    |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 1     | DSM_EN         | R/W    | 0h      | Delta-Sigma modulator enable 1'b0 - Delta-Sigma modulator is disabled (use integer divide mode) 1'b1 - Delta-Sigma modulator is enabled (use fractional divide mode) Reset Source: sys_por_arst_rst_n                                                                                           |
| 0     | DAC_EN         | R/W    | 1h      | Enable fractional noise canceling DAC This bit has no function (DAC is always disabled) in integer divide mode (when dsm_en=0) 1'b0 - Fractional NC DAC is disabled (for Test modes only) 1'b1 - Fractional NC DAC is enabled (ignored in integer divide mode) Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.115 MAIN\_PLL\_MMR\_CFG\_PLL16\_STAT Register

## 14.2.3.1.2.115.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_STAT Register (Offset = 10024h) [reset = 0h]

PLL16\_STAT - PLL16 Status

Return to Summary Table

## Table 14-6204. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0024h         |

## Figure 14-3077. MAIN\_PLL\_MMR\_CFG\_PLL16\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | LOCK     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6205. MAIN\_PLL\_MMR\_CFG\_PLL16\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                |
| 0     | LOCK     | R      | 0h      | PLL lock status. Software should wait for lock to be asserted before clearing the PLL_CTRL_bypass_en bit 1'b0 - PLL is not locked 1'b1 - PLL is locked Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.116 MAIN\_PLL\_MMR\_CFG\_PLL16\_FREQ\_CTRL0 Register

## 14.2.3.1.2.116.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_FREQ\_CTRL0 Register (Offset = 10030h) [reset = 10h]

PLL0\_FREQ\_CTRL0 - PLL16 Frequency Control 16 Register

Return to Summary Table

## Table 14-6206. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0030h         |

Figure 14-3078. MAIN\_PLL\_MMR\_CFG\_PLL16\_FREQ\_CTRL0 Name Register

| 31        | 30       | 29                  | 28       | 27       | 26       | 25         | 24       |
|-----------|----------|---------------------|----------|----------|----------|------------|----------|
| RESERVED  | RESERVED | RESERVED            | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22        | 22       | 22                  | 22       | 22       | 22       | 22         | 22       |
| 21        | 21       | 21                  | 21       | 21       | 21       | 21         | 21       |
| 23 20 15  | 19       | 18                  | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12        | 12       | 12                  | 12       | 12       | 12       | 12         | 12       |
| 11        | 11       | 11                  | 11       | 11       | 11       | 11         | 11       |
| 10        | 10       | 10                  | 10       | 10       | 10       | 10         | 10       |
| 9 NONE 0h | 8        | RESERVED FB_DIV_INT | R/W 10h  | 7        | 6        | 5          | 4 0      |
| 3         | 3        | 3                   | 3        | 3        | 3        | 3          | 3        |
|           |          |                     |          | 2        | 2        | 2          | 2        |
|           |          |                     |          | 1        | 1        | 1          | 1        |
| 10h       |          |                     |          |          |          |            |          |

## Table 14-6207. MAIN\_PLL\_MMR\_CFG\_PLL16\_FREQ\_CTRL0 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                 |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                    |
| 11:0  | FB_DIV_INT | R/W    | 10h     | PLL feedback divider (integer portion) In Integer mode values of 16 - 3200 (dec) are supported. In Fractional mode values of 20 to 320 are supported. 12'h010 - Divide by 16 12'h011 - Divide by 17 : 12'h140 - Divide by 320 : 12'hC80 - Divide by 3200 12'hC81 - 12'hFFF - Not supported Reset Source: sys_por_arst_rst_n |

14.2.3.1.2.117 MAIN\_PLL\_MMR\_CFG\_PLL16\_FREQ\_CTRL1 Register

## 14.2.3.1.2.117.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_FREQ\_CTRL1 Register (Offset = 10034h) [reset = 0h]

PLL16\_FREQ\_CTRL1 - PLL0 Frequency Control 1 Register

Return to Summary Table

## Table 14-6208. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0034h         |

## Figure 14-3079. MAIN\_PLL\_MMR\_CFG\_PLL16\_FREQ\_CTRL1 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-6209. MAIN\_PLL\_MMR\_CFG\_PLL16\_FREQ\_CTRL1 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                        |
| 23:0  | FB_DIV_FRAC | R/W    | 0h      | PLL feedback divider (fractional portion) Supports values of 0 to 0.999999940395. The total feedback divide value is (fb_div_int + fb_div_frac / (2^24)) 24'h000000 - 0 24'h000001 - .000000059605 (1/(2^24)) 24'h000002 - .000000119209 (2/(2^24)) : 24'h800000 - .500000000000 : 24'hFFFFFF - .999999940395 (1677215/(2^24)) Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.118 MAIN\_PLL\_MMR\_CFG\_PLL16\_DIV\_CTRL Register

## 14.2.3.1.2.118.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_DIV\_CTRL Register (Offset = 10038h) [reset = 1020001h]

PLL16\_DIV\_CTRL - PLL16 Output Clock Divider Register

Return to Summary Table

## Table 14-6210. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0038h         |

## Figure 14-3080. MAIN\_PLL\_MMR\_CFG\_PLL16\_DIV\_CTRL Name Register

| 31       | 30       | 29       | 28       | 27      | 26      | 25        |   24 |
|----------|----------|----------|----------|---------|---------|-----------|------|
|          |          | RESERVED |          |         |         | POST_DIV2 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 1h        |      |
| 23       | 22       | 21       | 20       | 19      | 18      | 17        |   16 |
|          |          | RESERVED |          |         |         | POST_DIV1 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 2h        |      |
| 15       | 14       | 13       | 12       | 11      | 10      | 9         |    8 |
|          |          |          | RESERVED |         |         |           |      |
|          |          |          | NONE     |         |         |           |      |
|          |          |          | 0h       |         |         |           |      |
| 7        | 6        | 5        | 4        | 3       | 2       | 1         |    0 |
| RESERVED | RESERVED |          | REF_DIV  | REF_DIV | REF_DIV |           |      |
| NONE     | NONE     |          | R/W      | R/W     | R/W     |           |      |
| 0h       | 0h       |          | 1h       | 1h      | 1h      |           |      |

## Table 14-6211. MAIN\_PLL\_MMR\_CFG\_PLL16\_DIV\_CTRL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:27 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 26:24 | POST_DIV2 | R/W    | 1h      | Secondary post divider. Supports values of 1-7 Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                                                                                                                      |
| 23:19 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 18:16 | POST_DIV1 | R/W    | 2h      | Primary post divider. To ensure correct operation, post_div1 must always be programmed to a value equal to or greater that post_div2. Supports values of 1-7i Field values (Others are reserved): 3'b000 - Reserved (do not use) 3'b001 - Divide by 1 3'b010 - Divide by 2 3'b011 - Divide by 3 3'b100 - Divide by 4 3'b101 - Divide by 5 3'b110 - Divide by 6 3'b111 - Divide by 7 Reset Source: sys_por_arst_rst_n |
| 15:6  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

## Table 14-6211. MAIN\_PLL\_MMR\_CFG\_PLL16\_DIV\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:0   | REF_DIV | R/W    | 1h      | Reference clock pre-divider. Supports values of 1-63 6'b000000 - Reserved /(do not use/) 6'b000001 - Divide by 1 6'b000010 - Divide by 2 : 6'b111111 - Divide by 63 Reset Source: sys_por_arst_rst_n |

<!-- image -->

14.2.3.1.2.119 MAIN\_PLL\_MMR\_CFG\_PLL16\_SS\_CTRL Register

## 14.2.3.1.2.119.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_SS\_CTRL Register (Offset = 10040h) [reset = 80000000h]

PLL\_SS\_CTRL register for pll16

Return to Summary Table

## Table 14-6212. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0040h         |

## Figure 14-3081. MAIN\_PLL\_MMR\_CFG\_PLL16\_SS\_CTRL Name Register

| 31        | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| BYPASS_EN | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | R/W             | R/W             |
| 1h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 23        | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
|           | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | RESERVED        | RESERVED        |
|           | R/W             | R/W             | R/W             | R/W             | R/W             | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 15        | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| RESET     | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7         | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
|           | RESERVED        |                 | DOWNSPREA D_EN  |                 | RESERVED        |                 | WAVE_SEL        |
|           | NONE            |                 | R/W             |                 | NONE            |                 | R/W             |
|           | 0h              |                 | 0h              |                 | 0h              |                 | 0h              |

## Table 14-6213. MAIN\_PLL\_MMR\_CFG\_PLL16\_SS\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                    |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass the SS modulator. 1'b0 - Spread spectrum modulation is enabled 1'b1 - SSMOD is bypassed. No modulation of PLL frequency Reset Source: sys_por_arst_rst_n                                |
| 30:26 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 25:18 | WV_TBLE_MAXADDR | R/W    | 0h      | Wave table max address. Indicates the maximum number of address bits used to access the external wave table. These bits are not used if PLL_CFG_ssm_wvtbl = 0 Reset Source: sys_por_arst_rst_n |
| 17:16 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 15    | RESET           | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in reset Reset Source: sys_por_arst_rst_n                                                                                                        |
| 14:5  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 4     | DOWNSPREAD_EN   | R/W    | 0h      | Selects center spread or down spread clock variance 1'b0 - Center spread 1'b1 - Down spread Reset Source: sys_por_arst_rst_n                                                                   |
| 3:1   | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |

<!-- image -->

## Table 14-6213. MAIN\_PLL\_MMR\_CFG\_PLL16\_SS\_CTRL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | WAVE_SEL | R/W    | 0h      | Wave pattern select External wave table should only be selected if PLL_CFG_ssm_wvtbl = 1 Field values (Others are reserved): 1'b0 - Use 128 point triangle wave table 1'b1 - Use external wave table Reset Source: sys_por_arst_rst_n |

<!-- image -->

14.2.3.1.2.120 MAIN\_PLL\_MMR\_CFG\_PLL16\_SS\_SPREAD Register

14.2.3.1.2.120.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_SS\_SPREAD Register (Offset = 10044h) [reset = 10001h]

PLL\_SS\_SPREAD register for pll16

Return to Summary Table

## Table 14-6214. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0044h         |

## Figure 14-3082. MAIN\_PLL\_MMR\_CFG\_PLL16\_SS\_SPREAD Name Register

| 31          | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22          | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21          | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE  | 19       | 18               | 17       | 16       | RESERVED | MOD_DIV  | R/W      |
| 0h          | 0h       | 0h               | 0h       |          | 15       | 15       | 15       |
| 13          |          |                  |          | 14       |          |          | 10 8     |
|             |          |                  |          | 12       | 11       | 11       | 11       |
|             | 9        | RESERVED NONE 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2           | 2        | 2                | 2        | 2        | 2        | 2        | 2        |
| 1           | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED |          |          |          |
| SPREAD NONE |          |                  |          | R/W      |          | 0h       |          |
|             |          |                  | 1h       |          |          |          |          |

## Table 14-6215. MAIN\_PLL\_MMR\_CFG\_PLL16\_SS\_SPREAD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 19:16 | MOD_DIV  | R/W    | 1h      | Input clock divider. This divider sets the modulation frequency. Supports divide values of 1-15 Reset Source: sys_por_arst_rst_n                                                                |
| 15:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 4:0   | SPREAD   | R/W    | 1h      | Sets the spread modulation depth. The depth is spread*0.1% 5'b00000 - Reserved (don't use) 5'b00001 - 0.1% 5'b00010 - 0.2% : 5'b10000 - 1.6% : 5'b11111 - 3.1% Reset Source: sys_por_arst_rst_n |

14.2.3.1.2.121 MAIN\_PLL\_MMR\_CFG\_PLL16\_CAL\_CTRL Register

## 14.2.3.1.2.121.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_CAL\_CTRL Register (Offset = 10060h) [reset = 20000h]

PLL16\_CAL\_CTRL - PLL16 Calibration Control Register

Return to Summary Table

Table 14-6216. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0060h         |

Figure 14-3083. MAIN\_PLL\_MMR\_CFG\_PLL16\_CAL\_CTRL Name Register

| 31      | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|---------|----------|----------|----------|----------|----------|----------|----------|
| CAL_EN  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23      | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|         | RESERVED |          | FAST_CAL | RESERVED | CAL_CNT  | CAL_CNT  | CAL_CNT  |
|         | NONE     |          | R/W      | NONE     | R/W      | R/W      | R/W      |
|         | 0h       |          | 0h       | 0h       | 2h       | 2h       | 2h       |
| 15      | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CAL_BYP | RESERVED | RESERVED | RESERVED | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | NONE     | NONE     | NONE     | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7       | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CAL_IN  | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6217. MAIN\_PLL\_MMR\_CFG\_PLL16\_CAL\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_EN   | R/W    | 0h      | Calibration enable to actively adjust for input skew 1'b0 - Disabled. Static phase offset determined by analog matching only 1'b1 - Enabled. Static phase offset adjusted by phase sensing at input Reset Source: sys_por_arst_rst_n |
| 30:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 20    | FAST_CAL | R/W    | 0h      | Fast calibration enabled 1'b0 - Normal operation 1'b1 - Used for initial calibration if initial value is not already known Reset Source: sys_por_arst_rst_n                                                                          |
| 19    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 18:16 | CAL_CNT  | R/W    | 2h      | Calibration loop programmable counter. Selects the number of PFD edges to wait after each calibration step defined by 2**cal_cnt Reset Source: sys_por_arst_rst_n                                                                    |
| 15    | CAL_BYP  | R/W    | 0h      | Calibration bypass 1'b0 - Use the calibration output to set the phase correction 1'b1 - Use the cal_in input value to set the phase correction Reset Source: sys_por_arst_rst_n                                                      |
| 14:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |

<!-- image -->

<!-- image -->

## Table 14-6217. MAIN\_PLL\_MMR\_CFG\_PLL16\_CAL\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:0  | CAL_IN  | R/W    | 0h      | Calibration input When cal_byp is 1'b0, this represents the initial condition for calibration. When cal_byp is 1'b1, this is the override value for calibration. Value is a signed integer with positive values delaying the faster path reset and negative values delaying the slower path reset. Reset Source: sys_por_arst_rst_n |

14.2.3.1.2.122 MAIN\_PLL\_MMR\_CFG\_PLL16\_CAL\_STAT Register

## 14.2.3.1.2.122.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_CAL\_STAT Register (Offset = 10064h) [reset = 0h]

PLL16\_CAL\_STAT - PLL16 Calibration Status Register

Return to Summary Table

Table 14-6218. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0064h         |

Figure 14-3084. MAIN\_PLL\_MMR\_CFG\_PLL16\_CAL\_STAT Name Register

| 31       | 30       | 29       | 28      | 27       | 26       | 25       | 24      |
|----------|----------|----------|---------|----------|----------|----------|---------|
| CAL_LOCK |          |          |         | RESERVED |          |          |         |
| R        |          |          |         | NONE     |          |          |         |
| 0h       |          |          |         | 0h       |          |          |         |
| 23       | 22       | 21       | 20      | 19       | 18       | 17       | 16      |
| RESERVED | RESERVED | RESERVED |         | LOCK_CNT | LOCK_CNT | LOCK_CNT |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 15       | 14       | 13       | 12      | 11       | 10       | 9        | 8       |
| RESERVED | RESERVED | RESERVED |         | CAL_OUT  | CAL_OUT  | CAL_OUT  |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 7        | 6        | 5        | 4       | 3        | 2        | 1        | 0       |
| CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT | CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT |
| R        | R        | R        | R       | R        | R        | R        | R       |
| 0h       | 0h       | 0h       | 0h      | 0h       | 0h       | 0h       | 0h      |

## Table 14-6219. MAIN\_PLL\_MMR\_CFG\_PLL16\_CAL\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_LOCK | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 30:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 19:16 | LOCK_CNT | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 15:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 11:0  | CAL_OUT  | R      | 0h      | Output of the calibration block if cal_byp = 1'b0. If cal_byp = 1'b1 it is a buffer version of cal_in[11:0]. Can be used to read the phase calibration state to for later use as an override value to bypass skew calibration Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.123 MAIN\_PLL\_MMR\_CFG\_PLL16\_HSDIV\_CTRL0 Register

## 14.2.3.1.2.123.1 MAIN\_PLL\_MMR\_CFG\_PLL16\_HSDIV\_CTRL0 Register (Offset = 10080h) [reset = 0h]

HSDIV\_CTRL0 register for pll16

Return to Summary Table

## Table 14-6220. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 0080h         |

## Figure 14-3085. MAIN\_PLL\_MMR\_CFG\_PLL16\_HSDIV\_CTRL0 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6221. MAIN\_PLL\_MMR\_CFG\_PLL16\_HSDIV\_CTRL0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

## 14.2.3.1.2.124 MAIN\_PLL\_MMR\_CFG\_PLL17\_PID Register

## 14.2.3.1.2.124.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_PID Register (Offset = 11000h) [reset = 61801001h]

Peripheral Identification Register

Return to Summary Table

Table 14-6222. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1000h         |

## Figure 14-3086. MAIN\_PLL\_MMR\_CFG\_PLL17\_PID Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SCHEME | SCHEME | BU     | BU     | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 1h     | 1h     | 2h     | 2h     | 180h   | 180h   | 180h   | 180h   |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE | MODULE |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   | 180h   |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| MISC   | MISC   | MISC   | MISC   | MISC   | MAJOR  | MAJOR  | MAJOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 2h     | 2h     | 2h     | 2h     | 2h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CUSTOM | CUSTOM | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 1h     | 1h     | 1h     | 1h     | 1h     | 1h     |

## Table 14-6223. MAIN\_PLL\_MMR\_CFG\_PLL17\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID follows new scheme Reset Source: sys_por_arst_rst_n       |
| 29:28 | BU      | R      | 2h      | Business Unit - Processors Reset Source: sys_por_arst_rst_n   |
| 27:16 | MODULE  | R      | 180h    | Module functional identifier Reset Source: sys_por_arst_rst_n |
| 15:11 | MISC    | R      | 2h      | Misc revision number Reset Source: sys_por_arst_rst_n         |
| 10:8  | MAJOR   | R      | 0h      | Major revision number Reset Source: sys_por_arst_rst_n        |
| 7:6   | CUSTOM  | R      | 0h      | custom revision number Reset Source: sys_por_arst_rst_n       |
| 5:0   | MINOR   | R      | 1h      | Minor revision number Reset Source: sys_por_arst_rst_n        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.125 MAIN\_PLL\_MMR\_CFG\_PLL17\_CFG Register

## 14.2.3.1.2.125.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_CFG Register (Offset = 11008h) [reset = 10801h]

pll MMR Configuration

Return to Summary Table

## Table 14-6224. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1008h         |

## Figure 14-3087. MAIN\_PLL\_MMR\_CFG\_PLL17\_CFG Name Register

| 31          | 30          | 29          | 28          | 27                        | 26          | 25          | 24              |
|-------------|-------------|-------------|-------------|---------------------------|-------------|-------------|-----------------|
| HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT               | HSDIV_PRSNT | HSDIV_PRSNT | HSDIV_PRSNT     |
| 22          | 22          | 22          | 22          | 22                        | 22          | 22          | 22              |
| 21          | 21          | 21          | 21          | 21                        | 21          | 21          | 21              |
| 23 20 15    | 19          | 18          | 17          | 16 10                     | HSDIV_PRSNT | 14          | R 1h 13         |
| 12          | 12          | 12          | 12          | 12                        | 12          | 12          | 12              |
| 11          | 11          | 11          | 11          | 11                        | 11          | 11          | 11              |
| 9           | 8           | RESERVED 0h | NONE        | RESERVED SSM_WVTBL NONE R | 0h          | 0h          | SSM_TYPE R 1h 7 |
| 6           | 6           | 6           | 5           | 2 0                       | 4           | 4           | 3               |
|             |             | NONE        |             |                           | 1           | 1           | R               |
|             |             |             | 0h          | 0h                        | 1h          | 1h          |                 |

## Table 14-6225. MAIN\_PLL\_MMR\_CFG\_PLL17\_CFG Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | HSDIV_PRSNT | R      | 1h      | High Speed Divider Presence Each bit Indicates the presence of High Speed dividers 0-15. By definition HSDIV[4:0] are connected the PLL FOUTVCO output clock and HSDIV[15:5] are connected to the PLL FOUTPOSTDIV output clock Reset Source: sys_por_arst_rst_n |
| 15:13 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 12:11 | SSM_TYPE    | R      | 1h      | Spread spectrum module presence Field values (Others are reserved): 2'b00 - SSM is not present 2'b01 - SSM is present 2'b10 - Reserved 2'b11 - Reserved Reset Source: sys_por_arst_rst_n                                                                        |
| 10:9  | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 8     | SSM_WVTBL   | R      | 0h      | Spread spectrum wave table presence 1'b0 - SSM Wave table is not present 1'b1 - SSM Wave table is present Reset Source: sys_por_arst_rst_n                                                                                                                      |
| 7:2   | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |

<!-- image -->

## Table 14-6225. MAIN\_PLL\_MMR\_CFG\_PLL17\_CFG Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1:0   | PLL_TYPE | R      | 1h      | Indicates PLL type Field values (Others are reserved): 2'b00 - Fractional PLL 2'b01 - FractionalF PLL 2'b10 - De-Skew PLL Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.126 MAIN\_PLL\_MMR\_CFG\_PLL17\_LOCKKEY0 Register

## 14.2.3.1.2.126.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_LOCKKEY0 Register (Offset = 11010h) [reset = 0h]

PLL17\_LOCKKEY0 - PLL17 Lock Key 0 Register

Return to Summary Table

## Table 14-6226. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1010h         |

## Figure 14-3088. MAIN\_PLL\_MMR\_CFG\_PLL17\_LOCKKEY0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24       |
|------|------|------|------|------|------|------|----------|
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16       |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8        |
| KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY  | KEY      |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W      |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0        |
|      |      |      | KEY  |      |      |      | UNLOCKED |
|      |      |      | R/W  |      |      |      | R        |
|      |      |      | 0h   |      |      |      | 0h       |

## Table 14-6227. MAIN\_PLL\_MMR\_CFG\_PLL17\_LOCKKEY0 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | KEY      | R/W    | 0h      | Write the kick0 unlock value followed by the kick1 unlock value to unlock the write-protected Partition17 registers Reset Source: srst_n              |
| 0     | UNLOCKED | R      | 0h      | Unlock status. When set, indicates that the proper unlock sequence has been performed and the partition is unlocked for Writing. Reset Source: srst_n |

## 14.2.3.1.2.127 MAIN\_PLL\_MMR\_CFG\_PLL17\_LOCKKEY1 Register

## 14.2.3.1.2.127.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_LOCKKEY1 Register (Offset = 11014h) [reset = 0h]

PLL17\_LOCKKEY1 - PLL17 Lock Key 1 RegisterAddr

Return to Summary Table

## Table 14-6228. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1014h         |

## Figure 14-3089. MAIN\_PLL\_MMR\_CFG\_PLL17\_LOCKKEY1 Name Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL | LOCKKEY1_VAL |
| R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-6229. MAIN\_PLL\_MMR\_CFG\_PLL17\_LOCKKEY1 Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                        |
|-------|--------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | LOCKKEY1_VAL | R/W    | 0h      | Write the kick1 unlock value after the kick0 unlock value to unlock the write-protected Partition17 registers Reset Source: srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.128 MAIN\_PLL\_MMR\_CFG\_PLL17\_CTRL Register

## 14.2.3.1.2.128.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_CTRL Register (Offset = 11020h) [reset = 80010011h]

PLL17\_CTRL - PLL17 Control

Return to Summary Table

## Table 14-6230. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1020h         |

## Figure 14-3090. MAIN\_PLL\_MMR\_CFG\_PLL17\_CTRL Name Register

| 31        | 30       | 29         | 28              | 27       | 26       | 25       | 24               |
|-----------|----------|------------|-----------------|----------|----------|----------|------------------|
| BYPASS_EN | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | RESERVED         |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | NONE             |
| 1h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 23        | 22       | 21         | 20              | 19       | 18       | 17       | 16               |
| RESERVED  | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | BYP_ON_LOC KLOSS |
| NONE      | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 1h               |
| 15        | 14       | 13         | 12              | 11       | 10       | 9        | 8                |
| PLL_EN    | RESERVED | RESERVED   | RESERVED        | RESERVED | RESERVED | RESERVED | INTL_BYP_EN      |
| R/W       | NONE     | NONE       | NONE            | NONE     | NONE     | NONE     | R/W              |
| 0h        | 0h       | 0h         | 0h              | 0h       | 0h       | 0h       | 0h               |
| 7         | 6        | 5          | 4               | 3        | 2        | 1        | 0                |
| RESERVED  | RESERVED | CLK_4PH_EN | CLK_POSTDIV _EN | RESERVED | RESERVED | DSM_EN   | DAC_EN           |
| NONE      | NONE     | R/W        | R/W             | NONE     | NONE     | R/W      | R/W              |
| 0h        | 0h       | 0h         | 1h              | 0h       | 0h       | 0h       | 1h               |

## Table 14-6231. MAIN\_PLL\_MMR\_CFG\_PLL17\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                      |
|-------|-----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass enable. This controls the glitch-free bypass mux. The bypass_en bit should be set prior tomaking any changes to the PLL settings. 1'b0 - Synchronously select PLL and associated HSDIV clock outputs 1'b1 - Synchronously select the reference clock for all PLL and HSDIV clock outputs Reset Source: sys_por_arst_rst_n |
| 30:17 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |
| 16    | BYP_ON_LOCKLOSS | R/W    | 1h      | Bypass on loss of PLL lock. This bit controls the PLL bypass mux to automatically switch the clock source to the reference clock when the PLL losses lock. 1'b0 - Do not automatically switch to ref clock source on PLL lock loss 1'b1 - Switch to ref clock source when PLL losses lock Reset Source: sys_por_arst_rst_n       |
| 15    | PLL_EN          | R/W    | 0h      | PLL enable 1'b0 - PLL is disabled 1'b1 - PLL is enabled Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                         |
| 14:9  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

## Table 14-6231. MAIN\_PLL\_MMR\_CFG\_PLL17\_CTRL Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                     |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | INTL_BYP_EN    | R/W    | 0h      | PLL internal bypass enable. This is an asynchronous mux which can produce glitches on the outputclocks during switching. 1'b0 - Output clocks are derived from the VCO clock 1'b1 - Output clocks are derived from the FREF reference clock Reset Source: sys_por_arst_rst_n                    |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 5     | CLK_4PH_EN     | R/W    | 0h      | Enable 4-phase clock generator. This bit is ignored if clk_postdiv_en=0 1'b0 - 4-phase dividers disabled. FOUT1PHx and FOUTn clocks are held low. 1'b1 - 4-phase dividers enabled. FOUT1PH0/90/180/270 and FOUT2, FOUT3, FOUT4 clocks are enabled. Reset Source: sys_por_arst_rst_n             |
| 4     | CLK_POSTDIV_EN | R/W    | 1h      | Post divide CLK enable 1'b0 - Post divide powered down. FOUTPOSTDIV and all auxiliary PLL clocks (4-ohase and synchronous divided clocks) are held low 1'b1 - Post divide enabled. FOUTPOSTDIV, 4-phase and synchronous clocks are enabled. Reset Source: sys_por_arst_rst_n                    |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 1     | DSM_EN         | R/W    | 0h      | Delta-Sigma modulator enable 1'b0 - Delta-Sigma modulator is disabled (use integer divide mode) 1'b1 - Delta-Sigma modulator is enabled (use fractional divide mode) Reset Source: sys_por_arst_rst_n                                                                                           |
| 0     | DAC_EN         | R/W    | 1h      | Enable fractional noise canceling DAC This bit has no function (DAC is always disabled) in integer divide mode (when dsm_en=0) 1'b0 - Fractional NC DAC is disabled (for Test modes only) 1'b1 - Fractional NC DAC is enabled (ignored in integer divide mode) Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.129 MAIN\_PLL\_MMR\_CFG\_PLL17\_STAT Register

14.2.3.1.2.129.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_STAT Register (Offset = 11024h) [reset = 0h]

PLL17\_STAT - PLL17 Status

Return to Summary Table

## Table 14-6232. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1024h         |

## Figure 14-3091. MAIN\_PLL\_MMR\_CFG\_PLL17\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | LOCK     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6233. MAIN\_PLL\_MMR\_CFG\_PLL17\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                |
| 0     | LOCK     | R      | 0h      | PLL lock status. Software should wait for lock to be asserted before clearing the PLL_CTRL_bypass_en bit 1'b0 - PLL is not locked 1'b1 - PLL is locked Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.130 MAIN\_PLL\_MMR\_CFG\_PLL17\_FREQ\_CTRL0 Register

## 14.2.3.1.2.130.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_FREQ\_CTRL0 Register (Offset = 11030h) [reset = 10h]

PLL0\_FREQ\_CTRL0 - PLL17 Frequency Control 17 Register

Return to Summary Table

## Table 14-6234. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1030h         |

Figure 14-3092. MAIN\_PLL\_MMR\_CFG\_PLL17\_FREQ\_CTRL0 Name Register

| 31        | 30       | 29                  | 28       | 27       | 26       | 25         | 24       |
|-----------|----------|---------------------|----------|----------|----------|------------|----------|
| RESERVED  | RESERVED | RESERVED            | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22        | 22       | 22                  | 22       | 22       | 22       | 22         | 22       |
| 21        | 21       | 21                  | 21       | 21       | 21       | 21         | 21       |
| 23 20 15  | 19       | 18                  | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12        | 12       | 12                  | 12       | 12       | 12       | 12         | 12       |
| 11        | 11       | 11                  | 11       | 11       | 11       | 11         | 11       |
| 10        | 10       | 10                  | 10       | 10       | 10       | 10         | 10       |
| 9 NONE 0h | 8        | RESERVED FB_DIV_INT | R/W 10h  | 7        | 6        | 5          | 4 0      |
| 3         | 3        | 3                   | 3        | 3        | 3        | 3          | 3        |
|           |          |                     |          | 2        | 2        | 2          | 2        |
|           |          |                     |          | 1        | 1        | 1          | 1        |
| 10h       |          |                     |          |          |          |            |          |

## Table 14-6235. MAIN\_PLL\_MMR\_CFG\_PLL17\_FREQ\_CTRL0 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                 |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                    |
| 11:0  | FB_DIV_INT | R/W    | 10h     | PLL feedback divider (integer portion) In Integer mode values of 16 - 3200 (dec) are supported. In Fractional mode values of 20 to 320 are supported. 12'h010 - Divide by 16 12'h011 - Divide by 17 : 12'h140 - Divide by 320 : 12'hC80 - Divide by 3200 12'hC81 - 12'hFFF - Not supported Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.131 MAIN\_PLL\_MMR\_CFG\_PLL17\_FREQ\_CTRL1 Register

## 14.2.3.1.2.131.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_FREQ\_CTRL1 Register (Offset = 11034h) [reset = 0h]

PLL17\_FREQ\_CTRL1 - PLL0 Frequency Control 1 Register

Return to Summary Table

## Table 14-6236. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1034h         |

Figure 14-3093. MAIN\_PLL\_MMR\_CFG\_PLL17\_FREQ\_CTRL1 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        | NONE        |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC | FB_DIV_FRAC |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-6237. MAIN\_PLL\_MMR\_CFG\_PLL17\_FREQ\_CTRL1 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                     |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                        |
| 23:0  | FB_DIV_FRAC | R/W    | 0h      | PLL feedback divider (fractional portion) Supports values of 0 to 0.999999940395. The total feedback divide value is (fb_div_int + fb_div_frac / (2^24)) 24'h000000 - 0 24'h000001 - .000000059605 (1/(2^24)) 24'h000002 - .000000119209 (2/(2^24)) : 24'h800000 - .500000000000 : 24'hFFFFFF - .999999940395 (1677215/(2^24)) Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.132 MAIN\_PLL\_MMR\_CFG\_PLL17\_DIV\_CTRL Register

14.2.3.1.2.132.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_DIV\_CTRL Register (Offset = 11038h) [reset = 1020001h]

PLL17\_DIV\_CTRL - PLL17 Output Clock Divider Register

Return to Summary Table

## Table 14-6238. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1038h         |

## Figure 14-3094. MAIN\_PLL\_MMR\_CFG\_PLL17\_DIV\_CTRL Name Register

| 31       | 30       | 29       | 28       | 27      | 26      | 25        |   24 |
|----------|----------|----------|----------|---------|---------|-----------|------|
|          |          | RESERVED |          |         |         | POST_DIV2 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 1h        |      |
| 23       | 22       | 21       | 20       | 19      | 18      | 17        |   16 |
|          |          | RESERVED |          |         |         | POST_DIV1 |      |
|          |          | NONE     |          |         |         | R/W       |      |
|          |          | 0h       |          |         |         | 2h        |      |
| 15       | 14       | 13       | 12       | 11      | 10      | 9         |    8 |
|          |          |          | RESERVED |         |         |           |      |
|          |          |          | NONE     |         |         |           |      |
|          |          |          | 0h       |         |         |           |      |
| 7        | 6        | 5        | 4        | 3       | 2       | 1         |    0 |
| RESERVED | RESERVED |          | REF_DIV  | REF_DIV | REF_DIV |           |      |
| NONE     | NONE     |          | R/W      | R/W     | R/W     |           |      |
| 0h       | 0h       |          | 1h       | 1h      | 1h      |           |      |

## Table 14-6239. MAIN\_PLL\_MMR\_CFG\_PLL17\_DIV\_CTRL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:27 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 26:24 | POST_DIV2 | R/W    | 1h      | Secondary post divider. Supports values of 1-7 Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                                                                                                                                                      |
| 23:19 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |
| 18:16 | POST_DIV1 | R/W    | 2h      | Primary post divider. To ensure correct operation, post_div1 must always be programmed to a value equal to or greater that post_div2. Supports values of 1-7i Field values (Others are reserved): 3'b000 - Reserved (do not use) 3'b001 - Divide by 1 3'b010 - Divide by 2 3'b011 - Divide by 3 3'b100 - Divide by 4 3'b101 - Divide by 5 3'b110 - Divide by 6 3'b111 - Divide by 7 Reset Source: sys_por_arst_rst_n |
| 15:6  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

<!-- image -->

## Table 14-6239. MAIN\_PLL\_MMR\_CFG\_PLL17\_DIV\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:0   | REF_DIV | R/W    | 1h      | Reference clock pre-divider. Supports values of 1-63 6'b000000 - Reserved /(do not use/) 6'b000001 - Divide by 1 6'b000010 - Divide by 2 : 6'b111111 - Divide by 63 Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.133 MAIN\_PLL\_MMR\_CFG\_PLL17\_SS\_CTRL Register

## 14.2.3.1.2.133.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_SS\_CTRL Register (Offset = 11040h) [reset = 80000000h] PLL\_SS\_CTRL register for pll17

Return to Summary Table

## Table 14-6240. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1040h         |

## Figure 14-3095. MAIN\_PLL\_MMR\_CFG\_PLL17\_SS\_CTRL Name Register

| 31        | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| BYPASS_EN | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | R/W             | R/W             |
| 1h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 23        | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
|           | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | WV_TBLE_MAXADDR | RESERVED        | RESERVED        |
|           | R/W             | R/W             | R/W             | R/W             | R/W             | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 15        | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| RESET     | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| R/W       | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h        | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7         | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
|           | RESERVED        |                 | DOWNSPREA D_EN  |                 | RESERVED        |                 | WAVE_SEL        |
|           | NONE            |                 | R/W             |                 | NONE            |                 | R/W             |
|           | 0h              |                 | 0h              |                 | 0h              |                 | 0h              |

## Table 14-6241. MAIN\_PLL\_MMR\_CFG\_PLL17\_SS\_CTRL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                    |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | BYPASS_EN       | R/W    | 1h      | Bypass the SS modulator. 1'b0 - Spread spectrum modulation is enabled 1'b1 - SSMOD is bypassed. No modulation of PLL frequency Reset Source: sys_por_arst_rst_n                                |
| 30:26 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 25:18 | WV_TBLE_MAXADDR | R/W    | 0h      | Wave table max address. Indicates the maximum number of address bits used to access the external wave table. These bits are not used if PLL_CFG_ssm_wvtbl = 0 Reset Source: sys_por_arst_rst_n |
| 17:16 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 15    | RESET           | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in reset Reset Source: sys_por_arst_rst_n                                                                                                        |
| 14:5  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |
| 4     | DOWNSPREAD_EN   | R/W    | 0h      | Selects center spread or down spread clock variance 1'b0 - Center spread 1'b1 - Down spread Reset Source: sys_por_arst_rst_n                                                                   |
| 3:1   | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                       |

<!-- image -->

<!-- image -->

## Table 14-6241. MAIN\_PLL\_MMR\_CFG\_PLL17\_SS\_CTRL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | WAVE_SEL | R/W    | 0h      | Wave pattern select External wave table should only be selected if PLL_CFG_ssm_wvtbl = 1 Field values (Others are reserved): 1'b0 - Use 128 point triangle wave table 1'b1 - Use external wave table Reset Source: sys_por_arst_rst_n |

## 14.2.3.1.2.134 MAIN\_PLL\_MMR\_CFG\_PLL17\_SS\_SPREAD Register

## 14.2.3.1.2.134.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_SS\_SPREAD Register (Offset = 11044h) [reset = 10001h]

PLL\_SS\_SPREAD register for pll17

Return to Summary Table

## Table 14-6242. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1044h         |

## Figure 14-3096. MAIN\_PLL\_MMR\_CFG\_PLL17\_SS\_SPREAD Name Register

| 31          | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|-------------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22          | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21          | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE  | 19       | 18               | 17       | 16       | RESERVED | MOD_DIV  | R/W      |
| 0h          | 0h       | 0h               | 0h       |          | 15       | 15       | 15       |
| 13          |          |                  |          | 14       |          |          | 10 8     |
|             |          |                  |          | 12       | 11       | 11       | 11       |
|             | 9        | RESERVED NONE 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2           | 2        | 2                | 2        | 2        | 2        | 2        | 2        |
| 1           | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| RESERVED    | RESERVED | RESERVED         | RESERVED | RESERVED |          |          |          |
| SPREAD NONE |          |                  |          | R/W      |          | 0h       |          |
|             |          |                  | 1h       |          |          |          |          |

## Table 14-6243. MAIN\_PLL\_MMR\_CFG\_PLL17\_SS\_SPREAD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 19:16 | MOD_DIV  | R/W    | 1h      | Input clock divider. This divider sets the modulation frequency. Supports divide values of 1-15 Reset Source: sys_por_arst_rst_n                                                                |
| 15:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                        |
| 4:0   | SPREAD   | R/W    | 1h      | Sets the spread modulation depth. The depth is spread*0.1% 5'b00000 - Reserved (don't use) 5'b00001 - 0.1% 5'b00010 - 0.2% : 5'b10000 - 1.6% : 5'b11111 - 3.1% Reset Source: sys_por_arst_rst_n |

<!-- image -->

<!-- image -->

14.2.3.1.2.135 MAIN\_PLL\_MMR\_CFG\_PLL17\_CAL\_CTRL Register

## 14.2.3.1.2.135.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_CAL\_CTRL Register (Offset = 11060h) [reset = 20000h]

PLL17\_CAL\_CTRL - PLL17 Calibration Control Register

Return to Summary Table

## Table 14-6244. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1060h         |

Figure 14-3097. MAIN\_PLL\_MMR\_CFG\_PLL17\_CAL\_CTRL Name Register

| 31      | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|---------|----------|----------|----------|----------|----------|----------|----------|
| CAL_EN  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23      | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|         | RESERVED |          | FAST_CAL | RESERVED | CAL_CNT  | CAL_CNT  | CAL_CNT  |
|         | NONE     |          | R/W      | NONE     | R/W      | R/W      | R/W      |
|         | 0h       |          | 0h       | 0h       | 2h       | 2h       | 2h       |
| 15      | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CAL_BYP | RESERVED | RESERVED | RESERVED | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | NONE     | NONE     | NONE     | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7       | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CAL_IN  | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   | CAL_IN   |
| R/W     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h      | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6245. MAIN\_PLL\_MMR\_CFG\_PLL17\_CAL\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_EN   | R/W    | 0h      | Calibration enable to actively adjust for input skew 1'b0 - Disabled. Static phase offset determined by analog matching only 1'b1 - Enabled. Static phase offset adjusted by phase sensing at input Reset Source: sys_por_arst_rst_n |
| 30:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 20    | FAST_CAL | R/W    | 0h      | Fast calibration enabled 1'b0 - Normal operation 1'b1 - Used for initial calibration if initial value is not already known Reset Source: sys_por_arst_rst_n                                                                          |
| 19    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |
| 18:16 | CAL_CNT  | R/W    | 2h      | Calibration loop programmable counter. Selects the number of PFD edges to wait after each calibration step defined by 2**cal_cnt Reset Source: sys_por_arst_rst_n                                                                    |
| 15    | CAL_BYP  | R/W    | 0h      | Calibration bypass 1'b0 - Use the calibration output to set the phase correction 1'b1 - Use the cal_in input value to set the phase correction Reset Source: sys_por_arst_rst_n                                                      |
| 14:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                             |

<!-- image -->

## Table 14-6245. MAIN\_PLL\_MMR\_CFG\_PLL17\_CAL\_CTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:0  | CAL_IN  | R/W    | 0h      | Calibration input When cal_byp is 1'b0, this represents the initial condition for calibration. When cal_byp is 1'b1, this is the override value for calibration. Value is a signed integer with positive values delaying the faster path reset and negative values delaying the slower path reset. Reset Source: sys_por_arst_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.3.1.2.136 MAIN\_PLL\_MMR\_CFG\_PLL17\_CAL\_STAT Register

## 14.2.3.1.2.136.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_CAL\_STAT Register (Offset = 11064h) [reset = 0h]

PLL17\_CAL\_STAT - PLL17 Calibration Status Register

Return to Summary Table

Table 14-6246. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1064h         |

Figure 14-3098. MAIN\_PLL\_MMR\_CFG\_PLL17\_CAL\_STAT Name Register

| 31       | 30       | 29       | 28      | 27       | 26       | 25       | 24      |
|----------|----------|----------|---------|----------|----------|----------|---------|
| CAL_LOCK |          |          |         | RESERVED |          |          |         |
| R        |          |          |         | NONE     |          |          |         |
| 0h       |          |          |         | 0h       |          |          |         |
| 23       | 22       | 21       | 20      | 19       | 18       | 17       | 16      |
| RESERVED | RESERVED | RESERVED |         | LOCK_CNT | LOCK_CNT | LOCK_CNT |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 15       | 14       | 13       | 12      | 11       | 10       | 9        | 8       |
| RESERVED | RESERVED | RESERVED |         | CAL_OUT  | CAL_OUT  | CAL_OUT  |         |
| NONE     | NONE     | NONE     |         | R        | R        | R        |         |
| 0h       | 0h       | 0h       |         | 0h       | 0h       | 0h       |         |
| 7        | 6        | 5        | 4       | 3        | 2        | 1        | 0       |
| CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT | CAL_OUT  | CAL_OUT  | CAL_OUT  | CAL_OUT |
| R        | R        | R        | R       | R        | R        | R        | R       |
| 0h       | 0h       | 0h       | 0h      | 0h       | 0h       | 0h       | 0h      |

## Table 14-6247. MAIN\_PLL\_MMR\_CFG\_PLL17\_CAL\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | CAL_LOCK | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 30:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 19:16 | LOCK_CNT | R      | 0h      | Reserved for future use Reset Source: sys_por_arst_rst_n                                                                                                                                                                                                       |
| 15:12 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 11:0  | CAL_OUT  | R      | 0h      | Output of the calibration block if cal_byp = 1'b0. If cal_byp = 1'b1 it is a buffer version of cal_in[11:0]. Can be used to read the phase calibration state to for later use as an override value to bypass skew calibration Reset Source: sys_por_arst_rst_n |

14.2.3.1.2.137 MAIN\_PLL\_MMR\_CFG\_PLL17\_HSDIV\_CTRL0 Register

## 14.2.3.1.2.137.1 MAIN\_PLL\_MMR\_CFG\_PLL17\_HSDIV\_CTRL0 Register (Offset = 11080h) [reset = 0h]

HSDIV\_CTRL0 register for pll17

Return to Summary Table

## Table 14-6248. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PLL0            | 0069 1080h         |

Figure 14-3099. MAIN\_PLL\_MMR\_CFG\_PLL17\_HSDIV\_CTRL0 Name Register

| 31        | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|-----------|----------|----------|----------|----------|----------|----------|----------|
| RESET     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23        | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE      | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15        | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| CLKOUT_EN | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SYNC_DIS |
| R/W       | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7         | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED  | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    | HSDIV    |
| NONE      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h        | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-6249. MAIN\_PLL\_MMR\_CFG\_PLL17\_HSDIV\_CTRL0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESET     | R/W    | 0h      | SSM reset. When set to 1 the SSM modulator is in resetl Reset Source: sys_por_arst_rst_n                                                                      |
| 30:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 15    | CLKOUT_EN | R/W    | 0h      | CLKOUT1 enable 1'b0 - Synchronously disable CLKOUT1 1'b1 - Synchronously enable CLKOUT1 Reset Source: sys_por_arst_rst_n                                      |
| 14:9  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 8     | SYNC_DIS  | R/W    | 0h      | Disable divider synchronization logic 0 - Changes to DIV value synchronized to prevent glitches 1 - Changes are asynchronous Reset Source: sys_por_arst_rst_n |
| 7     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                      |
| 6:0   | HSDIV     | R/W    | 0h      | CLKOUT0 divider value (HSDIV1+1) Allowed values are 0-127 Reset Source: sys_por_arst_rst_n                                                                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.3.2 PLLCTRL0 Registers

Table 14-6251 lists the PLLCTRL0 registers. All register offset addresses not listed in Table 14-6251 should be considered as reserved locations and the register contents should not be modified.

## Table 14-6250. PLLCTRL0 Instances

| Instance     | Base Address   |
|--------------|----------------|
| PLLCTRL0     | 0041 0000h     |
| MCU_PLLCTRL0 | 4020 0000h     |

## Table 14-6251. PLLCTRL0 Registers

| Offset   | Acronym   | Register Name                               | PLLCTRL0 Physical Address   | MCU_PLLC TRL0 Physical Address   |
|----------|-----------|---------------------------------------------|-----------------------------|----------------------------------|
| 0h       | PID       | Peripheral identification register          | 0041 0000h                  | 4020 0000h                       |
| 100h     | PLLCTL    | PLL control register                        | 0041 0100h                  | 4020 0100h                       |
| 118h     | PLLDIV1   | PLL controller divider1 control register    | 0041 0118h                  | 4020 0118h                       |
| 11Ch     | PLLDIV2   | PLL controller divider2 control register    | 0041 011Ch                  | 4020 011Ch                       |
| 138h     | PLLCMD    | PLL Controller command register             | 0041 0138h                  | 4020 0138h                       |
| 13Ch     | PLLSTAT   | PLL Controller status register              | 0041 013Ch                  | 4020 013Ch                       |
| 140h     | ALNCTL    | PLL Controller clock align control register | 0041 0140h                  | 4020 0140h                       |
| 144h     | DCHANGE   | PLLDIV ratio change register                | 0041 0144h                  | 4020 0144h                       |

## 14.2.3.2.1 PID Register (Offset = 0h) [reset = 44815C00h]

PID is shown in Figure 14-3100 and described in Table 14-6253.

Return to the Summary Table.

Peripheral identification register

Table 14-6252. PID Instances

| Instance     | Physical Address   |
|--------------|--------------------|
| PLLCTRL0     | 0041 0000h         |
| MCU_PLLCTRL0 | 4020 0000h         |

## Figure 14-3100. PID Register

| 31     | 30     | 29   | 28   |   27 | 26    | 25    | 24    | 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
|--------|--------|------|------|------|-------|-------|-------|--------|--------|--------|--------|--------|--------|--------|--------|
| SCHEME | SCHEME | BU   | BU   |      |       |       |       |        | FUNC   | FUNC   | FUNC   | FUNC   | FUNC   | FUNC   | FUNC   |
| R-1h   | R-1h   | R-0h | R-0h |      |       |       |       |        | R-481h | R-481h | R-481h | R-481h | R-481h | R-481h | R-481h |
| 15     | 14     | 13   | 12   |   11 | 10    | 9     | 8     | 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
|        |        | RTL  | RTL  |      | MAJOR | MAJOR | MAJOR | CUSTOM | CUSTOM | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  | MINOR  |
|        |        | R-Bh | R-Bh |      | R-4h  | R-4h  | R-4h  | R-0h   | R-0h   | R-0h   | R-0h   | R-0h   | R-0h   | R-0h   | R-0h   |

LEGEND: R = Read Only; -n = value after reset

## Table 14-6253. PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                  |
|-------|---------|--------|---------|----------------------------------------------|
| 31-30 | SCHEME  | R      | 1h      | Peripheral identification register scheme    |
| 29-28 | BU      | R      | 0h      | Business Unit                                |
| 27-16 | FUNC    | R      | 481h    | Module ID                                    |
| 15-11 | RTL     | R      | Bh      | RTL revision. Will vary depending on release |
| 10-8  | MAJOR   | R      | 4h      | Major revision                               |
| 7-6   | CUSTOM  | R      | 0h      | Custom                                       |
| 5-0   | MINOR   | R      | 0h      | Minor revision                               |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 14.2.3.2.2 PLLCTL Register (Offset = 100h) [reset = X]

PLLCTL is shown in Figure 14-3101 and described in Table 14-6255.

Return to the Summary Table.

PLL control register

Table 14-6254. PLLCTL Instances

| Instance     | Physical Address   |
|--------------|--------------------|
| PLLCTRL0     | 0041 0100h         |
| MCU_PLLCTRL0 | 4020 0100h         |

## Figure 14-3101. PLLCTL Register

| 31      | 30     | 29       | 28     | 27     | 26     | 25       | 24      |
|---------|--------|----------|--------|--------|--------|----------|---------|
| RSVD2   | RSVD2  | RSVD2    | RSVD2  | RSVD2  | RSVD2  | RSVD2    | RSVD2   |
| R/W-0h  | R/W-0h | R/W-0h   | R/W-0h | R/W-0h | R/W-0h | R/W-0h   | R/W-0h  |
| 23      | 22     | 21       | 20     | 19     | 18     | 17       | 16      |
| RSVD2   | RSVD2  | RSVD2    | RSVD2  | RSVD2  | RSVD2  | RSVD2    | RSVD2   |
| R/W-0h  | R/W-0h | R/W-0h   | R/W-0h | R/W-0h | R/W-0h | R/W-0h   | R/W-0h  |
| 15      | 14     | 13       | 12     | 11     | 10     | 9        | 8       |
| RSVD2   | RSVD2  | RSVD2    | RSVD2  | RSVD2  | RSVD2  | EXCLKSRC | CLKMODE |
| R/W-0h  | R/W-0h | R/W-0h   | R/W-0h | R/W-0h | R/W-0h | R/W-0h   | R/W-X   |
| 7       | 6      | 5        | 4      | 3      | 2      | 1        | 0       |
| PLLSELB | RSVD1  | PLLENSRC | PLLDIS | PLLRST | RSVD   | PLLPWRDN | PLLEN   |
| R/W-0h  | R/W-0h | R/W-1h   | R/W-X  | R/W-X  | R/W-0h | R/W-1h   | R/W-0h  |

LEGEND: R/W = Read/Write; -n = value after reset

## Table 14-6255. PLLCTL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-10 | RSVD2    | R/W    | 0h      | Reserved                                                                                                                                                                             |
| 9     | EXCLKSRC | R/W    | 0h      | Selects between using bypass clock or an external clock source. 0 = bypass clock 1 = external clock source                                                                           |
| 8     | CLKMODE  | R/W    | X       | Reference Clock Selection. 1 = clkin_pi is the reference clock 0 = oscin_pi is the reference clock This bit is only applicable when d_clkmodesrc_pi = 1. It is otherwise don't care. |
| 7     | PLLSELB  | R/W    | 0h      | Selects PLL A versus PLL B. 1 = PLL B is selected. PLL A is put in power down (pll_a_pwrdn_po = 1) 0 = PLL A is selected. PLL B is put in power down. (pll_b_pwrdn_po = 1)           |
| 6     | RSVD1    | R/W    | 0h      | Reserved                                                                                                                                                                             |
| 5     | PLLENSRC | R/W    | 1h      | PLLEN Mux Control Source 1 = PLLEN Mux is controlled by input pllen_pi. PLLCTL.PLLEN is don't care 0 = PLLEN Mux is controlled by PLLCTL.PLLEN. pllen_pi is don't care               |

## Table 14-6255. PLLCTL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     4 | PLLDIS   | R/W    | X       | Asserts DISABLE to PLL if Supported 1 = PLL Controller output pll_disable_po = 1. 0 = PLL Controller output pll_disable_po = 0. Chip team must pay attention to the disable signal polarity of the PLL they use. Some PLLs may require PLLDIS = 1 to disable PLL, some PLLs require PLLDIS = 0 to disable PLL. Note that PLL Controller only supports one pll_disable_po output for both PLLA and PLLB. This is possible because the non-selected PLL is already placed in power down mode.                                                              |
|     3 | PLLRST   | R/W    | X       | Asserts RESET to PLL if Supported. Controls output pll_reset_po. 1 = PLL Controller output pll_reset_po = 1. 0 = PLL Controller output pll_reset_po = 0. Chip team must pay attention to the reset signal polarity of the PLL they use. Some PLLs require PLLRST = 1 to reset the PLL. Some PLLs require PLLRST = 0 to reset the PLL. Note that PLL Controller only supports one pll_reset_po output for both PLLA and PLLB. This is possible because the non-selected PLL is already placed in power down mode.                                         |
|     2 | RSVD     | R/W    | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|     1 | PLLPWRDN | R/W    | 1h      | Selects PLL Power Down for the PLL selected by PLLSELB. The PLL not selected by PLLSELB is NOT controlled by PLLPWRDN bit. The not-selected PLL will stay in power down regardless of PLLPWRDN value. 0 = Selected PLL Operational. If PLLSELB = 0 (PLLA selected), PLL controller output pll_a_pwrdn_po is deasserted low. If PLLSELB = 1 (PLLB selected), PLL controller output pll_b_pwrdn_po is deasserted low. 1 = Selected PLL Placed In Power Down State. If PLLSELB = 0 (PLLA selected), PLL controller outputs pll_a_pwrdn_po is asserted high. |
|     0 | PLLEN    | R/W    | 0h      | PLL Mode Enable This bit controls the multiplexer before the SYSCLK dividers D1 to Dn. 0 = Bypass Mode PreDiv, PLL, and PostDiv are bypassed. SYSCLK divided down directly from input reference clock refclk. 1 = PLL Mode PLL is used. SYSCLK divided down from PostDiv output                                                                                                                                                                                                                                                                          |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.3.2.3 PLLDIV1 Register (Offset = 118h) [reset = X]

PLLDIV1 is shown in Figure 14-3102 and described in Table 14-6257.

Return to the Summary Table.

PLL controller divider1 control register

Table 14-6256. PLLDIV1 Instances

| Instance     | Physical Address   |
|--------------|--------------------|
| PLLCTRL0     | 0041 0118h         |
| MCU_PLLCTRL0 | 4020 0118h         |

## Figure 14-3102. PLLDIV1 Register

| 31     | 30         | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|------------|--------|--------|--------|--------|--------|--------|
| RSVD1  | RSVD1      | RSVD1  | RSVD1  | RSVD1  | RSVD1  | RSVD1  | RSVD1  |
| R/W-0h | R/W-0h     | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h |
| 23     | 22         | 21     | 20     | 19     | 18     | 17     | 16     |
| RSVD1  | RSVD1      | RSVD1  | RSVD1  | RSVD1  | RSVD1  | RSVD1  | RSVD1  |
| R/W-0h | R/W-0h     | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h |
| 15     | 14         | 13     | 12     | 11     | 10     | 9      | 8      |
| DN_EN  | HALF_RATIO |        |        | RSVD   |        |        |        |
| R/W-X  | R/W-0h     |        |        | R/W-0h |        |        |        |
| 7      | 6          | 5      | 4      | 3      | 2      | 1      | 0      |
| RATIO  | RATIO      | RATIO  | RATIO  | RATIO  | RATIO  | RATIO  | RATIO  |
| R/W-X  | R/W-X      | R/W-X  | R/W-X  | R/W-X  | R/W-X  | R/W-X  | R/W-X  |

LEGEND: R/W = Read/Write; -n = value after reset

## Table 14-6257. PLLDIV1 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-16 | RSVD1      | R/W    | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 15    | DN_EN      | R/W    | X       | Divider Dn Enable 0 = Divider n Disabled. SYSCLKn is also gated before and after divider Dn. 1 = Divider n Enabled                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 14    | HALF_RATIO | R/W    | 0h      | Ratio is in half steps. Example 1: if RATIO = 00000 and HALFRATIO = 1 the divider will be /1.5. Example 2: RATIO = 10111 and HALFRATIO = 1 divider will be /24.5. Example 3: if RATIO = 00011 and HALFRATIO = 0 divider will be /4. THE HALF RATIO DIVIDER IS NOT A 50% DUTY CYCLE. It is a single 1x high clock pulse followed by low time until ratio is met. Note: To enable half step ratio dividers user must also set the associated bit in the PLLHDIVEN register PRIOR to writing the PLLDIVn register. If PLLHDIVEN register is not enabled then HALF_RATIO will not be writable. Changing the PLLHDIVEN register, set or clear, will not set or clear the HALF_RATIO bit in PLLDIVn register. This is to protect and enable backward compatible software in the chance it accidentally wrote this bit field. |
| 13-8  | RSVD       | R/W    | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

## Table 14-6257. PLLDIV1 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7-0   | RATIO   | R/W    | X       | Divider Dn Ratio (SYSCLKn divider) 00000 = /1 00001 = /2 00010 = /3 00011 = /4 00100 = /5 00101 = /6 00110 = /7 00111 = /8 01000 = /9 01001 = /10 01010 = /11 01011 = /12 01100 = /13 01101 = /14 01110 = /15 01111 = /16 10000 = /17 10001 = /18 10010 = /19 10011 = /20 10100 = /21 10101 = /22 10110 = /23 10111 = /24 11000 = /25 11001 = /26 11010 = /27 11011 = /28 11100 = /29 11101 = /30 11110 = /31 11111 = /32 Note that the actual PLLDIVx divide ratio will not be modified when this field is written to. User must also set the GOSET bit so that the SYSCLKs selected in ALNCTL can change their RATIOs to the new values and remain phase-aligned. Note: see HALF_RATIO bit. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.3.2.4 PLLDIV2 Register (Offset = 11Ch) [reset = X]

PLLDIV2 is shown in Figure 14-3103 and described in Table 14-6259.

Return to the Summary Table.

PLL controller divider2 control register

Table 14-6258. PLLDIV2 Instances

| Instance     | Physical Address   |
|--------------|--------------------|
| PLLCTRL0     | 0041 011Ch         |
| MCU_PLLCTRL0 | 4020 011Ch         |

## Figure 14-3103. PLLDIV2 Register

| 31     | 30         | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|------------|--------|--------|--------|--------|--------|--------|
| RSVD1  | RSVD1      | RSVD1  | RSVD1  | RSVD1  | RSVD1  | RSVD1  | RSVD1  |
| R/W-0h | R/W-0h     | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h |
| 23     | 22         | 21     | 20     | 19     | 18     | 17     | 16     |
| RSVD1  | RSVD1      | RSVD1  | RSVD1  | RSVD1  | RSVD1  | RSVD1  | RSVD1  |
| R/W-0h | R/W-0h     | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h |
| 15     | 14         | 13     | 12     | 11     | 10     | 9      | 8      |
| DN_EN  | HALF_RATIO |        |        | RSVD   |        |        |        |
| R/W-X  | R/W-0h     |        |        | R/W-0h |        |        |        |
| 7      | 6          | 5      | 4      | 3      | 2      | 1      | 0      |
| RATIO  | RATIO      | RATIO  | RATIO  | RATIO  | RATIO  | RATIO  | RATIO  |
| R/W-X  | R/W-X      | R/W-X  | R/W-X  | R/W-X  | R/W-X  | R/W-X  | R/W-X  |

LEGEND: R/W = Read/Write; -n = value after reset

## Table 14-6259. PLLDIV2 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-16 | RSVD1      | R/W    | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 15    | DN_EN      | R/W    | X       | Divider Dn Enable 0 = Divider n Disabled. SYSCLKn is also gated before and after divider Dn. 1 = Divider n Enabled                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 14    | HALF_RATIO | R/W    | 0h      | Ratio is in half steps. Example 1: if RATIO = 00000 and HALFRATIO = 1 the divider will be /1.5. Example 2: RATIO = 10111 and HALFRATIO = 1 divider will be /24.5. Example 3: if RATIO = 00011 and HALFRATIO = 0 divider will be /4. THE HALF RATIO DIVIDER IS NOT A 50% DUTY CYCLE. It is a single 1x high clock pulse followed by low time until ratio is met. Note: To enable half step ratio dividers user must also set the associated bit in the PLLHDIVEN register PRIOR to writing the PLLDIVn register. If PLLHDIVEN register is not enabled then HALF_RATIO will not be writable. Changing the PLLHDIVEN register, set or clear, will not set or clear the HALF_RATIO bit in PLLDIVn register. This is to protect and enable backward compatible software in the chance it accidentally wrote this bit field. |
| 13-8  | RSVD       | R/W    | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

## Table 14-6259. PLLDIV2 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7-0   | RATIO   | R/W    | X       | Divider Dn Ratio (SYSCLKn divider) 00000 = /1 00001 = /2 00010 = /3 00011 = /4 00100 = /5 00101 = 6 00110 = /7 00111 = /8 01000 = /9 01001 = /10 01010 = /11 01011 = /12 01100 = 13 01101 = /14 01110 = /15 01111 = /16 10000 = /17 10001 = /18 10010 = /19 10011 = /20 10100 = /21 10101 = /22 10110 = /23 10111 = /24 11000 = /25 11001 = /26 11010 = /27 11011 = /28 11100 = /29 11101 = /30 11110 = /31 11111 = /32 Note that the actual PLLDIVx divide ratio will not be modified when this field is written to. User must also set the GOSET bit so that the SYSCLKs selected in ALNCTL can change their RATIOs to the new values and remain phase-aligned. Note: see HALF_RATIO bit. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.3.2.5 PLLCMD Register (Offset = 138h) [reset = 0h]

PLLCMD is shown in Figure 14-3104 and described in Table 14-6261.

Return to the Summary Table.

PLL Controller command register

Table 14-6260. PLLCMD Instances

| Instance     | Physical Address   |
|--------------|--------------------|
| PLLCTRL0     | 0041 0138h         |
| MCU_PLLCTRL0 | 4020 0138h         |

## Figure 14-3104. PLLCMD Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25       | 24     |
|--------|--------|--------|--------|--------|--------|----------|--------|
| RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD     | RSVD   |
| R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h   | R/W-0h |
| 23     | 22     | 21     | 20     | 19     | 18     | 17       | 16     |
| RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD     | RSVD   |
| R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h   | R/W-0h |
| 15     | 14     | 13     | 12     | 11     | 10     | 9        | 8      |
| RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD     | RSVD   |
| R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h   | R/W-0h |
| 7      | 6      | 5      | 4      | 3      | 2      | 1        | 0      |
| RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | OSCPWRDN | GOSET  |
| R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h   | R/W-0h |

LEGEND: R/W = Read/Write; -n = value after reset

## Table 14-6261. PLLCMD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-2  | RSVD     | R/W    | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 1     | OSCPWRDN | R/W    | 0h      | Oscillator Power Down Command 1: A write of 1 (doesn't need to be a transition from 0 to 1) to this bit initiates oscillator power down command. 0: A write of 0 to this bit clears the bit to zero but causes no effect. Read from this field returns the value previously written. Once written a 1, the bit remains a 1 unless if user writes a 0 to it. Do not read this bit for status of oscillator power down. In the case when CLKMODE = 1 (CLKIN mode), write to OSCPWRDN bit still occurs, but no oscillator power down command is actually sent because osc is already in power down. Read from this bit returns the value written. |

## Table 14-6261. PLLCMD Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | GOSET   | R/W    | 0h      | GO bit for SYSCLKx phase alignment. GOSET = 1: A write of 1 to this bit signifies that the new divide ratios in PLLDIV [1:n] are taken into account at the nearest possible rising edge to phase align the clocks. The actual SYSCLKx to be aligned are selected in register ALNCTL. When divide-ratio change and clock alignment are completed, GOSET remains 1. Subsequent write of 1 to this register (even though the field was already a 1) causes the command for divide-ratio change and clock alignment. GOSET = 0: A write of 0 to this bit clears the bit to zero but causes no effect. Read from this field returns the value previously written. When writing consecutively to this field, the user must poll the GOSTAT between accesses to see if previous command for clock alignment and divide-ratio change has completed. Otherwise operation is undefined. Do not read GOSET in this command register for status. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.3.2.6 PLLSTAT Register (Offset = 13Ch) [reset = X]

PLLSTAT is shown in Figure 14-3105 and described in Table 14-6263.

Return to the Summary Table.

PLL Controller status register

Table 14-6262. PLLSTAT Instances

| Instance     | Physical Address   |
|--------------|--------------------|
| PLLCTRL0     | 0041 013Ch         |
| MCU_PLLCTRL0 | 4020 013Ch         |

## Figure 14-3105. PLLSTAT Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   |
| R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   |
| R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   |
| R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
|        |        | RSVD   |        |        | STABLE | LOCK   | GOSET  |
|        |        | R/W-0h |        |        | R-X    | R-0h   | R-0h   |

LEGEND: R = Read Only; R/W = Read/Write; -n = value after reset

## Table 14-6263. PLLSTAT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-3  | RSVD    | R/W    | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 2     | STABLE  | R      | X       | OSCIN Stable This bit shows the status of the rstclk_cnt_done_po signal. It indicates if the rstclk counter has finished counting, implying that the OSCIN/CLKIN is stable. The d_rstclk_cnt_pi must be set properly to allow rstclk counter to count sufficient amount of time for clock sources to become stable. 0 = rstclk counter not done counting, implying OSCIN/CLKIN input may not yet be stable. 1 = OSCIN/CLKIN is assumed to be stable. This bit is set to 1 if any one of the three cases is true: - rstclk counter has finished counting d_rstclk_cnt_pi number of rstclk cycles. - rstclk counter is parametrized out and does not exist, in which case OSCIN/CLKIN is assumed to be stable when por_pi_n is de- asserted. |

## Table 14-6263. PLLSTAT Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     1 | LOCK    | R      | 0h      | PLL Core STATUS This bit returns the lock status of the selected PLL core (if supported by PLL core). For example, if PLLSELB = 0 (PLLA selected), it reflects the status of pll_a_lock_i. If PLLSELB-1 (PLLB selected), it reflects the status of pll_b_lock_i. 0 = PLL core not locked. The corresponding PLL Controller output pll_[x]_lock_out = 0. (where [x] is a or b depending on PLLSELB). 1 = PLL core locked. The corresponding PLL Controller output pll_[x]_lock_out = 1. (where [x] is a or b depending on PLLSELB). Note that not all PLL Core supports the lock signal. Check the PLL used to see if it has a functional lock output. Therefore this bit may not need to be documented to users. |
|     0 | GOSET   | R      | 0h      | Reflects the status of GO transition. Read from this register returns the status of the GO operation. Writes to the register are ignored. GOSTAT = 1: This bit goes to 1 as soon as GOSET in PLLCMD is written to. It remains a 1 when GO operation (divide-ratio change and clock alignment) is in progress. This bit automatically clears to 0 when GO operation is completed. GOSTAT = 0: No GO operation in progress. Software note: Users must not initiate another GOSET operation in PLLCMD until GOSTAT is cleared to 0.                                                                                                                                                                                 |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.3.2.7 ALNCTL Register (Offset = 140h) [reset = 3h]

ALNCTL is shown in Figure 14-3106 and described in Table 14-6265.

Return to the Summary Table.

PLL Controller clock align control register

Table 14-6264. ALNCTL Instances

| Instance     | Physical Address   |
|--------------|--------------------|
| PLLCTRL0     | 0041 0140h         |
| MCU_PLLCTRL0 | 4020 0140h         |

## Figure 14-3106. ALNCTL Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   |
| R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   | RSVD   |
| R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h | R/W-0h |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| ALN    | ALN    | ALN    | ALN    | ALN    | ALN    | ALN    | ALN    |
| R/W-1h | R/W-1h | R/W-1h | R/W-1h | R/W-1h | R/W-1h | R/W-1h | R/W-1h |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| ALN    | ALN    | ALN    | ALN    | ALN    | ALN    | ALN    | ALN1   |
| R/W-1h | R/W-1h | R/W-1h | R/W-1h | R/W-1h | R/W-1h | R/W-1h | R/W-1h |

LEGEND: R/W = Read/Write; -n = value after reset

## Table 14-6265. ALNCTL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-16 | RSVD    | R/W    | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 15-1  | ALN     | R/W    | 1h      | SYSCLKx needs to be aligned with other clocks selected in this register. ALNx = 0: Do not need to align SYSCLKx to other clocks. SYSCLKx is left free-running. ALNx = 1: Align SYSCLKx to other clocks selected in this register Software note: This bit should only be modified when GOSTAT is 0. Software note: In the case when a divider is disabled (DxEN = 0) but the respective ALNx = 1, GO operation should ignore ALNx = 1. DxEN takes priority. Existence of ALN [8:3] are determined by RTL parameter SYSCLK. If the corresponding SYSCLK does not exist, the ALNx bit will be read-only and default to 0. |
| 0     | ALN1    | R/W    | 1h      | SYSCLK1 needs to be aligned with other clocks selected in this register. ALN1 = 0: Do not need to align SYSCLK1 to other clocks. SYSCLK1 is left free-running. ALN1 = 1: Align SYSCLK1 to other clocks selected in this register Software note: This bit should only be modified when GOSTAT is 0. Software note: in the case when a divider is disabled (D1EN = 0) but ALN1 = 1, GO operation should ignore ALN1 = 1. D1EN takes priority.                                                                                                                                                                            |