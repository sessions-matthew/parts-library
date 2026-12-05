## 14.7.8.2.16 ECC\_AGGR\_AGGR\_STATUS\_CLR Register

## 14.7.8.2.16.1 ECC\_AGGR\_AGGR\_STATUS\_CLR Register (Offset = 20Ch) [reset = 0h]

AGGR interrupt status clear Register

Return to Summary Table

## Table 14-15400. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 020Ch         |
| PDMA1           | 00C0 120Ch         |

## Figure 14-7622. ECC\_AGGR\_AGGR\_STATUS\_CLR Name Register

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

## Table 14-15401. ECC\_AGGR\_AGGR\_STATUS\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                        |
| 3:2   | TIMEOUT  | R/WD   | 0h      | interrupt status clear for svbus timeout errors |
| 1:0   | PARITY   | R/WD   | 0h      | interrupt status clear for parity errors        |

## 14.8 Peripherals Registers

## 14.8.1 Audio Registers

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.1.1 MCASP

## MCASP

14.8.1.1.1 MCASP Summaries

## MCASP Summaries

Table 14-15402. MCASP Registers, Base Address=02B0 0000h, Length=8192

| Offset   |   Length | Register Name          | MCASP0 Physical Address   | MCASP1 Physical Address   | MCASP2 Physical Address   |
|----------|----------|------------------------|---------------------------|---------------------------|---------------------------|
| 0h       |       32 | MCASP_PID              | 02B0 0000h                | 02B1 0000h                | 02B2 0000h                |
| 4h       |       32 | MCASP_PWRIDLESYSCONFIG | 02B0 0004h                | 02B1 0004h                | 02B2 0004h                |
| 10h      |       32 | MCASP_PFUNC            | 02B0 0010h                | 02B1 0010h                | 02B2 0010h                |
| 14h      |       32 | MCASP_PDIR             | 02B0 0014h                | 02B1 0014h                | 02B2 0014h                |
| 18h      |       32 | MCASP_PDOUT            | 02B0 0018h                | 02B1 0018h                | 02B2 0018h                |
| 1Ch      |       32 | MCASP_PDIN             | 02B0 001Ch                | 02B1 001Ch                | 02B2 001Ch                |
| 20h      |       32 | MCASP_PDCLR            | 02B0 0020h                | 02B1 0020h                | 02B2 0020h                |
| 44h      |       32 | MCASP_GBLCTL           | 02B0 0044h                | 02B1 0044h                | 02B2 0044h                |
| 48h      |       32 | MCASP_AMUTE            | 02B0 0048h                | 02B1 0048h                | 02B2 0048h                |
| 4Ch      |       32 | MCASP_DLBCTL           | 02B0 004Ch                | 02B1 004Ch                | 02B2 004Ch                |
| 50h      |       32 | MCASP_DITCTL           | 02B0 0050h                | 02B1 0050h                | 02B2 0050h                |
| 60h      |       32 | MCASP_RGBLCTL          | 02B0 0060h                | 02B1 0060h                | 02B2 0060h                |
| 64h      |       32 | MCASP_RMASK            | 02B0 0064h                | 02B1 0064h                | 02B2 0064h                |
| 68h      |       32 | MCASP_RFMT             | 02B0 0068h                | 02B1 0068h                | 02B2 0068h                |
| 6Ch      |       32 | MCASP_AFSRCTL          | 02B0 006Ch                | 02B1 006Ch                | 02B2 006Ch                |
| 70h      |       32 | MCASP_ACLKRCTL         | 02B0 0070h                | 02B1 0070h                | 02B2 0070h                |
| 74h      |       32 | MCASP_AHCLKRCTL        | 02B0 0074h                | 02B1 0074h                | 02B2 0074h                |
| 78h      |       32 | MCASP_RTDM             | 02B0 0078h                | 02B1 0078h                | 02B2 0078h                |
| 7Ch      |       32 | MCASP_RINTCTL          | 02B0 007Ch                | 02B1 007Ch                | 02B2 007Ch                |
| 80h      |       32 | MCASP_RSTAT            | 02B0 0080h                | 02B1 0080h                | 02B2 0080h                |
| 84h      |       32 | MCASP_RSLOT            | 02B0 0084h                | 02B1 0084h                | 02B2 0084h                |
| 88h      |       32 | MCASP_RCLKCHK          | 02B0 0088h                | 02B1 0088h                | 02B2 0088h                |
| 8Ch      |       32 | MCASP_PIDTCTL          | 02B0 008Ch                | 02B1 008Ch                | 02B2 008Ch                |
| A0h      |       32 | MCASP_XGBLCTL          | 02B0 00A0h                | 02B1 00A0h                | 02B2 00A0h                |
| A4h      |       32 | MCASP_XMASK            | 02B0 00A4h                | 02B1 00A4h                | 02B2 00A4h                |
| A8h      |       32 | MCASP_XFMT             | 02B0 00A8h                | 02B1 00A8h                | 02B2 00A8h                |
| ACh      |       32 | MCASP_AFSXCTL          | 02B0 00ACh                | 02B1 00ACh                | 02B2 00ACh                |
| B0h      |       32 | MCASP_ACLKXCTL         | 02B0 00B0h                | 02B1 00B0h                | 02B2 00B0h                |
| B4h      |       32 | MCASP_AHCLKXCTL        | 02B0 00B4h                | 02B1 00B4h                | 02B2 00B4h                |
| B8h      |       32 | MCASP_XTDM             | 02B0 00B8h                | 02B1 00B8h                | 02B2 00B8h                |
| BCh      |       32 | MCASP_XINTCTL          | 02B0 00BCh                | 02B1 00BCh                | 02B2 00BCh                |
| C0h      |       32 | MCASP_XSTAT            | 02B0 00C0h                | 02B1 00C0h                | 02B2 00C0h                |
| C4h      |       32 | MCASP_XSLOT            | 02B0 00C4h                | 02B1 00C4h                | 02B2 00C4h                |
| C8h      |       32 | MCASP_XCLKCHK          | 02B0 00C8h                | 02B1 00C8h                | 02B2 00C8h                |
| CCh      |       32 | MCASP_XEVTCTL          | 02B0 00CCh                | 02B1 00CCh                | 02B2 00CCh                |
| 100h     |       32 | MCASP_DITCSRA0         | 02B0 0100h                | 02B1 0100h                | 02B2 0100h                |
| 104h     |       32 | MCASP_DITCSRA1         | 02B0 0104h                | 02B1 0104h                | 02B2 0104h                |
| 108h     |       32 | MCASP_DITCSRA2         | 02B0 0108h                | 02B1 0108h                | 02B2 0108h                |

<!-- image -->

## Table 14-15402. MCASP Registers, Base Address=02B0 0000h, Length=8192 (continued)

| Offset    | Length   | Register Name           | MCASP0 Physical Address   | MCASP1 Physical Address   | MCASP2 Physical Address   |
|-----------|----------|-------------------------|---------------------------|---------------------------|---------------------------|
| 10Ch      | 32       | MCASP_DITCSRA3          | 02B0 010Ch                | 02B1 010Ch                | 02B2 010Ch                |
| 110h      | 32       | MCASP_DITCSRA4          | 02B0 0110h                | 02B1 0110h                | 02B2 0110h                |
| 114h      | 32       | MCASP_DITCSRA5          | 02B0 0114h                | 02B1 0114h                | 02B2 0114h                |
| 118h      | 32       | MCASP_DITCSRB0          | 02B0 0118h                | 02B1 0118h                | 02B2 0118h                |
| 11Ch      | 32       | MCASP_DITCSRB1          | 02B0 011Ch                | 02B1 011Ch                | 02B2 011Ch                |
| 120h      | 32       | MCASP_DITCSRB2          | 02B0 0120h                | 02B1 0120h                | 02B2 0120h                |
| 124h      | 32       | MCASP_DITCSRB3          | 02B0 0124h                | 02B1 0124h                | 02B2 0124h                |
| 128h      | 32       | MCASP_DITCSRB4          | 02B0 0128h                | 02B1 0128h                | 02B2 0128h                |
| 12Ch      | 32       | MCASP_DITCSRB5          | 02B0 012Ch                | 02B1 012Ch                | 02B2 012Ch                |
| 130h      | 32       | MCASP_DITUDRA0          | 02B0 0130h                | 02B1 0130h                | 02B2 0130h                |
| 134h      | 32       | MCASP_DITUDRA1          | 02B0 0134h                | 02B1 0134h                | 02B2 0134h                |
| 138h      | 32       | MCASP_DITUDRA2          | 02B0 0138h                | 02B1 0138h                | 02B2 0138h                |
| 13Ch      | 32       | MCASP_DITUDRA3          | 02B0 013Ch                | 02B1 013Ch                | 02B2 013Ch                |
| 140h      | 32       | MCASP_DITUDRA4          | 02B0 0140h                | 02B1 0140h                | 02B2 0140h                |
| 144h      | 32       | MCASP_DITUDRA5          | 02B0 0144h                | 02B1 0144h                | 02B2 0144h                |
| 148h      | 32       | MCASP_DITUDRB0          | 02B0 0148h                | 02B1 0148h                | 02B2 0148h                |
| 14Ch      | 32       | MCASP_DITUDRB1          | 02B0 014Ch                | 02B1 014Ch                | 02B2 014Ch                |
| 150h      | 32       | MCASP_DITUDRB2          | 02B0 0150h                | 02B1 0150h                | 02B2 0150h                |
| 154h      | 32       | MCASP_DITUDRB3          | 02B0 0154h                | 02B1 0154h                | 02B2 0154h                |
| 158h      | 32       | MCASP_DITUDRB4          | 02B0 0158h                | 02B1 0158h                | 02B2 0158h                |
| 15Ch      | 32       | MCASP_DITUDRB5          | 02B0 015Ch                | 02B1 015Ch                | 02B2 015Ch                |
| 180h      | 32       | MCASP_SRCTL0            | 02B0 0180h                | 02B1 0180h                | 02B2 0180h                |
| 184h      | 32       | MCASP_SRCTL1            | 02B0 0184h                | 02B1 0184h                | 02B2 0184h                |
| 188h      | 32       | MCASP_SRCTL2            | 02B0 0188h                | 02B1 0188h                | 02B2 0188h                |
| 18Ch      | 32       | MCASP_SRCTL3            | 02B0 018Ch                | 02B1 018Ch                | 02B2 018Ch                |
| 190h      | 32       | MCASP_SRCTL4            | 02B0 0190h                | 02B1 0190h                | 02B2 0190h                |
| 194h      | 32       | MCASP_SRCTL5            | 02B0 0194h                | 02B1 0194h                | 02B2 0194h                |
| 198h      | 32       | MCASP_SRCTL6            | 02B0 0198h                | 02B1 0198h                | 02B2 0198h                |
| 19Ch      | 32       | MCASP_SRCTL7            | 02B0 019Ch                | 02B1 019Ch                | 02B2 019Ch                |
| 1A0h      | 32       | MCASP_SRCTL8            | 02B0 01A0h                | 02B1 01A0h                | 02B2 01A0h                |
| 1A4h      | 32       | MCASP_SRCTL9            | 02B0 01A4h                | 02B1 01A4h                | 02B2 01A4h                |
| 1A8h      | 32       | MCASP_SRCTL10           | 02B0 01A8h                | 02B1 01A8h                | 02B2 01A8h                |
| 1ACh      | 32       | MCASP_SRCTL11           | 02B0 01ACh                | 02B1 01ACh                | 02B2 01ACh                |
| 1B0h      | 32       | MCASP_SRCTL12           | 02B0 01B0h                | 02B1 01B0h                | 02B2 01B0h                |
| 1B4h      | 32       | MCASP_SRCTL13           | 02B0 01B4h                | 02B1 01B4h                | 02B2 01B4h                |
| 1B8h      | 32       | MCASP_SRCTL14           | 02B0 01B8h                | 02B1 01B8h                | 02B2 01B8h                |
| 1BCh      | 32       | MCASP_SRCTL15           | 02B0 01BCh                | 02B1 01BCh                | 02B2 01BCh                |
| 200h      | 32       | MCASP_XBUF0             | 02B0 0200h                | 02B1 0200h                | 02B2 0200h                |
| 204h      | 32       | MCASP_XBUF1             | 02B0 0204h                | 02B1 0204h                | 02B2 0204h                |
| 208h      | 32       | MCASP_XBUF2             | 02B0 0208h                | 02B1 0208h                | 02B2 0208h                |
| 20Ch 210h | 32 32    | MCASP_XBUF3 MCASP_XBUF4 | 02B0 020Ch 02B0 0210h     | 02B1 020Ch 02B1 0210h     | 02B2 020Ch 02B2 0210h     |
| 214h      | 32       | MCASP_XBUF5             | 02B0 0214h                | 02B1 0214h                | 02B2 0214h                |
| 218h      | 32       | MCASP_XBUF6             | 02B0 0218h                | 02B1 0218h                | 02B2 0218h                |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15402. MCASP Registers, Base Address=02B0 0000h, Length=8192 (continued)

| Offset   |   Length | Register Name   | MCASP0 Physical Address   | MCASP1 Physical Address   | MCASP2 Physical Address   |
|----------|----------|-----------------|---------------------------|---------------------------|---------------------------|
| 21Ch     |       32 | MCASP_XBUF7     | 02B0 021Ch                | 02B1 021Ch                | 02B2 021Ch                |
| 220h     |       32 | MCASP_XBUF8     | 02B0 0220h                | 02B1 0220h                | 02B2 0220h                |
| 224h     |       32 | MCASP_XBUF9     | 02B0 0224h                | 02B1 0224h                | 02B2 0224h                |
| 228h     |       32 | MCASP_XBUF10    | 02B0 0228h                | 02B1 0228h                | 02B2 0228h                |
| 22Ch     |       32 | MCASP_XBUF11    | 02B0 022Ch                | 02B1 022Ch                | 02B2 022Ch                |
| 230h     |       32 | MCASP_XBUF12    | 02B0 0230h                | 02B1 0230h                | 02B2 0230h                |
| 234h     |       32 | MCASP_XBUF13    | 02B0 0234h                | 02B1 0234h                | 02B2 0234h                |
| 238h     |       32 | MCASP_XBUF14    | 02B0 0238h                | 02B1 0238h                | 02B2 0238h                |
| 23Ch     |       32 | MCASP_XBUF15    | 02B0 023Ch                | 02B1 023Ch                | 02B2 023Ch                |
| 280h     |       32 | MCASP_RBUF0     | 02B0 0280h                | 02B1 0280h                | 02B2 0280h                |
| 284h     |       32 | MCASP_RBUF1     | 02B0 0284h                | 02B1 0284h                | 02B2 0284h                |
| 288h     |       32 | MCASP_RBUF2     | 02B0 0288h                | 02B1 0288h                | 02B2 0288h                |
| 28Ch     |       32 | MCASP_RBUF3     | 02B0 028Ch                | 02B1 028Ch                | 02B2 028Ch                |
| 290h     |       32 | MCASP_RBUF4     | 02B0 0290h                | 02B1 0290h                | 02B2 0290h                |
| 294h     |       32 | MCASP_RBUF5     | 02B0 0294h                | 02B1 0294h                | 02B2 0294h                |
| 298h     |       32 | MCASP_RBUF6     | 02B0 0298h                | 02B1 0298h                | 02B2 0298h                |
| 29Ch     |       32 | MCASP_RBUF7     | 02B0 029Ch                | 02B1 029Ch                | 02B2 029Ch                |
| 2A0h     |       32 | MCASP_RBUF8     | 02B0 02A0h                | 02B1 02A0h                | 02B2 02A0h                |
| 2A4h     |       32 | MCASP_RBUF9     | 02B0 02A4h                | 02B1 02A4h                | 02B2 02A4h                |
| 2A8h     |       32 | MCASP_RBUF10    | 02B0 02A8h                | 02B1 02A8h                | 02B2 02A8h                |
| 2ACh     |       32 | MCASP_RBUF11    | 02B0 02ACh                | 02B1 02ACh                | 02B2 02ACh                |
| 2B0h     |       32 | MCASP_RBUF12    | 02B0 02B0h                | 02B1 02B0h                | 02B2 02B0h                |
| 2B4h     |       32 | MCASP_RBUF13    | 02B0 02B4h                | 02B1 02B4h                | 02B2 02B4h                |
| 2B8h     |       32 | MCASP_RBUF14    | 02B0 02B8h                | 02B1 02B8h                | 02B2 02B8h                |
| 2BCh     |       32 | MCASP_RBUF15    | 02B0 02BCh                | 02B1 02BCh                | 02B2 02BCh                |
| 1000h    |       32 | MCASP_WFIFOCTL  | 02B0 1000h                | 02B1 1000h                | 02B2 1000h                |
| 1004h    |       32 | MCASP_WFIFOSTS  | 02B0 1004h                | 02B1 1004h                | 02B2 1004h                |
| 1008h    |       32 | MCASP_RFIFOCTL  | 02B0 1008h                | 02B1 1008h                | 02B2 1008h                |
| 100Ch    |       32 | MCASP_RFIFOSTS  | 02B0 100Ch                | 02B1 100Ch                | 02B2 100Ch                |

14.8.1.1.2 MCASP Registers

MCASP Registers

## 14.8.1.1.2.1 MCASP\_PID Register

## 14.8.1.1.2.1.1 MCASP\_PID Register (Offset = 0h) [reset = 44307B02h]

The revision identification register (PID) contains identification data for the peripheral.

Return to Summary Table

## Table 14-15403. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0000h         |
| MCASP1          | 02B1 0000h         |
| MCASP2          | 02B2 0000h         |

## Figure 14-7623. MCASP\_PID Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| REV       | REV       | REV       | REV       | REV       | REV       | REV       | REV       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| REV       | REV       | REV       | REV       | REV       | REV       | REV       | REV       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| REV       | REV       | REV       | REV       | REV       | REV       | REV       | REV       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| REV       | REV       | REV       | REV       | REV       | REV       | REV       | REV       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h | 44307B02h |

## Table 14-15404. MCASP\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset     | Description                        |
|-------|---------|--------|-----------|------------------------------------|
| 31:0  | REV     | R      | 44307B02h | Identifies revision of peripheral. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.1.1.2.2 MCASP\_PWRIDLESYSCONFIG Register

## 14.8.1.1.2.2.1 MCASP\_PWRIDLESYSCONFIG Register (Offset = 4h) [reset = 2h]

Return to Summary Table

Table 14-15405. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0004h         |
| MCASP1          | 02B1 0004h         |
| MCASP2          | 02B2 0004h         |

## Figure 14-7624. MCASP\_PWRIDLESYSCONFIG Name Register

| 31               | 30               | 29               | 28         | 27         | 26         | 25         | 24         |
|------------------|------------------|------------------|------------|------------|------------|------------|------------|
| RESERVED66       | RESERVED66       | RESERVED66       | RESERVED66 | RESERVED66 | RESERVED66 | RESERVED66 | RESERVED66 |
| R                | R                | R                | R          | R          | R          | R          | R          |
| 0h               | 0h               | 0h               | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23               | 22               | 21               | 20         | 19         | 18         | 17         | 16         |
| RESERVED66       | RESERVED66       | RESERVED66       | RESERVED66 | RESERVED66 | RESERVED66 | RESERVED66 | RESERVED66 |
| R                | R                | R                | R          | R          | R          | R          | R          |
| 0h               | 0h               | 0h               | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15               | 14               | 13               | 12         | 11         | 10         | 9          | 8          |
| RESERVED66       | RESERVED66       | RESERVED66       | RESERVED66 | RESERVED66 | RESERVED66 | RESERVED66 | RESERVED66 |
| R                | R                | R                | R          | R          | R          | R          | R          |
| 0h               | 0h               | 0h               | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7                | 6                | 5                | 4          | 3          | 2          | 1          | 0          |
| RESERVED66 OTHER | RESERVED66 OTHER | RESERVED66 OTHER |            |            |            | IDLEMODE   | IDLEMODE   |
| R                | R                | R                | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h               | 0h               | 0h               | 0h         | 0h         | 0h         | 2h         | 2h         |

## Table 14-15406. MCASP\_PWRIDLESYSCONFIG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED66 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 5:2   | OTHER      | R/W    | 0h      | Reserved for future programming.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 1:0   | IDLEMODE   | R/W    | 2h      | Power management Configuration of the local target state management mode. By definition, target can handle read/write transaction as long as it is out of IDLE state. 0 Force-idle mode: local target's idle state follows (acknowledges) the system's idle requests unconditionally, i.e. regardless of the IP module's internal requirements. Backup mode, for debug only. 1 No-idle mode: local target never enters idle state. Backup mode, for debug only. 2 Smart-idle mode: local target's idle state eventually follows (acknowledges) the system's idle requests, depending on the IP module's internal requirements. IP module shall not generate (IRQ- or DMA-request- related) wakeup events. 3 Reserved. |

## 14.8.1.1.2.3 MCASP\_PFUNC Register

## 14.8.1.1.2.3.1 MCASP\_PFUNC Register (Offset = 10h) [reset = 0h]

The pin function register (PFUNC) specifies the function of AXRn, ACLKX, AHCLKX, AFSX, ACLKR, AHCLKR, and AFSR pins as either a McASP pin or a general-purpose input/output (GPIO) pin. CAUTION: Writing a value other than 0 to reserved bits in this register may cause improper device operation.

Return to Summary Table

Table 14-15407. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0010h         |
| MCASP1          | 02B1 0010h         |
| MCASP2          | 02B2 0010h         |

## Figure 14-7625. MCASP\_PFUNC Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| AFSR       | AHCLKR     | ACLKR      | AFSX       | AHCLKX     | ACLKX      | AMUTE      | RESERVED67 |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED67 | RESERVED67 | RESERVED67 | RESERVED67 | RESERVED67 | RESERVED67 | RESERVED67 | RESERVED67 |
| 14         | 14         | 14         | 14         | 14         | 14         | 14         | 14         |
| 13         | 13         | 13         | 13         | 13         | 13         | 13         | 13         |
| 15 12      | 11         | 10         | 9          | 8          | RESERVED67 | R 0h 6     | 5          |
| 4          | 4          | 4          | 4          | 4          | 4          | 4          | 4          |
| 3          | 3          | 3          | 3          | 3          | 3          | 3          | 3          |
| 2          | 2          | 2          | 2          | 2          | 2          | 2          | 2          |
| 7 1 R 0h   | 0          | RESERVED67 | 0h         | AXR R/W    |            |            |            |

## Table 14-15408. MCASP\_PFUNC Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                                     |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------|
|    31 | AFSR    | R/W    | 0h      | Determines if AFSR pin functions as McASP or GPIO. 0 Pin functions as McASP pin. 1 Pin functions as GPIO pin.   |
|    30 | AHCLKR  | R/W    | 0h      | Determines if AHCLKR pin functions as McASP or GPIO. 0 Pin functions as McASP pin. 1 Pin functions as GPIO pin. |
|    29 | ACLKR   | R/W    | 0h      | Determines if ACLKR pin functions as McASP or GPIO. 0 Pin functions as McASP pin. 1 Pin functions as GPIO pin.  |
|    28 | AFSX    | R/W    | 0h      | Determines if AFSX pin functions as McASP or GPIO. 0 Pin functions as McASP pin. 1 Pin functions as GPIO pin.   |
|    27 | AHCLKX  | R/W    | 0h      | Determines if AHCLKX pin functions as McASP or GPIO. 0 Pin functions as McASP pin. 1 Pin functions as GPIO pin. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15408. MCASP\_PFUNC Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                    |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------|
| 26    | ACLKX      | R/W    | 0h      | Determines if ACLKX pin functions as McASP or GPIO. 0 Pin functions as McASP pin. 1 Pin functions as GPIO pin. |
| 25    | AMUTE      | R/W    | 0h      | Determines if AMUTE pin functions as McASP or GPIO. 0 Pin functions as McASP pin. 1 Pin functions as GPIO pin. |
| 24:4  | RESERVED67 | R      | 0h      |                                                                                                                |
| 3:0   | AXR        | R/W    | 0h      | Determines if AXRn pin functions as McASP or GPIO. 0 Pin functions as McASP pin. 1 Pin functions as GPIO pin.  |

## 14.8.1.1.2.4 MCASP\_PDIR Register

## 14.8.1.1.2.4.1 MCASP\_PDIR Register (Offset = 14h) [reset = 0h]

The pin direction register (PDIR) specifies the direction of AXRn, ACLKX, AHCLKX, AFSX, ACLKR, AHCLKR, and AFSR pins as either an input or an output pin. Regardless of the pin function register (PFUNC) setting, each PDIR bit must be set to 1 for the specified pin to be enabled as an output and each PDIR bit must be cleared to 0 for the specified pin to be an input. For example, if the McASP is configured to use an internally-generated bit clock and the clock is to be driven out to the system, the PFUNC bit must be cleared to 0 (McASP function) and the PDIR bit must be set to 1 (an output). When AXRn is configured to transmit, the PFUNC bit must be cleared to 0 (McASP function) and the PDIR bit must be set to 1 (an output). Similarly, when AXRn is configured to receive, the PFUNC bit must be cleared to 0 (McASP function) and the PDIR bit must be cleared to 0 (an input). CAUTION: Writing a value other than 0 to reserved bits in this register may cause improper device operation. The number of serializers is device/instance specific. See device datasheet for the number of serializers supported by each instance. Invalid bit settings are reserved.

## Return to Summary Table

## Table 14-15409. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0014h         |
| MCASP1          | 02B1 0014h         |
| MCASP2          | 02B2 0014h         |

## Figure 14-7626. MCASP\_PDIR Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| AFSR       | AHCLKR     | ACLKR      | AFSX       | AHCLKX     | ACLKX      | AMUTE      | RESERVED68 |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED68 | RESERVED68 | RESERVED68 | RESERVED68 | RESERVED68 | RESERVED68 | RESERVED68 | RESERVED68 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| AXR        | AXR        | AXR        | AXR        | AXR        | AXR        | AXR        | AXR        |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| AXR        | AXR        | AXR        | AXR        | AXR        | AXR        | AXR        | AXR        |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15410. MCASP\_PDIR Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|    31 | AFSR    | R/W    | 0h      | Determines if AFSR pin functions as an input or output. 0 Pin functions as input. 1 Pin functions as output.                                                                                                                                                                                               |
|    30 | AHCLKR  | R/W    | 0h      | NOTE: AHCLKR, AHCLKX pins are not available on the SOC pinmux directly, but through a clock routing logic that maps the SOC pins (AUDIO_EXT_REFCLK[1:0]) to the McASP clocks. Therefore, GPIO mode control is not functional for these specific pins. 0 Pin functions as input. 1 Pin functions as output. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15410. MCASP\_PDIR Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 29    | ACLKR      | R/W    | 0h      | Determines if ACLKR pin functions as an input or output. 0 Pin functions as input. 1 Pin functions as output.                                                                                                                                                                                              |
| 28    | AFSX       | R/W    | 0h      | Determines if AFSX pin functions as an input or output. 0 Pin functions as input. 1 Pin functions as output.                                                                                                                                                                                               |
| 27    | AHCLKX     | R/W    | 0h      | NOTE: AHCLKR, AHCLKX pins are not available on the SOC pinmux directly, but through a clock routing logic that maps the SOC pins (AUDIO_EXT_REFCLK[1:0]) to the McASP clocks. Therefore, GPIO mode control is not functional for these specific pins. 0 Pin functions as input. 1 Pin functions as output. |
| 26    | ACLKX      | R/W    | 0h      | Determines if ACLKX pin functions as an input or output. 0 Pin functions as input. 1 Pin functions as output.                                                                                                                                                                                              |
| 25    | AMUTE      | R/W    | 0h      | Determines if AMUTE pin functions as an input or output. 0 Pin functions as input. 1 Pin functions as output.                                                                                                                                                                                              |
| 24:16 | RESERVED68 | R      | 0h      |                                                                                                                                                                                                                                                                                                            |
| 15:0  | AXR        | R/W    | 0h      | Determines if AXRn pin functions as an input or output. 0 Pin functions as input. 1 Pin functions as output.                                                                                                                                                                                               |

## 14.8.1.1.2.5 MCASP\_PDOUT Register

## 14.8.1.1.2.5.1 MCASP\_PDOUT Register (Offset = 18h) [reset = 0h]

The pin data output register (PDOUT) holds a value for data out at all times, and may be read back at all times. The value held by PDOUT is not affected by writing to PDIR and PFUNC. However, the data value in PDOUT is driven out onto the McASP pin only if the corresponding bit in PFUNC is set to 1 (GPIO function) and the corresponding bit in PDIR is set to 1 (output). When reading data, returns the corresponding bit value in PDOUT[n], does not return input from I/O pin; when writing data, writes to the corresponding PDOUT[n] bit. PDOUT has these aliases or alternate addresses: PDSET When written to at this address, writing a 1 to a bit in PDSET sets the corresponding bit in PDOUT to 1; writing a 0 has no effect and keeps the bits in PDOUT unchanged. PDCLR When written to at this address, writing a 1 to a bit in PDCLR clears the corresponding bit in PDOUT to 0; writing a 0 has no effect and keeps the bits in PDOUT unchanged. There is only one set of data out bits, PDOUT[31-0]. The other registers, PDSET and PDCLR, are just different addresses for the same control bits, with different behaviors during writes. CAUTION: Writing a value other than 0 to reserved bits in this register may cause improper device operation.

## Return to Summary Table

Table 14-15411. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0018h         |
| MCASP1          | 02B1 0018h         |
| MCASP2          | 02B2 0018h         |

Figure 14-7627. MCASP\_PDOUT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| AFSR       | AHCLKR     | ACLKR      | AFSX       | AHCLKX     | ACLKX      | AMUTE      | RESERVED69 |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED69 | RESERVED69 | RESERVED69 | RESERVED69 | RESERVED69 | RESERVED69 | RESERVED69 | RESERVED69 |
| 14         | 14         | 14         | 14         | 14         | 14         | 14         | 14         |
| 13         | 13         | 13         | 13         | 13         | 13         | 13         | 13         |
| 15 12      | 11         | 10         | 9          | 8          | RESERVED69 | R 0h 6     | 5          |
| 4          | 4          | 4          | 4          | 4          | 4          | 4          | 4          |
| 3          | 3          | 3          | 3          | 3          | 3          | 3          | 3          |
| 2          | 2          | 2          | 2          | 2          | 2          | 2          | 2          |
| 7 1 R 0h   | 0          | RESERVED69 | 0h         | AXR R/W    |            |            |            |

## Table 14-15412. MCASP\_PDOUT Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                 |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------|
|    31 | AFSR    | R/W    | 0h      | Determines drive on AFSR output pin when the corresponding PFUNC[31] and PDIR[31] bits are set to 1. 0 Pin drives low. 1 Pin drives high.   |
|    30 | AHCLKR  | R/W    | 0h      | Determines drive on AHCLKR output pin when the corresponding PFUNC[30] and PDIR[30] bits are set to 1. 0 Pin drives low. 1 Pin drives high. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15412. MCASP\_PDOUT Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                 |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------|
| 29    | ACLKR      | R/W    | 0h      | Determines drive on ACLKR output pin when the corresponding PFUNC[29] and PDIR[29] bits are set to 1. 0 Pin drives low. 1 Pin drives high.  |
| 28    | AFSX       | R/W    | 0h      | Determines drive on AFSX output pin when the corresponding PFUNC[28] and PDIR[28] bits are set to 1. 0 Pin drives low. 1 Pin drives high.   |
| 27    | AHCLKX     | R/W    | 0h      | Determines drive on AHCLKX output pin when the corresponding PFUNC[27] and PDIR[27] bits are set to 1. 0 Pin drives low. 1 Pin drives high. |
| 26    | ACLKX      | R/W    | 0h      | Determines drive on ACLKX output pin when the corresponding PFUNC[26] and PDIR[26] bits are set to 1. 0 Pin drives low. 1 Pin drives high.  |
| 25    | AMUTE      | R/W    | 0h      | Determines drive on AMUTE output pin when the corresponding PFUNC[25] and PDIR[25] bits are set to 1. 0 Pin drives low. 1 Pin drives high.  |
| 24:4  | RESERVED69 | R      | 0h      |                                                                                                                                             |
| 3:0   | AXR        | R/W    | 0h      | Determines drive on AXR[n] output pin when the corresponding PFUNC[n] and PDIR[n] bits are set to 1. 0 Pin drives low. 1 Pin drives high.   |

## 14.8.1.1.2.6 MCASP\_PDIN Register

## 14.8.1.1.2.6.1 MCASP\_PDIN Register (Offset = 1Ch) [reset = 0h]

The pin data input register (PDIN) holds the I/O pin state of each of the McASP pins. PDIN allows the actual value of the pin to be read, regardless of the state of PFUNC and PDIR. The value after reset for registers 1 through 15 and 24 through 31 depends on how the pins are being driven. CAUTION: Writing a value other than 0 to reserved bits in this register may cause improper device operation.

## Return to Summary Table

Table 14-15413. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 001Ch         |
| MCASP1          | 02B1 001Ch         |
| MCASP2          | 02B2 001Ch         |

## Figure 14-7628. MCASP\_PDIN Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| AFSR       | AHCLKR     | ACLKR      | AFSX       | AHCLKX     | ACLKX      | AMUTE      | RESERVED70 |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED70 | RESERVED70 | RESERVED70 | RESERVED70 | RESERVED70 | RESERVED70 | RESERVED70 | RESERVED70 |
| 14         | 14         | 14         | 14         | 14         | 14         | 14         | 14         |
| 13         | 13         | 13         | 13         | 13         | 13         | 13         | 13         |
| 15 12      | 11         | 10         | 9          | 8          | RESERVED70 | R 0h 6     | 5          |
| 4          | 4          | 4          | 4          | 4          | 4          | 4          | 4          |
| 3          | 3          | 3          | 3          | 3          | 3          | 3          | 3          |
| 2          | 2          | 2          | 2          | 2          | 2          | 2          | 2          |
| 7 1 R 0h   | 0          | RESERVED70 | 0h         | AXR R/W    |            |            |            |

## Table 14-15414. MCASP\_PDIN Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                         |
|-------|---------|--------|---------|---------------------------------------------------------------------|
|    31 | AFSR    | R/W    | 0h      | Logic level on AFSR pin. 0 Pin is logic low. 1 Pin is logic high.   |
|    30 | AHCLKR  | R/W    | 0h      | Logic level on AHCLKR pin. 0 Pin is logic low. 1 Pin is logic high. |
|    29 | ACLKR   | R/W    | 0h      | Logic level on ACLKR pin. 0 Pin is logic low. 1 Pin is logic high.  |
|    28 | AFSX    | R/W    | 0h      | Logic level on AFSX pin. 0 Pin is logic low. 1 Pin is logic high.   |
|    27 | AHCLKX  | R/W    | 0h      | Logic level on AHCLKX pin. 0 Pin is logic low. 1 Pin is logic high. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Bit   | Field      | Type   | Reset   | Description                                                         |
|-------|------------|--------|---------|---------------------------------------------------------------------|
| 26    | ACLKX      | R/W    | 0h      | Logic level on ACLKX pin. 0 Pin is logic low. 1 Pin is logic high.  |
| 25    | AMUTE      | R/W    | 0h      | Logic level on AMUTE pin. 0 Pin is logic low. 1 Pin is logic high.  |
| 24:4  | RESERVED70 | R      | 0h      |                                                                     |
| 3:0   | AXR        | R/W    | 0h      | Logic level on AXR[n] pin. 0 Pin is logic low. 1 Pin is logic high. |

## Table 14-15414. MCASP\_PDIN Register Field Descriptions (continued)

## 14.8.1.1.2.7 MCASP\_PDCLR Register

## 14.8.1.1.2.7.1 MCASP\_PDCLR Register (Offset = 20h) [reset = 0h]

The pin data clear register (PDCLR) is an alias of the pin data output register (PDOUT) for writes only. Writing a 1 to the PDCLR bit clears the corresponding bit in PDOUT and, if PFUNC = 1 (GPIO function) and PDIR = 1 (output), drives a logic low on the pin. PDCLR is useful for a multitasking system because it allows you to clear to a logic low only the desired pin(s) within a system without affecting other I/O pins controlled by the same McASP. CAUTION: Writing a value other than 0 to reserved bits in this register may cause improper device operation.

## Return to Summary Table

## Table 14-15415. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0020h         |
| MCASP1          | 02B1 0020h         |
| MCASP2          | 02B2 0020h         |

## Figure 14-7629. MCASP\_PDCLR Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| AFSR       | AHCLKR     | ACLKR      | AFSX       | AHCLKX     | ACLKX      | AMUTE      | RESERVED71 |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED71 | RESERVED71 | RESERVED71 | RESERVED71 | RESERVED71 | RESERVED71 | RESERVED71 | RESERVED71 |
| 14         | 14         | 14         | 14         | 14         | 14         | 14         | 14         |
| 13         | 13         | 13         | 13         | 13         | 13         | 13         | 13         |
| 15 12      | 11         | 10         | 9          | 8          | RESERVED71 | R 0h 6     | 5          |
| 4          | 4          | 4          | 4          | 4          | 4          | 4          | 4          |
| 3          | 3          | 3          | 3          | 3          | 3          | 3          | 3          |
| 2          | 2          | 2          | 2          | 2          | 2          | 2          | 2          |
| 7 1 R 0h   | 0          | RESERVED71 | 0h         | AXR R/W    |            |            |            |

## Table 14-15416. MCASP\_PDCLR Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                           |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|    31 | AFSR    | R/W    | 0h      | Allows the corresponding AFSR bit in PDOUT to be cleared to a logic low without affecting other I/O pins controlled by the same port. 0 No effect. 1 PDOUT[31] bit is cleared to 0.   |
|    30 | AHCLKR  | R/W    | 0h      | Allows the corresponding AHCLKR bit in PDOUT to be cleared to a logic low without affecting other I/O pins controlled by the same port. 0 No effect. 1 PDOUT[30] bit is cleared to 0. |
|    29 | ACLKR   | R/W    | 0h      | Allows the corresponding ACLKR bit in PDOUT to be cleared to a logic low without affecting other I/O pins controlled by the same port. 0 No effect. 1 PDOUT[29] bit is cleared to 0.  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15416. MCASP\_PDCLR Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                           |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 28    | AFSX       | R/W    | 0h      | Allows the corresponding AFSX bit in PDOUT to be cleared to a logic low without affecting other I/O pins controlled by the same port. 0 No effect. 1 PDOUT[28] bit is cleared to 0.   |
| 27    | AHCLKX     | R/W    | 0h      | Allows the corresponding AHCLKX bit in PDOUT to be cleared to a logic low without affecting other I/O pins controlled by the same port. 0 No effect. 1 PDOUT[27] bit is cleared to 0. |
| 26    | ACLKX      | R/W    | 0h      | Allows the corresponding ACLKX bit in PDOUT to be cleared to a logic low without affecting other I/O pins controlled by the same port. 0 No effect. 1 PDOUT[26] bit is cleared to 0.  |
| 25    | AMUTE      | R/W    | 0h      | Allows the corresponding AMUTE bit in PDOUT to be cleared to a logic low without affecting other I/O pins controlled by the same port. 0 No effect. 1 PDOUT[25] bit is cleared to 0.  |
| 24:4  | RESERVED71 | R      | 0h      |                                                                                                                                                                                       |
| 3:0   | AXR        | R/W    | 0h      | Allows the corresponding AXR[n] bit in PDOUT to be cleared to a logic low without affecting other I/O pins controlled by the same port. 0 No effect. 1 PDOUT[n] bit is cleared to 0.  |

## 14.8.1.1.2.8 MCASP\_GBLCTL Register

## 14.8.1.1.2.8.1 MCASP\_GBLCTL Register (Offset = 44h) [reset = 0h]

The global control register (GBLCTL) provides initialization of the transmit and receive sections. The bit fields in GBLCTL are synchronized and latched by the corresponding clocks (ACLKX for bits 12-8 and ACLKR for bits 4-0). Before GBLCTL is programmed, you must ensure that serial clocks are running. If the corresponding external serial clocks, ACLKX and ACLKR, are not yet running, you should select the internal serial clock source in AHCLKXCTL, AHCLKRCTL, ACLKXCTL, and ACLKRCTL before GBLCTL is programmed. Also, after programming any bits in GBLCTL you should not proceed until you have read back from GBLCTL and verified that the bits are latched in GBLCTL.

Return to Summary Table

Table 14-15417. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0044h         |
| MCASP1          | 02B1 0044h         |
| MCASP2          | 02B2 0044h         |

Figure 14-7630. MCASP\_GBLCTL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED73 | RESERVED73 | RESERVED73 | RESERVED73 | RESERVED73 | RESERVED73 | RESERVED73 | RESERVED73 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED73 | RESERVED73 | RESERVED73 | RESERVED73 | RESERVED73 | RESERVED73 | RESERVED73 | RESERVED73 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
|            | RESERVED73 |            | XFRST      | XSMRST     | XSRCLR     | XHCLKRST   | XCLKRST    |
|            | R          |            | R/W        | R/W        | R/W        | R/W        | R/W        |
|            | 0h         |            | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
|            | RESERVED72 |            | RFRST      | RSMRST     | RSRCLR     | RHCLKRST   | RCLKRST    |
|            | R          |            | R/W        | R/W        | R/W        | R/W        | R/W        |
|            | 0h         |            | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15418. MCASP\_GBLCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                             |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:13 | RESERVED73 | R      | 0h      |                                                                                                                                                                                                                                                                         |
| 12    | XFRST      | R/W    | 0h      | Transmit frame sync generator reset enable bit. 0 Transmit frame sync generator is reset. 1 Transmit frame sync generator is active. When released from reset, the transmit frame sync generator begins counting serial clocks and generating frame sync as programmed. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15418. MCASP\_GBLCTL Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11    | XSMRST     | R/W    | 0h      | Transmit state machine reset enable bit. 0 Transmit state machine is held in reset. AXRn pin state: If PFUNC[n] = 0 and PDIR[n] = 1; then the serializer drives the AXRn pin to the state specified for inactive time slot (as determined by DISMOD bits in SRCTL). 1 Transmit state machine is released from reset. When released from reset, the transmit state machine immediately transfers data from XRBUF[n] to XRSR[n]. The transmit state machine sets the underrun flag (XUNDRN) in XSTAT, if XRBUF[n] have not been preloaded with data before reset is released. The transmit state machine also immediately begins detecting frame sync and is ready to transmit. Transmit TDM time slot begins at slot 0 after reset is released. |
| 10    | XSRCLR     | R/W    | 0h      | Transmit serializer clear enable bit. By clearing then setting this bit, the transmit buffer is flushed to an empty state [XDATA = 1]. If XSMRST = 1, XSRCLR = 1, XDATA = 1, and XBUF is not loaded with new data before the start of the next active time slot, an underrun will occur. 0 Transmit serializers are cleared.                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 9     | XHCLKRST   | R/W    | 0h      | Transmit high-frequency clock divider reset enable bit. 0 Transmit high-frequency clock divider is held in reset and passes through its input as divide-by-1. 1 Transmit high-frequency clock divider is running.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 8     | XCLKRST    | R/W    | 0h      | Transmit clock divider reset enable bit. 0 Transmit clock divider is held in reset. When the clock divider is in reset, it passes through a divide-by-1 of its input. 1 Transmit clock divider is running.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 7:5   | RESERVED72 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 4     | RFRST      | R/W    | 0h      | Receive frame sync generator reset enable bit. 0 Receive frame sync generator is reset. 1 Receive frame sync generator is active. When released from reset, the receive frame sync generator begins counting serial clocks and generating frame sync as programmed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| 3     | RSMRST     | R/W    | 0h      | Receive state machine reset enable bit. 0 Receive state machine is held in reset. 1 Receive state machine is released from reset. When released from reset, the receive state machine immediately begins detecting frame sync and is ready to receive. Receive TDM time slot begins at slot 0 after reset is released.                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 2     | RSRCLR     | R/W    | 0h      | Receive serializer clear enable bit. By clearing then setting this bit, the receive buffer is flushed. 0 Receive serializers are cleared. 1 Receive serializers are active.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

<!-- image -->

## Table 14-15418. MCASP\_GBLCTL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                            |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     1 | RHCLKRST | R/W    | 0h      | Receive high-frequency clock divider reset enable bit. 0 Receive high-frequency clock divider is held in reset and passes through its input as divide-by-1. 1 Receive high-frequency clock divider is running.         |
|     0 | RCLKRST  | R/W    | 0h      | Receive high-frequency clock divider reset enable bit. 0 Receive clock divider is held in reset. When the clock divider is in reset, it passes through a divide-by-1 of its input. 1 Receive clock divider is running. |

<!-- image -->

## 14.8.1.1.2.9 MCASP\_AMUTE Register

## 14.8.1.1.2.9.1 MCASP\_AMUTE Register (Offset = 48h) [reset = 0h]

The audio mute control register (AMUTE) controls the McASP audio mute (AMUTE) output pin. The value after reset for register 4 depends on how the pins are being driven.

Return to Summary Table

Table 14-15419. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0048h         |
| MCASP1          | 02B1 0048h         |
| MCASP2          | 02B2 0048h         |

## Figure 14-7631. MCASP\_AMUTE Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED74 | RESERVED74 | RESERVED74 | RESERVED74 | RESERVED74 | RESERVED74 | RESERVED74 | RESERVED74 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED74 | RESERVED74 | RESERVED74 | RESERVED74 | RESERVED74 | RESERVED74 | RESERVED74 | RESERVED74 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
|            | RESERVED74 |            | XDMAERR    | RDMAERR    | XCKFAIL    | RCKFAIL    | XSYNCERR   |
|            | R          |            | R/W        | R/W        | R/W        | R/W        | R/W        |
|            | 0h         |            | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RSYNCERR   | XUNDRN     | ROVRN      | INSTAT     | INEN       | INPOL      | MUTEN      | MUTEN      |
| R/W        | R/W        | R/W        | R          | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15420. MCASP\_AMUTE Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                   |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:13 | RESERVED74 | R      | 0h      |                                                                                                                                                                                                                                                                               |
| 12    | XDMAERR    | R/W    | 0h      | If transmit DMA error [XDMAERR], drive AMUTE active enable bit. 0 Drive is disabled. Detection of transmit DMA error is ignored by AMUTE. 1 Drive is enabled (active). Upon detection of transmit DMA error, AMUTE is active and is driven according to MUTEN bit.            |
| 11    | RDMAERR    | R/W    | 0h      | If receive DMA error [RDMAERR], drive AMUTE active enable bit. 0 Drive is disabled. Detection of receive DMA error is ignored by AMUTE. 1 Drive is enabled (active). Upon detection of receive DMA error, AMUTE is active and is driven according to MUTEN bit.               |
| 10    | XCKFAIL    | R/W    | 0h      | If transmit clock failure [XCKFAIL], drive AMUTE active enable bit. 0 Drive is disabled. Detection of transmit clock failure is ignored by AMUTE. 1 Drive is enabled (active). Upon detection of transmit clock failure, AMUTE is active and is driven according to MUTEN bit |

<!-- image -->

## Table 14-15420. MCASP\_AMUTE Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset                                                             | Description                                                                                                                                                                                                                                                                                                               |
|-------|----------|--------|-------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 9     | RCKFAIL  | R/W    | 0h                                                                | If receive clock failure [RCKFAIL], drive AMUTE active enable bit. 0 Drive is disabled. Detection of receive clock failure is ignored by AMUTE. 1 Drive is enabled (active). Upon detection of receive clock failure, AMUTE is active and is driven according to MUTEN bit.                                               |
| 8     | XSYNCERR | R/W    | 0h                                                                | If unexpected transmit frame sync error [XSYNCERR], drive AMUTE active enable bit. 0 Drive is disabled. Detection of unexpected transmit frame sync error is ignored by AMUTE. 1 Drive is enabled (active). Upon detection of unexpected transmit frame sync error, AMUTE is active and is driven according to MUTEN bit. |
| 7     | RSYNCERR | R/W    | 0h                                                                | If unexpected receive frame sync error [RSYNCERR], drive AMUTE active enable bit. 0 Drive is disabled. Detection of unexpected receive frame sync error is ignored by AMUTE. 1 Drive is enabled (active). Upon detection of unexpected receive frame sync error, AMUTE is active and is driven according to MUTEN bit.    |
| 6     | XUNDRN   | R/W    | 0h                                                                | If transmit underrun error [XUNDRN], drive AMUTE active enable bit. 0 Drive is disabled. Detection of transmit underrun error is ignored by AMUTE. 1 Drive is enabled (active). Upon detection of transmit underrun error, AMUTE is active and is driven according to MUTEN bit.                                          |
| 5     | ROVRN    | R/W    | 0h receiver overrun error [ROVRN], drive AMUTE active enable bit. | If                                                                                                                                                                                                                                                                                                                        |
| 4     | INSTAT   | R      | 0h                                                                | and is driven according to MUTEN bit. Determines drive on AXRn pin when PFUNC[n] and PDIR[n] bits are set to 1. 0 AMUTEIN pin is inactive. 1 AMUTEIN pin is active. Audio mute in error                                                                                                                                   |
| 3     | INEN     | R/W    | 0h                                                                | Drive AMUTE active when AMUTEIN error is active [INSTAT = 1]. 0 Drive is disabled. AMUTEIN is ignored by AMUTE. 1 Drive is enabled (active). INSTAT = 1 drives AMUTE active.                                                                                                                                              |
| 2     | INPOL    | R/W    | 0h                                                                | Audio mute in [AMUTEIN] polarity select bit. 0 Polarity is active high. A high on AMUTEIN sets INSTAT to 1. 1 Polarity is active low. A low on AM UTEIN sets INSTAT to 1.                                                                                                                                                 |
| 1:0   | MUTEN    | R/W    | 0h                                                                | AMUTE pin enable bit [unless overridden by GPIO registers]. 0 AMUTE pin is disabled, pin goes to tri- state condition. 1 AMUTE pin is driven high if error is detected. 2 AMUTE pin is driven low if error is detected. 3 Reserved                                                                                        |

<!-- image -->

## 14.8.1.1.2.10 MCASP\_DLBCTL Register

## 14.8.1.1.2.10.1 MCASP\_DLBCTL Register (Offset = 4Ch) [reset = 0h]

The digital loopback control register (DLBCTL) controls the internal loopback settings of the McASP in TDM mode.

Return to Summary Table

Table 14-15421. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 004Ch         |
| MCASP1          | 02B1 004Ch         |
| MCASP2          | 02B2 004Ch         |

## Figure 14-7632. MCASP\_DLBCTL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 | RESERVED75 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
|            | RESERVED75 | RESERVED75 |            | MODE       |            | ORD        | DLBEN      |
|            | R          | R          |            | R/W        |            | R/W        | R/W        |
|            | 0h         | 0h         |            | 0h         |            | 0h         | 0h         |

## Table 14-15422. MCASP\_DLBCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED75 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| 3:2   | MODE       | R/W    | 0h      | Loopback generator mode bits. Applies only when loopback mode is enabled [DLBEN = 1]. 0 Default and reserved on loopback mode (DLBEN = 1). When in non-loopback mode (DLBEN = 0), MODE should be left at default (00). When in loopback mode (DLBEN = 1), MODE = 00 is reserved and is not applicable. 1 Transmit clock and frame sync generators used by both transmit and receive sections. When in loopback mode (DLBEN = 1), MODE must be 01. 2 Reserved. 3 Reserved. |

<!-- image -->

## Table 14-15422. MCASP\_DLBCTL Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     1 | ORD     | R/W    | 0h      | Loopback order bit when loopback mode is enabled [DLBEN = 1]. 0 Odd serializers N + 1 transmit to even serializers N that receive. The corresponding serializers must be programmed properly. 1 Even serializers N transmit to odd serializers N + 1 that receive. The corresponding serializers must be programmed properly. |
|     0 | DLBEN   | R/W    | 0h      | Loopback mode enable bit. 0 Loopback mode is disabled. 1 Loopback mode is enabled.                                                                                                                                                                                                                                            |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.1.1.2.11 MCASP\_DITCTL Register

## 14.8.1.1.2.11.1 MCASP\_DITCTL Register (Offset = 50h) [reset = 0h]

The DIT mode control register (DITCTL) controls DIT operations of the McASP.

Return to Summary Table

## Table 14-15423. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0050h         |
| MCASP1          | 02B1 0050h         |
| MCASP2          | 02B2 0050h         |

## Figure 14-7633. MCASP\_DITCTL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 | RESERVED77 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
|            | RESERVED77 | RESERVED77 |            | VB         | VA         | RESERVED76 | DITEN      |
|            | R          | R          |            | R/W        | R/W        | R          | R/W        |
|            | 0h         | 0h         |            | 0h         | 0h         | 0h         | 0h         |

## Table 14-15424. MCASP\_DITCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                             |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED77 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                         |
| 3     | VB         | R/W    | 0h      | Valid bit for odd time slots [DIT right subframe]. 0 V bit is 0 during odd DIT subframes. 1 V bit is 1 during odd DIT subframes.                                                                                                                                                                                                                                        |
| 2     | VA         | R/W    | 0h      | Valid bit for even time slots [DIT left subframe]. 0 V bit is 0 during even DIT subframes. 1 V bit is 1 during even DIT subframes.                                                                                                                                                                                                                                      |
| 1     | RESERVED76 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                         |
| 0     | DITEN      | R/W    | 0h      | DIT mode enable bit. DITEN should only be changed while the XSMRST bit in GBLCTL is in reset [and for startup, XSRCLR also in reset]. However, it is not necessary to reset the XCLKRST or XHCLKRST bits in GBLCTL to change DITEN. 0 DIT mode is disabled. Transmitter operates in TDM or burst mode. 1 DIT mode is enabled. Transmitter operates in DIT encoded mode. |

## 14.8.1.1.2.12 MCASP\_RGBLCTL Register

## 14.8.1.1.2.12.1 MCASP\_RGBLCTL Register (Offset = 60h) [reset = 0h]

Alias of the global control register (GBLCTL). Writing to the receiver global control register (RGBLCTL) affects only the receive bits of GBLCTL (bits 4-0). Reads from RGBLCTL return the value of GBLCTL. RGBLCTL allows the receiver to be reset independently from the transmitter.

Return to Summary Table

Table 14-15425. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0060h         |
| MCASP1          | 02B1 0060h         |
| MCASP2          | 02B2 0060h         |

Figure 14-7634. MCASP\_RGBLCTL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED79 | RESERVED79 | RESERVED79 | RESERVED79 | RESERVED79 | RESERVED79 | RESERVED79 | RESERVED79 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED79 | RESERVED79 | RESERVED79 | RESERVED79 | RESERVED79 | RESERVED79 | RESERVED79 | RESERVED79 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
|            | RESERVED79 |            | XFRST      | XSMRST     | XSRCLR     | XHCLKRST   | XCLKRST    |
|            | R          |            | R          | R          | R          | R          | R          |
|            | 0h         |            | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
|            | RESERVED78 |            | RFRST      | RSMRST     | RSRCLR     | RHCLKRST   | RCLKRST    |
|            | R          |            | R/W        | R/W        | R/W        | R/W        | R/W        |
|            | 0h         |            | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15426. MCASP\_RGBLCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                            |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:13 | RESERVED79 | R      | 0h      |                                                                                                                                                                                        |
| 12    | XFRST      | R      | 0h      | Transmit frame sync generator reset enable bit. A read of this bit returns the XFRST bit value of GBLCTL. Writes have no effect.                                                       |
| 11    | XSMRST     | R      | 0h      | Transmit state machine reset enable bit. A read of this bit returns the XSMRST bit value of GBLCTL. Writes have no effect.                                                             |
| 10    | XSRCLR     | R      | 0h      | Transmit serializer clear enable bit. A read of this bit returns the XSRCLR bit value of GBLCTL. Writes have no effect.                                                                |
| 9     | XHCLKRST   | R      | 0h      | Transmit high-frequency clock divider reset enable bit. A read of this bit returns the XHCLKRST bit value of GBLCTL. Writes have no effect.                                            |
| 8     | XCLKRST    | R      | 0h      | Transmit clock divider reset enable bit. A read of this bit returns the XCLKRST bit value of GBLCTL. Writes have no effect.                                                            |
| 7:5   | RESERVED78 | R      | 0h      |                                                                                                                                                                                        |
| 4     | RFRST      | R/W    | 0h      | Receive frame sync generator reset enable bit. A write to this bit affects the RFRST bit of GBLCTL. 0 Receive frame sync generator is reset. 1 Receive frame sync generator is active. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15426. MCASP\_RGBLCTL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                            |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     3 | RSMRST   | R/W    | 0h      | Receive state machine reset enable bit. A write to this bit affects the RSMRST bit of GBLCTL. 0 Receive state machine is held in reset. 1 Receive state machine is released from reset.                                                                                |
|     2 | RSRCLR   | R/W    | 0h      | Receive serializer clear enable bit. A write to this bit affects the RSRCLR bit of GBLCTL. 0 Receive serializers are cleared. 1 Receive serializers are active.                                                                                                        |
|     1 | RHCLKRST | R/W    | 0h      | Receive high-frequency clock divider reset enable bit. A write to this bit affects the RHCLKRST bit of GBLCTL. 0 Receive high-frequency clock divider is held in reset and passes through its input as divide-by-1. 1 Receive high-frequency clock divider is running. |
|     0 | RCLKRST  | R/W    | 0h      | Receive clock divider reset enable bit. A write to this bit affects the RCLKRST bit of GBLCTL. 0 Receive clock divider is held in reset. 1 Receive clock divider is running.                                                                                           |

## 14.8.1.1.2.13 MCASP\_RMASK Register

## 14.8.1.1.2.13.1 MCASP\_RMASK Register (Offset = 64h) [reset = 0h]

The receive format unit bit mask register (RMASK) determines which bits of the received data are masked off and padded with a known value before being read by the CPU or DMA.

Return to Summary Table

Table 14-15427. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0064h         |
| MCASP1          | 02B1 0064h         |
| MCASP2          | 02B2 0064h         |

## Figure 14-7635. MCASP\_RMASK Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| RMASK | RMASK | RMASK | RMASK | RMASK | RMASK | RMASK | RMASK |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| RMASK | RMASK | RMASK | RMASK | RMASK | RMASK | RMASK | RMASK |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| RMASK | RMASK | RMASK | RMASK | RMASK | RMASK | RMASK | RMASK |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| RMASK | RMASK | RMASK | RMASK | RMASK | RMASK | RMASK | RMASK |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15428. MCASP\_RMASK Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                       |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | RMASK   | R/W    | 0h      | Receive data mask n enable bit. 0 Corresponding bit of receive data (after passing through reverse and rotate units) is masked out and then padded with the selected bit pad value (RPAD and RPBIT bits in RFMT). 1 Corresponding bit of receive data (after passing through reverse and rotate units) is returned to CPU or DMA. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.14 MCASP\_RFMT Register

## 14.8.1.1.2.14.1 MCASP\_RFMT Register (Offset = 68h) [reset = 0h]

The receive bit stream format register (RFMT) configures the receive data format.

Return to Summary Table

## Table 14-15429. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0068h         |
| MCASP1          | 02B1 0068h         |
| MCASP2          | 02B2 0068h         |

## Figure 14-7636. MCASP\_RFMT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED80 | RESERVED80 | RESERVED80 | RESERVED80 | RESERVED80 | RESERVED80 | RESERVED80 | RESERVED80 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED80 | RESERVED80 | RESERVED80 | RESERVED80 | RESERVED80 | RESERVED80 | RDATDLY    | RDATDLY    |
| R          | R          | R          | R          | R          | R          | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RRVRS      | RPAD       |            |            |            | RPBIT      |            |            |
| R/W        | R/W        |            |            |            | R/W        |            |            |
| 0h         | 0h         |            |            |            | 0h         |            |            |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
|            | RSSZ       |            |            | RBUSEL     |            | RROT       |            |
|            | R/W        |            |            | R/W        |            | R/W        |            |
|            | 0h         |            |            | 0h         |            | 0h         |            |

## Table 14-15430. MCASP\_RFMT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                             |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:18 | RESERVED80 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                         |
| 17:16 | RDATDLY    | R/W    | 0h      | Receive bit delay. 0 0-bit delay. The first receive data bit, AXRn, occurs in same ACLKR cycle as the receive frame sync (AFSR). 1 1-bit delay. The first receive data bit, AXRn, occurs one ACLKR cycle after the receive frame sync (AFSR). 2 2-bit delay. The first receive data bit, AXRn, occurs two ACLKR cycles after the receive frame sync (AFSR). 3 Reserved. |
| 15    | RRVRS      | R/W    | 0h      | Receive serial bitstream order. 0 Bitstream is LSB first. No bit reversal is performed in receive format bit reverse unit. 1 Bitstream is MSB first. Bit reversal is performed in receive format bit reverse unit.                                                                                                                                                      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15430. MCASP\_RFMT Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 14:13 | RPAD    | R/W    | 0h      | Pad value for extra bits in slot not belonging to the word. This field only applies to bits when RMASK[n] = 0. 0 Pad extra bits with 0. 1 Pad extra bits with 1. 2 Pad extra bits with one of the bits from the word as specified by RPBIT bits. 3 Reserved.                                                                                            |
| 12:8  | RPBIT   | R/W    | 0h      | RPBIT value determines which bit [as read by the CPU or DMA from RBUF[n]] is used to pad the extra bits. This field only applies when RPAD = 2h. 0 Pad with bit 0 value. 1 Pad with bit 1 to bit 31 value from 1h to 1Fh.                                                                                                                               |
| 7:4   | RSSZ    | R/W    | 0h      | Receive slot size. 0 Reserved. 1 Reserved. 2 Reserved. 3 Slot size is 8 bits. 4 Reserved 5 Slot size is 12 bits. 6 Reserved 7 Slot size is 16 bits. 8 Reserved 9 Slot size is 20 bits. 10 Reserved 11 Slot size is 24 bits 12 Reserved 13 Slot size is 28 bits. 14 Reserved                                                                             |
| 3     | RBUSEL  | R/W    | 0h      | Selects whether reads from serializer buffer XRBUF[n] originate from the configuration bus [CFG] or the data [DAT] port. 0 Reads from XRBUF[n] originate on data port. Reads from XRBUF[n] on configuration bus are ignored. 1 Reads from XRBUF[n] originate on                                                                                         |
| 2:0   | RROT    | R/W    | 0h      | Right-rotation value for receive rotate right format unit. 0 Rotate right by 0 (no rotation). 1 Rotate right by 4 bit positions. 2 Rotate right by 8 bit positions. 3 Rotate right by 12 bit positions. 4 Rotate right by 16 bit positions. 5 Rotate right by 20 bit positions. 6 Rotate right by 24 bit positions. 7 Rotate right by 28 bit positions. |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.1.1.2.15 MCASP\_AFSRCTL Register

## 14.8.1.1.2.15.1 MCASP\_AFSRCTL Register (Offset = 6Ch) [reset = 0h]

The receive frame sync control register (AFSRCTL) configures the receive frame sync (AFSR).

Return to Summary Table

## Table 14-15431. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 006Ch         |
| MCASP1          | 02B1 006Ch         |
| MCASP2          | 02B2 006Ch         |

## Figure 14-7637. MCASP\_AFSRCTL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED83 | RESERVED83 | RESERVED83 | RESERVED83 | RESERVED83 | RESERVED83 | RESERVED83 | RESERVED83 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED83 | RESERVED83 | RESERVED83 | RESERVED83 | RESERVED83 | RESERVED83 | RESERVED83 | RESERVED83 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RMOD       | RMOD       | RMOD       | RMOD       | RMOD       | RMOD       | RMOD       | RMOD       |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RMOD       | RESERVED82 | RESERVED82 | FRWID      | RESERVED81 | RESERVED81 | FSRM       | FSRP       |
| R/W        | R          | R          | R/W        | R          | R          | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15432. MCASP\_AFSRCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                          |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED83 | R      | 0h      |                                                                                                                                                                                                                                                                                                                      |
| 15:7  | RMOD       | R/W    | 0h      | Receive frame sync mode select bits. 1FFh = Reserved from 181h to 1FFh. 0 Burst mode. 1 Reserved. 2 2-slot TDM (I2S mode) to 32-slot TDM from 2h to 20h. 33 Reserved from 21h to 17Fh. 384 384-slot TDM (external DIR IC inputting 384-slot DIR frames to McASP over I2S interface). 385 Reserved from 181h to 1FFh. |
| 6:5   | RESERVED82 | R      | 0h      |                                                                                                                                                                                                                                                                                                                      |
| 4     | FRWID      | R/W    | 0h      | Receive frame sync width select bit indicates the width of the receive frame sync [AFSR] during its active period. 0 Single bit. 1 Single word.                                                                                                                                                                      |
| 3:2   | RESERVED81 | R      | 0h      |                                                                                                                                                                                                                                                                                                                      |

<!-- image -->

## Table 14-15432. MCASP\_AFSRCTL Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     1 | FSRM    | R/W    | 0h      | Receive frame sync generation select bit. 0 Externally-generated receive frame sync. 1 Internally-generated receive frame sync.                                                                            |
|     0 | FSRP    | R/W    | 0h      | Receive frame sync polarity select bit. 0 A rising edge on receive frame sync (AFSR) indicates the beginning of a frame. 1 A falling edge on receive frame sync (AFSR) indicates the beginning of a frame. |

<!-- image -->

## 14.8.1.1.2.16 MCASP\_ACLKRCTL Register

## 14.8.1.1.2.16.1 MCASP\_ACLKRCTL Register (Offset = 70h) [reset = 20h]

The receive clock control register (ACLKRCTL) configures the receive bit clock (ACLKR) and the receive clock generator.

Return to Summary Table

Table 14-15433. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0070h         |
| MCASP1          | 02B1 0070h         |
| MCASP2          | 02B2 0070h         |

## Figure 14-7638. MCASP\_ACLKRCTL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED86 | RESERVED86 | RESERVED86 | RESERVED86 | RESERVED86 | RESERVED86 | RESERVED86 | RESERVED86 |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
|            | RESERVED86 |            | BUSY       | DIVBUSY    | ADJBUSY    | CLKRADJ    | CLKRADJ    |
|            | R/W        |            | R/W        | R/W        | R/W        | W          | W          |
|            | 0h         |            | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED85 | RESERVED85 | RESERVED85 | RESERVED85 | RESERVED85 | RESERVED85 | RESERVED85 | RESERVED85 |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| CLKRP      | RESERVED84 | CLKRM      |            |            | CLKRDIV    |            |            |
| R/W        | R          | R/W        |            |            | R/W        |            |            |
| 0h         | 0h         | 1h         |            |            | 0h         |            |            |

## Table 14-15434. MCASP\_ACLKRCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:21 | RESERVED86 | R/W    | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 20    | BUSY       | R/W    | 0h      | Status: logical OR of DIVBUSY, ADJBUSY                                                                                                                                                                                                                                                                                                                                                                                                |
| 19    | DIVBUSY    | R/W    | 0h      | Status: divide ratio change in progress                                                                                                                                                                                                                                                                                                                                                                                               |
| 18    | ADJBUSY    | R/W    | 0h      | Status: one-shot adjustment in progress                                                                                                                                                                                                                                                                                                                                                                                               |
| 17:16 | CLKRADJ    | W      | 0h      | CLKRDIV one-shot adjustment                                                                                                                                                                                                                                                                                                                                                                                                           |
| 15:8  | RESERVED85 | R/W    | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 7     | CLKRP      | R/W    | 0h      | Receive bitstream clock polarity select bit. 0 Falling edge. Receiver samples data on the falling edge of the serial clock, so the external transmitter driving this receiver must shift data out on the rising edge of the serial clock. 1 Rising edge. Receiver samples data on the rising edge of the serial clock, so the external transmitter driving this receiver must shift data out on the falling edge of the serial clock. |
| 6     | RESERVED84 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                                       |

<!-- image -->

## Table 14-15434. MCASP\_ACLKRCTL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                               |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5     | CLKRM   | R/W    | 1h      | Receive bit clock source bit. Note that this bit does not have any effect, if ACLKXCTL.ASYNC = 0. 0 External receive clock source from ACLKR pin. 1 Internal receive clock source from output of programmable bit clock divider.          |
| 4:0   | CLKRDIV | R/W    | 0h      | Receive bit clock divide ratio bits determine the divide-down ratio from AHCLKR to ACLKR. Note that this bit does not have any effect, if ACLKXCTL.ASYNC = 0. 0 Divide-by-1. 1 Divide-by-2. 2 Divide-by-3 to divide-by-32 from 2h to 1Fh. |

<!-- image -->

## 14.8.1.1.2.17 MCASP\_AHCLKRCTL Register

## 14.8.1.1.2.17.1 MCASP\_AHCLKRCTL Register (Offset = 74h) [reset = 8000h]

The receive high-frequency clock control register (AHCLKRCTL) configures the receive high-frequency controller clock (AHCLKR) and the receive clock generator.

Return to Summary Table

## Table 14-15435. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0074h         |
| MCASP1          | 02B1 0074h         |
| MCASP2          | 02B2 0074h         |

## Figure 14-7639. MCASP\_AHCLKRCTL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED88 | RESERVED88 | RESERVED88 | RESERVED88 | RESERVED88 | RESERVED88 | RESERVED88 | RESERVED88 |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
|            | RESERVED88 |            | BUSY       | DIVBUSY    | ADJBUSY    | HCLKRADJ   | HCLKRADJ   |
|            | R/W        |            | R/W        | R/W        | R/W        | W          | W          |
|            | 0h         |            | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| HCLKRM     | HCLKRP     |            | RESERVED87 | RESERVED87 | HCLKRDIV   | HCLKRDIV   |            |
| R/W        | R/W        |            | R          | R          | R/W        | R/W        |            |
| 1h         | 0h         |            | 0h         | 0h         | 0h         | 0h         |            |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| HCLKRDIV   | HCLKRDIV   | HCLKRDIV   | HCLKRDIV   | HCLKRDIV   | HCLKRDIV   | HCLKRDIV   | HCLKRDIV   |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15436. MCASP\_AHCLKRCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                             |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:21 | RESERVED88 | R/W    | 0h      |                                                                                                                                                                                                         |
| 20    | BUSY       | R/W    | 0h      | Status: logical OR of DIVBUSY, ADJBUSY                                                                                                                                                                  |
| 19    | DIVBUSY    | R/W    | 0h      | Status: divide ratio change in progress?                                                                                                                                                                |
| 18    | ADJBUSY    | R/W    | 0h      | Status: one-shot adjustment in progress?                                                                                                                                                                |
| 17:16 | HCLKRADJ   | W      | 0h      | HCLKRDIV one-shot adjustment                                                                                                                                                                            |
| 15    | HCLKRM     | R/W    | 1h      | Receive high-frequency clock source bit. 0 External receive high-frequency clock source from AHCLKR pin. 1 Internal receive high-frequency clock source from output of programmable high clock divider. |

<!-- image -->

## Table 14-15436. MCASP\_AHCLKRCTL Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 14    | HCLKRP     | R/W    | 0h      | Receive bitstream high-frequency clock polarity select bit. 0 AHCLKR is not inverted before programmable bit clock divider. In the special case where the receive bit clock (ACLKR) is internally generated and the programmable bit clock divider is set to divide-by-1 (CLKRDIV = 0 in ACLKRCTL), AHCLKR is directly passed through to the ACLKR pin. 1 AHCLKR is inverted before programmable bit clock divider. In the special case where the receive bit clock (ACLKR) is internally generated and the programmable bit clock divider is set to divide-by-1 (CLKRDIV = 0 in ACLKRCTL), AHCLKR is directly passed through to the ACLKR pin. |
| 13:12 | RESERVED87 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 11:0  | HCLKRDIV   | R/W    | 0h      | Receive high-frequency clock divide ratio bits determine the divide- down ratio from AUXCLK to AHCLKR. 0 Divide-by-1. 1 Divide-by-2. 2 Divide-by-3 to divide-by-4096 from 2h to FFFh.                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

<!-- image -->

## 14.8.1.1.2.18 MCASP\_RTDM Register

## 14.8.1.1.2.18.1 MCASP\_RTDM Register (Offset = 78h) [reset = 0h]

The receive TDM time slot register (RTDM) specifies which TDM time slot the receiver is active.

Return to Summary Table

## Table 14-15437. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0078h         |
| MCASP1          | 02B1 0078h         |
| MCASP2          | 02B2 0078h         |

## Figure 14-7640. MCASP\_RTDM Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS | RTDMS |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15438. MCASP\_RTDM Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                               |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | RTDMS   | R/W    | 0h      | Receiver mode during TDM time slot n. 0 Receive TDM time slot n is inactive. The receive serializer does not shift in data during this slot. 1 Receive TDM time slot n is active. The receive serializer shifts in data during this slot. |

## 14.8.1.1.2.19 MCASP\_RINTCTL Register

## 14.8.1.1.2.19.1 MCASP\_RINTCTL Register (Offset = 7Ch) [reset = 0h]

The receiver interrupt control register (RINTCTL) controls generation of the McASP receive interrupt (RINT). When the register bit(s) is set to 1, the occurrence of the enabled McASP condition(s) generates RINT. See the RSTAT register for a description of the interrupt conditions.

Return to Summary Table

Table 14-15439. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 007Ch         |
| MCASP1          | 02B1 007Ch         |
| MCASP2          | 02B2 007Ch         |

## Figure 14-7641. MCASP\_RINTCTL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 | RESERVED90 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RSTAFRM    | RESERVED89 | RDATA      | RLAST      | RDMAERR    | RCKFAIL    | RSYNCERR   | ROVRN      |
| R/W        | R          | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15440. MCASP\_RINTCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                         |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED90 | R      | 0h      |                                                                                                                                                                                                                                                                     |
| 7     | RSTAFRM    | R/W    | 0h      | Receive start of frame interrupt enable bit. 0 Interrupt is disabled. A receive start of frame interrupt does not generate a McASP receive interrupt (RINT). 1 Interrupt is enabled. A receive start of frame interrupt generates a McASP receive interrupt (RINT). |
| 6     | RESERVED89 | R      | 0h      |                                                                                                                                                                                                                                                                     |
| 5     | RDATA      | R/W    | 0h      | Receive data ready interrupt enable bit. 0 Interrupt is disabled. A receive data ready interrupt does not generate a McASP receive interrupt (RINT). 1 Interrupt is enabled. A receive data ready interrupt generates a McASP receive interrupt (RINT).             |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15440. MCASP\_RINTCTL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     4 | RLAST    | R/W    | 0h      | Receive last slot interrupt enable bit. 0 Interrupt is disabled. A receive last slot interrupt does not generate a McASP receive interrupt (RINT). 1 Interrupt is enabled. A receive last slot interrupt generates a McASP receive interrupt (RINT).                                       |
|     3 | RDMAERR  | R/W    | 0h      | Receive DMA error interrupt enable bit. 0 Interrupt is disabled. A receive DMA error interrupt does not generate a McASP receive interrupt (RINT). 1 Interrupt is enabled. A receive DMA error interrupt generates a McASP receive interrupt (RINT).                                       |
|     2 | RCKFAIL  | R/W    | 0h      | Receive clock failure interrupt enable bit. 0 Interrupt is disabled. A receive clock failure interrupt does not generate a McASP receive interrupt (RINT). 1 Interrupt is enabled. A receive clock failure interrupt generates a McASP receive interrupt (RINT).                           |
|     1 | RSYNCERR | R/W    | 0h      | Unexpected receive frame sync interrupt enable bit. 0 Interrupt is disabled. An unexpected receive frame sync interrupt does not generate a McASP receive interrupt (RINT). 1 Interrupt is enabled. An unexpected receive frame sync interrupt generates a McASP receive interrupt (RINT). |
|     0 | ROVRN    | R/W    | 0h      | Receiver overrun interrupt enable bit. 0 Interrupt is disabled. A receiver overrun interrupt does not generate a McASP receive interrupt (RINT). 1 Interrupt is enabled. A receiver overrun interrupt generates a McASP receive interrupt (RINT).                                          |

## 14.8.1.1.2.20 MCASP\_RSTAT Register

## 14.8.1.1.2.20.1 MCASP\_RSTAT Register (Offset = 80h) [reset = 0h]

The receiver status register (RSTAT) provides the receiver status and receive TDM time slot number. If the McASP logic attempts to set an interrupt flag in the same cycle that the CPU writes to the flag to clear it, the McASP logic has priority and the flag remains set. This also causes a new interrupt request to be generated.

## Return to Summary Table

Table 14-15441. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0080h         |
| MCASP1          | 02B1 0080h         |
| MCASP2          | 02B2 0080h         |

## Figure 14-7642. MCASP\_RSTAT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RESERVED91 | RERR       |
| R          | R          | R          | R          | R          | R          | R          | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RDMAERR    | RSTAFRM    | RDATA      | RLAST      | RTDMSLOT   | RCKFAIL    | RSYNCERR   | ROVRN      |
| R/W1TC     | R/W1TC     | R/W1TC     | R/W1TC     | R          | R/W1TC     | R/W1TC     | R/W1TC     |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15442. MCASP\_RSTAT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:9  | RESERVED91 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                               |
| 8     | RERR       | R/W    | 0h      | RERR bit always returns a logic-OR of: ROVRN OR RSYNCERR OR RCKFAIL OR RDMAERR. Allows a single bit to be checked to determine if a receiver error interrupt has occurred. 0 No errors have occurred. 1 An error has occurred.                                                                                                                                                                                |
| 7     | RDMAERR    | R/W1TC | 0h      | Receive DMA error flag. RDMAERR is set when the CPU or DMA reads more serializers through the data port in a given time slot than were programmed as receivers. Causes a receive interrupt [RINT], if this bit is set and RDMAERR in RINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 to this bit has no effect. 0 Receive DMA error did not occur. 1 Receive DMA error did occur. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15442. MCASP\_RSTAT Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     6 | RSTAFRM  | R/W1TC | 0h      | Receive start of frame flag. Causes a receive interrupt [RINT], if this bit is set and RSTAFRM in RINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 to this bit has no effect. 0 No new receive frame sync (AFSR) is detected. 1 A new receive frame sync (AFSR) is detected.                                                                                                                          |
|     5 | RDATA    | R/W1TC | 0h      | Receive data ready flag. Causes a receive interrupt [RINT], if this bit is set and RDATA in RINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 to this bit has no effect. 0 No new data in RBUF. 1 Data is transferred from XRSR to RBUF and ready to be serviced by the CPU or DMA. When RDATA is set, it always causes a DMA                                                                          |
|     4 | RLAST    | R/W1TC | 0h      | Receive last slot flag. RLAST is set along with RDATA, if the current slot is the last slot in a frame. Causes a receive interrupt [RINT], if this bit is set and RLAST in RINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 to this bit has no effect. 0 Current slot is not the last slot in a frame. 1 Current slot is the last slot in a frame. RDATA is also set.                                 |
|     3 | RTDMSLOT | R      | 0h      | Returns the LSB of RSLOT. Allows a single read of RSTAT to determine whether the current TDM time slot is even or odd. 0 Current TDM time slot is odd. 1 Current TDM time slot is even.                                                                                                                                                                                                                                          |
|     2 | RCKFAIL  | R/W1TC | 0h      | Receive clock failure flag. RCKFAIL is set when the receive clock failure detection circuit reports an error. Causes a receive interrupt [RINT], if this bit is set and RCKFAIL in RINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 to this bit has no effect. 0 Receive clock failure did not occur. 1 Receive clock failure did occur.                                                              |
|     1 | RSYNCERR | R/W1TC | 0h      | Unexpected receive frame sync flag. RSYNCERR is set when a new receive frame sync [AFSR] occurs before it is expected. Causes a receive interrupt [RINT], if this bit is set and RSYNCERR in RINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 to this bit has no effect. 0 Unexpected receive frame sync did not occur. 1 Unexpected receive frame sync did occur.                                    |
|     0 | ROVRN    | R/W1TC | 0h      | Receiver overrun flag. ROVRN is set when the receive serializer is instructed to transfer data from XRSR to RBUF, but the former data in RBUF has not yet been read by the CPU or DMA. Causes a receive interrupt [RINT], if this bit is set and ROVRN in RINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 to this bit has no effect. 0 Receiver overrun did not occur. 1 Receiver overrun did occur. |

## 14.8.1.1.2.21 MCASP\_RSLOT Register

## 14.8.1.1.2.21.1 MCASP\_RSLOT Register (Offset = 84h) [reset = 0h]

The current receive TDM time slot register (RSLOT) indicates the current time slot for the receive data frame.

Return to Summary Table

## Table 14-15443. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0084h         |
| MCASP1          | 02B1 0084h         |
| MCASP2          | 02B2 0084h         |

## Figure 14-7643. MCASP\_RSLOT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RESERVED92 | RSLOTCNT   |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RSLOTCNT   | RSLOTCNT   | RSLOTCNT   | RSLOTCNT   | RSLOTCNT   | RSLOTCNT   | RSLOTCNT   | RSLOTCNT   |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15444. MCASP\_RSLOT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                 |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:9  | RESERVED92 | R      | 0h      |                                                                                                                                                                                                                                             |
| 8:0   | RSLOTCNT   | R      | 0h      | 0-17Fh = Current receive time slot count. Legal values: 0 to 383 [17Fh]. TDM function is not supported for > 32 time slots. However, TDM time slot counter may count to 383 when used to receive a DIR block [transferred over TDM format]. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.22 MCASP\_RCLKCHK Register

## 14.8.1.1.2.22.1 MCASP\_RCLKCHK Register (Offset = 88h) [reset = 0h]

The receive clock check control register (RCLKCHK) configures the receive clock failure detection circuit.

Return to Summary Table

## Table 14-15445. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0088h         |
| MCASP1          | 02B1 0088h         |
| MCASP2          | 02B2 0088h         |

## Figure 14-7644. MCASP\_RCLKCHK Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RCNT       | RCNT       | RCNT       | RCNT       | RCNT       | RCNT       | RCNT       | RCNT       |
| 22         | 22         | 22         | 22         | 22         | 22         | 22         | 22         |
| 21         | 21         | 21         | 21         | 21         | 21         | 21         | 21         |
| 23 20 15   | 19         | 18         | 17         | 16         | RMAX       | R/W 0h 14  | 13         |
| 12         | 12         | 12         | 12         | 12         | 12         | 12         | 12         |
| 11         | 11         | 11         | 11         | 11         | 11         | 11         | 11         |
| 10         | 10         | 10         | 10         | 10         | 10         | 10         | 10         |
| 9 7        | 8          | RMIN       | 6          | 5          | 4          | R/W 0h 3   | 2          |
| 1          | 1          | 1          | 1          | 1          | 1          | 1          | 1          |
| 0          | 0          | 0          | 0          | 0          | 0          | 0          | 0          |
| RESERVED93 | RESERVED93 | RESERVED93 | RESERVED93 | RESERVED93 | RESERVED93 | RESERVED93 | RESERVED93 |
| RPS R      |            | 0h         | 0h         | R/W        |            |            |            |

## Table 14-15446. MCASP\_RCLKCHK Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                       |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RCNT       | R      | 0h      | Receive clock count value [from previous measurement]. The clock circuit continually counts the number of system clocks for every 32 receive high-frequency controller clock [AHCLKR] signals, and stores the count in RCNT until the next measurement is taken.                                                                                                                  |
| 23:16 | RMAX       | R/W    | 0h      | Receive clock maximum boundary. This 8 bit unsigned value sets the maximum allowed boundary for the clock check counter after 32 receive high-frequency controller clock [AHCLKR] signals have been received. If the current counter value is greater than RMAX after counting 32 AHCLKR signals, RCKFAIL in RSTAT is set. The comparison is performed using unsigned arithmetic. |
| 15:8  | RMIN       | R/W    | 0h      | Receive clock minimum boundary. This 8 bit unsigned value sets the minimum allowed boundary for the clock check counter after 32 receive high-frequency controller clock [AHCLKR] signals have been received. If RCNT is less than RMIN after counting 32 AHCLKR signals, RCKFAIL in RSTAT is set. The comparison is performed using unsigned arithmetic.                         |
| 7:4   | RESERVED93 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                   |

<!-- image -->

## Table 14-15446. MCASP\_RCLKCHK Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3:0   | RPS     | R/W    | 0h      | Receive clock check prescaler value. 0 McASP system clock divided by 1. 1 McASP system clock divided by 2. 2 McASP system clock divided by 4. 3 McASP system clock divided by 8. 4 McASP system clock divided by 16. 5 McASP system clock divided by 32. 6 McASP system clock divided by 64. 7 McASP system clock divided by 128. 8 McASP system clock divided by 256. 9 Reserved from 9h to Fh. |

<!-- image -->

## 14.8.1.1.2.23 MCASP\_PIDTCTL Register

## 14.8.1.1.2.23.1 MCASP\_PIDTCTL Register (Offset = 8Ch) [reset = 0h]

The receiver DMA event control register (PIDTCTL) contains a disable bit for the receiver DMA event. Note for device-specific registers: Accessing PIDTCTL not implemented on a specific device may cause improper operation.

Return to Summary Table

## Table 14-15447. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 008Ch         |
| MCASP1          | 02B1 008Ch         |
| MCASP2          | 02B2 008Ch         |

## Figure 14-7645. MCASP\_PIDTCTL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RESERVED94 | RDATDMA    |
| R          | R          | R          | R          | R          | R          | R          | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15448. MCASP\_PIDTCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                         |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED94 | R      | 0h      |                                                                                                                                                     |
| 0     | RDATDMA    | R/W    | 0h      | Receive data DMA request enable bit. If Writing to this bit, always write the default value of 0. 0 Receive data DMA request is enabled. 1 Reserved |

## 14.8.1.1.2.24 MCASP\_XGBLCTL Register

## 14.8.1.1.2.24.1 MCASP\_XGBLCTL Register (Offset = A0h) [reset = 0h]

Alias of the global control register (GBLCTL). Writing to the transmitter global control register (XGBLCTL) affects only the transmit bits of GBLCTL (bits 12-8). Reads from XGBLCTL return the value of GBLCTL. XGBLCTL allows the transmitter to be reset independently from the receiver. See the GBLCTL register for a detailed description of GBLCTL.

## Return to Summary Table

Table 14-15449. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00A0h         |
| MCASP1          | 02B1 00A0h         |
| MCASP2          | 02B2 00A0h         |

## Figure 14-7646. MCASP\_XGBLCTL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED96 | RESERVED96 | RESERVED96 | RESERVED96 | RESERVED96 | RESERVED96 | RESERVED96 | RESERVED96 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED96 | RESERVED96 | RESERVED96 | RESERVED96 | RESERVED96 | RESERVED96 | RESERVED96 | RESERVED96 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
|            | RESERVED96 |            | XFRST      | XSMRST     | XSRCLR     | XHCLKRST   | XCLKRST    |
|            | R          |            | R/W        | R/W        | R/W        | R/W        | R/W        |
|            | 0h         |            | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
|            | RESERVED95 |            | RFRST      | RSMRST     | RSRCLR     | RHCLKRST   | RCLKRST    |
|            | R          |            | R          | R          | R          | R          | R          |
|            | 0h         |            | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-15450. MCASP\_XGBLCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:13 | RESERVED96 | R      | 0h      |                                                                                                                                                                                            |
| 12    | XFRST      | R/W    | 0h      | Transmit frame sync generator reset enable bit. A write to this bit affects the XFRST bit of GBLCTL. 0 Transmit frame sync generator is reset. 1 Transmit frame sync generator is active.  |
| 11    | XSMRST     | R/W    | 0h      | Transmit state machine reset enable bit. A write to this bit affects the XSMRST bit of GBLCTL. 0 Transmit state machine is held in reset. 1 Transmit state machine is released from reset. |
| 10    | XSRCLR     | R/W    | 0h      | Transmit serializer clear enable bit. A write to this bit affects the XSRCLR bit of GBLCTL. 0 Transmit serializers are cleared. 1 Transmit serializers are active.                         |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15450. MCASP\_XGBLCTL Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                   |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 9     | XHCLKRST   | R/W    | 0h      | Transmit high-frequency clock divider reset enable bit. A write to this bit affects the XHCLKRST bit of GBLCTL. 0 Transmit high-frequency clock divider is held in reset. 1 Transmit high-frequency clock divider is running. |
| 8     | XCLKRST    | R/W    | 0h      | Transmit clock divider reset enable bit. A write to this bit affects the XCLKRST bit of GBLCTL. 0 Transmit clock divider is held in reset. 1 Transmit clock divider is running.                                               |
| 7:5   | RESERVED95 | R      | 0h      |                                                                                                                                                                                                                               |
| 4     | RFRST      | R      | 0h      | Receive frame sync generator reset enable bit. A read of this bit returns the RFRST bit value of GBLCTL. Writes have no effect.                                                                                               |
| 3     | RSMRST     | R      | 0h      | Receive state machine reset enable bit. A read of this bit returns the RSMRST bit value of GBLCTL. Writes have no effect.                                                                                                     |
| 2     | RSRCLR     | R      | 0h      | Receive serializer clear enable bit. A read of this bit returns the RSRSCLR bit value of GBLCTL. Writes have no effect.                                                                                                       |
| 1     | RHCLKRST   | R      | 0h      | Receive high-frequency clock divider reset enable bit. A read of this bit returns the RHCLKRST bit value of GBLCTL. Writes have no effect.                                                                                    |
| 0     | RCLKRST    | R      | 0h      | Receive clock divider reset enable bit. A read of this bit returns the RCLKRST bit value of GBLCTL. Writes have no effect.                                                                                                    |

## 14.8.1.1.2.25 MCASP\_XMASK Register

## 14.8.1.1.2.25.1 MCASP\_XMASK Register (Offset = A4h) [reset = 0h]

The transmit format unit bit mask register (XMASK) determines which bits of the transmitted data are masked off and padded with a known value before being shifted out the McASP.

Return to Summary Table

Table 14-15451. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00A4h         |
| MCASP1          | 02B1 00A4h         |
| MCASP2          | 02B2 00A4h         |

## Figure 14-7647. MCASP\_XMASK Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| XMASK | XMASK | XMASK | XMASK | XMASK | XMASK | XMASK | XMASK |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| XMASK | XMASK | XMASK | XMASK | XMASK | XMASK | XMASK | XMASK |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| XMASK | XMASK | XMASK | XMASK | XMASK | XMASK | XMASK | XMASK |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| XMASK | XMASK | XMASK | XMASK | XMASK | XMASK | XMASK | XMASK |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15452. MCASP\_XMASK Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | XMASK   | R/W    | 0h      | Transmit data mask n enable bit. 0 Corresponding bit of transmit data (before passing through reverse and rotate units) is masked out and then padded with the selected bit pad value (XPAD and XPBIT bits in XFMT), which is transmitted out the McASP in place of the original bit. 1 Corresponding bit of transmit data (before passing through reverse and rotate units) is transmitted out the McASP. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.26 MCASP\_XFMT Register

## 14.8.1.1.2.26.1 MCASP\_XFMT Register (Offset = A8h) [reset = 0h]

The transmit bit stream format register (XFMT) configures the transmit data format.

Return to Summary Table

## Table 14-15453. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00A8h         |
| MCASP1          | 02B1 00A8h         |
| MCASP2          | 02B2 00A8h         |

## Figure 14-7648. MCASP\_XFMT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED97 | RESERVED97 | RESERVED97 | RESERVED97 | RESERVED97 | RESERVED97 | RESERVED97 | RESERVED97 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED97 | RESERVED97 | RESERVED97 | RESERVED97 | RESERVED97 | RESERVED97 | XDATDLY    | XDATDLY    |
| R          | R          | R          | R          | R          | R          | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| XRVRS      | XPAD       |            |            |            | XPBIT      |            |            |
| R/W        | R/W        |            |            |            | R/W        |            |            |
| 0h         | 0h         |            |            |            | 0h         |            |            |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
|            | XSSZ       |            |            | XBUSEL     |            | XROT       |            |
|            | R/W        |            |            | R/W        |            | R/W        |            |
|            | 0h         |            |            | 0h         |            | 0h         |            |

## Table 14-15454. MCASP\_XFMT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                         |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:18 | RESERVED97 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                     |
| 17:16 | XDATDLY    | R/W    | 0h      | Transmit sync bit delay. 0 0-bit delay. The first transmit data bit, AXRn, occurs in same ACLKX cycle as the transmit frame sync (AFSX). 1 1-bit delay. The first transmit data bit, AXRn, occurs one ACLKX cycle after the transmit frame sync (AFSX). 2 2-bit delay. The first transmit data bit, AXRn, occurs two ACLKX cycles after the transmit frame sync (AFSX). 3 Reserved. |
| 15    | XRVRS      | R/W    | 0h      | Transmit serial bitstream order. 0 Bitstream is LSB first. No bit reversal is performed in transmit format bit reverse unit. 1 Bitstream is MSB first. Bit reversal is performed in transmit format bit reverse unit.                                                                                                                                                               |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15454. MCASP\_XFMT Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 14:13 | XPAD    | R/W    | 0h      | Pad value for extra bits in slot not belonging to word defined by XMASK. This field only applies to bits when XMASK[n] = 0. 0 Pad extra bits with 0. 1 Pad extra bits with 1. 2 Pad extra bits with one of the bits from the word as specified by XPBIT bits. 3 Reserved.                                                                                                                        |
| 12:8  | XPBIT   | R/W    | 0h      | XPBIT value determines which bit [as written by the CPU or DMA to XBUF[n]] is used to pad the extra bits before shifting. This field only applies when XPAD = 2h. 0 Pad with bit 0 value. 1 Pad with bit 1 to bit 31 value from 1h to 1Fh.                                                                                                                                                       |
| 7:4   | XSSZ    | R/W    | 0h      | Transmit slot size. 0 Reserved. 1 Reserved. 2 Reserved. 3 Slot size is 8 bits. 4 Reserved. 5 Slot size is 12 bits. 6 Reserved. 7 Slot size is 16 bits. 8 Reserved. 9 Slot size is 20 bits. 10 Reserved. 11 Slot size is 24 bits. 12 Reserved. 13 Slot size is 28 bits. 14 Reserved.                                                                                                              |
| 3     | XBUSEL  | R/W    | 0h      | Selects whether writes to serializer buffer XRBUF[n] originate from the configuration bus [CFG] or the data [DAT] port. 0 Writes to XRBUF[n] originate from the data port. Writes to XRBUF[n] from the configuration bus are ignored with no effect to the McASP. 1 Writes to XRBUF[n] originate from the configuration bus. Writes to XRBUF[n] from the data port are ignored with no effect to |
| 2:0   | XROT    | R/W    | 0h      | Right-rotation value for transmit rotate right format unit. 0 Rotate right by 0 (no rotation). 1 Rotate right by 4 bit positions. 2 Rotate right by 8 bit positions. 3 Rotate right by 12 bit positions. 4 Rotate right by 16 bit positions. 5 Rotate right by 20 bit positions. 6 Rotate right by 24 bit positions. 7 Rotate right by 28 bit positions.                                         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.1.1.2.27 MCASP\_AFSXCTL Register

## 14.8.1.1.2.27.1 MCASP\_AFSXCTL Register (Offset = ACh) [reset = 0h]

The transmit frame sync control register (AFSXCTL) configures the transmit frame sync (AFSX).

Return to Summary Table

## Table 14-15455. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00ACh         |
| MCASP1          | 02B1 00ACh         |
| MCASP2          | 02B2 00ACh         |

## Figure 14-7649. MCASP\_AFSXCTL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED100 | RESERVED100 | RESERVED100 | RESERVED100 | RESERVED100 | RESERVED100 | RESERVED100 | RESERVED100 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED100 | RESERVED100 | RESERVED100 | RESERVED100 | RESERVED100 | RESERVED100 | RESERVED100 | RESERVED100 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| XMOD        | XMOD        | XMOD        | XMOD        | XMOD        | XMOD        | XMOD        | XMOD        |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| XMOD        | RESERVED99  | RESERVED99  | FXWID       | RESERVED98  | RESERVED98  | FSXM        | FSXP        |
| R/W         | R           | R           | R/W         | R           | R           | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15456. MCASP\_AFSXCTL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                    |
|-------|-------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED100 | R      | 0h      |                                                                                                                                                                                                                                                |
| 15:7  | XMOD        | R/W    | 0h      | Transmit frame sync mode select bits. 1FFh = Reserved from 181h to 1FFh. 0 Burst mode. 1 Reserved. 2 2-slot TDM (I2S mode) to 32-slot TDM from 2h to 20h. 33 Reserved from 21h to 17Fh. 384 384-slot DIT mode. 385 Reserved from 181h to 1FFh. |
| 6:5   | RESERVED99  | R      | 0h      |                                                                                                                                                                                                                                                |
| 4     | FXWID       | R/W    | 0h      | Transmit frame sync width select bit indicates the width of the transmit frame sync [AFSX] during its active period. 0 Single bit. 1 Single word.                                                                                              |
| 3:2   | RESERVED98  | R      | 0h      |                                                                                                                                                                                                                                                |
| 1     | FSXM        | R/W    | 0h      | Transmit frame sync generation select bit. 0 Externally-generated transmit frame sync. 1 Internally-generated transmit frame sync.                                                                                                             |

<!-- image -->

## Table 14-15456. MCASP\_AFSXCTL Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | FSXP    | R/W    | 0h      | Transmit frame sync polarity select bit. 0 A rising edge on transmit frame sync (AFSX) indicates the beginning of a frame. 1 A falling edge on transmit frame sync (AFSX) indicates the beginning of a frame. |

<!-- image -->

## 14.8.1.1.2.28 MCASP\_ACLKXCTL Register

## 14.8.1.1.2.28.1 MCASP\_ACLKXCTL Register (Offset = B0h) [reset = 60h]

The transmit clock control register (ACLKXCTL) configures the transmit bit clock (ACLKX) and the transmit clock generator.

Return to Summary Table

Table 14-15457. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00B0h         |
| MCASP1          | 02B1 00B0h         |
| MCASP2          | 02B2 00B0h         |

Figure 14-7650. MCASP\_ACLKXCTL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED102 | RESERVED102 | RESERVED102 | RESERVED102 | RESERVED102 | RESERVED102 | RESERVED102 | RESERVED102 |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
|             | RESERVED102 |             | BUSY        | DIVBUSY     | ADJBUSY     | CLKXADJ     | CLKXADJ     |
|             | R/W         |             | R/W         | R/W         | R/W         | W           | W           |
|             | 0h          |             | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED101 | RESERVED101 | RESERVED101 | RESERVED101 | RESERVED101 | RESERVED101 | RESERVED101 | RESERVED101 |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| CLKXP       | ASYNC       | CLKXM       |             |             | CLKXDIV     |             |             |
| R/W         | R/W         | R/W         |             |             | R/W         |             |             |
| 0h          | 1h          | 1h          |             |             | 0h          |             |             |

## Table 14-15458. MCASP\_ACLKXCTL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                |
|-------|-------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:21 | RESERVED102 | R/W    | 0h      |                                                                                                                                                                                                                                                                                                                                                                                            |
| 20    | BUSY        | R/W    | 0h      | Status: logical OR of DIVBUSY, ADJBUSY                                                                                                                                                                                                                                                                                                                                                     |
| 19    | DIVBUSY     | R/W    | 0h      | Status: divide ratio change in progress                                                                                                                                                                                                                                                                                                                                                    |
| 18    | ADJBUSY     | R/W    | 0h      | Status: one-shot adjustment in progress                                                                                                                                                                                                                                                                                                                                                    |
| 17:16 | CLKXADJ     | W      | 0h      | CLKXDIV one-shot adjustment                                                                                                                                                                                                                                                                                                                                                                |
| 15:8  | RESERVED101 | R/W    | 0h      |                                                                                                                                                                                                                                                                                                                                                                                            |
| 7     | CLKXP       | R/W    | 0h      | Transmit bitstream clock polarity select bit. 0 Rising edge. External receiver samples data on the falling edge of the serial clock, so the transmitter must shift data out on the rising edge of the serial clock. 1 Falling edge. External receiver samples data on the rising edge of the serial clock, so the transmitter must shift data out on the falling edge of the serial clock. |

<!-- image -->

## Table 14-15458. MCASP\_ACLKXCTL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                           |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6     | ASYNC   | R/W    | 1h      | Transmit/receive operation asynchronous enable bit. 0 Synchronous. Transmit clock and frame sync provides the source for both the transmit and receive sections. 1 Asynchronous. Separate clock and frame sync used by transmit and receive sections. |
| 5     | CLKXM   | R/W    | 1h      | Transmit bit clock source bit. 0 External transmit clock source from ACLKX pin. 1 Internal transmit clock source from output of programmable bit clock divider.                                                                                       |
| 4:0   | CLKXDIV | R/W    | 0h      | Transmit bit clock divide ratio bits determine the divide-down ratio from AHCLKX to ACLKX. 0 Divide-by-1. 1 Divide-by-2. 2 Divide-by-3 to divide-by-32 from 2h to 1Fh.                                                                                |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.1.1.2.29 MCASP\_AHCLKXCTL Register

## 14.8.1.1.2.29.1 MCASP\_AHCLKXCTL Register (Offset = B4h) [reset = 8000h]

The transmit high-frequency clock control register (AHCLKXCTL) configures the transmit high-frequency controller clock (AHCLKX) and the transmit clock generator.

Return to Summary Table

Table 14-15459. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00B4h         |
| MCASP1          | 02B1 00B4h         |
| MCASP2          | 02B2 00B4h         |

## Figure 14-7651. MCASP\_AHCLKXCTL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED104 | RESERVED104 | RESERVED104 | RESERVED104 | RESERVED104 | RESERVED104 | RESERVED104 | RESERVED104 |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
|             | RESERVED104 |             | BUSY        | DIVBUSY     | ADJBUSY     | HCLKXADJ    | HCLKXADJ    |
|             | R/W         |             | R/W         | R/W         | R/W         | W           | W           |
|             | 0h          |             | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| HCLKXM      | HCLKXP      |             | RESERVED103 | RESERVED103 | HCLKXDIV    | HCLKXDIV    |             |
| R/W         | R/W         |             | R           | R           | R/W         | R/W         |             |
| 1h          | 0h          |             | 0h          | 0h          | 0h          | 0h          |             |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| HCLKXDIV    | HCLKXDIV    | HCLKXDIV    | HCLKXDIV    | HCLKXDIV    | HCLKXDIV    | HCLKXDIV    | HCLKXDIV    |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15460. MCASP\_AHCLKXCTL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                |
|-------|-------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:21 | RESERVED104 | R/W    | 0h      |                                                                                                                                                                                                            |
| 20    | BUSY        | R/W    | 0h      | Status: logical OR of DIVBUSY, ADJBUSY                                                                                                                                                                     |
| 19    | DIVBUSY     | R/W    | 0h      | Status: divide ratio change in progress?                                                                                                                                                                   |
| 18    | ADJBUSY     | R/W    | 0h      | Status: one-shot adjustment in progress?                                                                                                                                                                   |
| 17:16 | HCLKXADJ    | W      | 0h      | HCLKXDIV one-shot adjustment                                                                                                                                                                               |
| 15    | HCLKXM      | R/W    | 1h      | Transmit high-frequency clock source bit. 0 External transmit high-frequency clock source from AHCLKX pin. 1 Internal transmit high-frequency clock source from output of programmable high clock divider. |

<!-- image -->

## Table 14-15460. MCASP\_AHCLKXCTL Register Field Descriptions (continued)

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|-------|-------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 14    | HCLKXP      | R/W    | 0h      | Transmit bitstream high-frequency clock polarity select bit. 0 AHCLKX is not inverted before programmable bit clock divider. In the special case where the transmit bit clock (ACLKX) is internally generated and the programmable bit clock divider is set to divide-by-1 (CLKXDIV = 0 in ACLKXCTL), AHCLKX is directly passed through to the ACLKX pin. 1 AHCLKX is inverted before programmable bit clock divider. In the special case where the transmit bit clock (ACLKX) is internally generated and the programmable bit clock divider is set to divide-by-1 (CLKXDIV = 0 in ACLKXCTL), AHCLKX is directly passed through to the ACLKX pin. |
| 13:12 | RESERVED103 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 11:0  | HCLKXDIV    | R/W    | 0h      | Transmit high-frequency clock divide ratio bits determine the divide- down ratio from AUXCLK to AHCLKX. 0 Divide-by-1. 1 Divide-by-2. 2 Divide-by-3 to divide-by-4096 from 2h to FFFh.                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

## 14.8.1.1.2.30 MCASP\_XTDM Register

## 14.8.1.1.2.30.1 MCASP\_XTDM Register (Offset = B8h) [reset = 0h]

The transmit TDM time slot register (XTDM) specifies in which TDM time slot the transmitter is active. TDM time slot counter range is extended to 384 slots (to support SPDIF blocks of 384 subframes). XTDM operates modulo 32, that is, XTDMS specifies the TDM activity for time slots 0, 32, 64, 96, 128, and so on.

Return to Summary Table

Table 14-15461. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00B8h         |
| MCASP1          | 02B1 00B8h         |
| MCASP2          | 02B2 00B8h         |

## Figure 14-7652. MCASP\_XTDM Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS | XTDMS |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-15462. MCASP\_XTDM Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | XTDMS   | R/W    | 0h      | Transmitter mode during TDM time slot n. 0 Transmit TDM time slot n is inactive. The transmit serializer does not shift out data during this slot. 1 Transmit TDM time slot n is active. The transmit serializer shifts out data during this slot according to the serializer control register (SRCTL). |

## 14.8.1.1.2.31 MCASP\_XINTCTL Register

## 14.8.1.1.2.31.1 MCASP\_XINTCTL Register (Offset = BCh) [reset = 0h]

The transmitter interrupt control register (XINTCTL) controls generation of the McASP transmit interrupt (XINT). When the register bit(s) is set to 1, the occurrence of the enabled McASP condition(s) generates XINT. See the XSTAT register for a description of the interrupt conditions.

Return to Summary Table

Table 14-15463. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00BCh         |
| MCASP1          | 02B1 00BCh         |
| MCASP2          | 02B2 00BCh         |

## Figure 14-7653. MCASP\_XINTCTL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 | RESERVED106 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| XSTAFRM     | RESERVED105 | XDATA       | XLAST       | XDMAERR     | XCKFAIL     | XSYNCERR    | XUNDRN      |
| R/W         | R           | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15464. MCASP\_XINTCTL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                              |
|-------|-------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED106 | R      | 0h      |                                                                                                                                                                                                                                                                          |
| 7     | XSTAFRM     | R/W    | 0h      | Transmit start of frame interrupt enable bit. 0 Interrupt is disabled. A transmit start of frame interrupt does not generate a McASP transmit interrupt (XINT). 1 Interrupt is enabled. A transmit start of frame interrupt generates a McASP transmit interrupt (XINT). |
| 6     | RESERVED105 | R      | 0h      |                                                                                                                                                                                                                                                                          |
| 5     | XDATA       | R/W    | 0h      | Transmit data ready interrupt enable bit. 0 Interrupt is disabled. A transmit data ready interrupt does not generate a McASP transmit interrupt (XINT). 1 Interrupt is enabled. A transmit data ready interrupt generates a McASP transmit interrupt (XINT).             |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15464. MCASP\_XINTCTL Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                     |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     4 | XLAST    | R/W    | 0h      | Transmit last slot interrupt enable bit. 0 Interrupt is disabled. A transmit last slot interrupt does not generate a McASP transmit interrupt (XINT). 1 Interrupt is enabled. A transmit last slot interrupt generates a McASP transmit interrupt (XINT).                                       |
|     3 | XDMAERR  | R/W    | 0h      | Transmit DMA error interrupt enable bit. 0 Interrupt is disabled. A transmit DMA error interrupt does not generate a McASP transmit interrupt (XINT). 1 Interrupt is enabled. A transmit DMA error interrupt generates a McASP transmit interrupt (XINT).                                       |
|     2 | XCKFAIL  | R/W    | 0h      | Transmit clock failure interrupt enable bit. 0 Interrupt is disabled. A transmit clock failure interrupt does not generate a McASP transmit interrupt (XINT). 1 Interrupt is enabled. A transmit clock failure interrupt generates a McASP transmit interrupt (XINT).                           |
|     1 | XSYNCERR | R/W    | 0h      | Unexpected transmit frame sync interrupt enable bit. 0 Interrupt is disabled. An unexpected transmit frame sync interrupt does not generate a McASP transmit interrupt (XINT). 1 Interrupt is enabled. An unexpected transmit frame sync interrupt generates a McASP transmit interrupt (XINT). |
|     0 | XUNDRN   | R/W    | 0h      | Transmitter underrun interrupt enable bit. 0 Interrupt is disabled. A transmitter underrun interrupt does not generate a McASP transmit interrupt (XINT). 1 Interrupt is enabled. A transmitter underrun interrupt generates a McASP transmit interrupt (XINT).                                 |

## 14.8.1.1.2.32 MCASP\_XSTAT Register

## 14.8.1.1.2.32.1 MCASP\_XSTAT Register (Offset = C0h) [reset = 0h]

The transmitter status register (XSTAT) provides the transmitter status and transmit TDM time slot number. If the McASP logic attempts to set an interrupt flag in the same cycle that the CPU writes to the flag to clear it, the McASP logic has priority and the flag remains set. This also causes a new interrupt request to be generated.

Return to Summary Table

Table 14-15465. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00C0h         |
| MCASP1          | 02B1 00C0h         |
| MCASP2          | 02B2 00C0h         |

## Figure 14-7654. MCASP\_XSTAT Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | RESERVED107 | XERR        |
| R           | R           | R           | R           | R           | R           | R           | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| XDMAERR     | XSTAFRM     | XDATA       | XLAST       | XTDMSLOT    | XCKFAIL     | XSYNCERR    | XUNDRN      |
| R/W1TC      | R/W1TC      | R/W1TC      | R/W1TC      | R           | R/W1TC      | R/W1TC      | R/W1TC      |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15466. MCASP\_XSTAT Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                               |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:9  | RESERVED107 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                           |
| 8     | XERR        | R/W    | 0h      | XERR bit always returns a logic-OR of: XUNDRN OR XSYNCERR OR XCKFAIL OR XDMAERR. Allows a single bit to be checked to determine if a transmitter error interrupt has occurred. 0 No errors have occurred. 1 An error has occurred.                                                                                                                                                                        |
| 7     | XDMAERR     | R/W1TC | 0h      | Transmit DMA error flag. XDMAERR is set when the CPU or DMA writes more serializers through the data port in a given time slot than were programmed as transmitters. Causes a transmit interrupt [XINT], if this bit is set and XDMAERR in XINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 has no effect. 0 Transmit DMA error did not occur. 1 Transmit DMA error did occur. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15466. MCASP\_XSTAT Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     6 | XSTAFRM  | R/W1TC | 0h      | Transmit start of frame flag. Causes a transmit interrupt [XINT], if this bit is set and XSTAFRM in XINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 has no effect. 0 No new transmit frame sync (AFSX) is detected. 1 A new transmit frame sync (AFSX) is detected.                                                                                                                                                                                                                                          |
|     5 | XDATA    | R/W1TC | 0h      | Transmit data ready flag. Causes a transmit interrupt [XINT], if this bit is set and XDATA in XINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 has no effect. 0 XBUF is written and is full. 1 Data is copied from XBUF to XRSR. XBUF is empty and ready to be written. XDATA is also set when the transmit serializers are taken out of reset. When XDATA is set, it always causes a DMA event (AXEVT).                                                                                                      |
|     4 | XLAST    | R/W1TC | 0h      | Transmit last slot flag. XLAST is set along with XDATA, if the current slot is the last slot in a frame. Causes a transmit interrupt [XINT], if this bit is set and XLAST in XINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 has no effect. 0 Current slot is not the last slot in a frame. 1 Current slot is the last slot in a frame. XDATA is also set.                                                                                                                                                   |
|     3 | XTDMSLOT | R      | 0h      | Returns the LSB of XSLOT. Allows a single read of XSTAT to determine whether the current TDM time slot is even or odd. 0 Current TDM time slot is odd. 1 Current TDM time slot is even.                                                                                                                                                                                                                                                                                                                                                  |
|     2 | XCKFAIL  | R/W1TC | 0h      | Transmit clock failure flag. XCKFAIL is set when the transmit clock failure detection circuit reports an error. Causes a transmit interrupt [XINT], if this bit is set and XCKFAIL in XINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 has no effect. 0 Transmit clock failure did not occur. 1 Transmit clock failure did occur.                                                                                                                                                                             |
|     1 | XSYNCERR | R/W1TC | 0h      | Unexpected transmit frame sync flag. XSYNCERR is set when a new transmit frame sync [AFSX] occurs before it is expected. Causes a transmit interrupt [XINT], if this bit is set and XSYNCERR in XINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 has no effect. 0 Unexpected transmit frame sync did not occur. 1 Unexpected transmit frame sync did occur.                                                                                                                                                   |
|     0 | XUNDRN   | R/W1TC | 0h      | Transmitter underrun flag. XUNDRN is set when the transmit serializer is instructed to transfer data from XBUF to XRSR, but XBUF has not yet been serviced with new data since the last transfer. Causes a transmit interrupt [XINT], if this bit is set and XUNDRN in XINTCTL is set. This bit is cleared by Writing a 1 to this bit. Writing a 0 has no effect. 0 Transmitter underrun did not occur. 1 Transmitter underrun did occur. For details on McASP action upon underrun conditions, see Buffer Underrun Error - Transmitter. |

## 14.8.1.1.2.33 MCASP\_XSLOT Register

## 14.8.1.1.2.33.1 MCASP\_XSLOT Register (Offset = C4h) [reset = 17Fh]

The current transmit TDM time slot register (XSLOT) indicates the current time slot for the transmit data frame.

Return to Summary Table

## Table 14-15467. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00C4h         |
| MCASP1          | 02B1 00C4h         |
| MCASP2          | 02B2 00C4h         |

## Figure 14-7655. MCASP\_XSLOT Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | RESERVED108 | XSLOTCNT    | XSLOTCNT    |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 17Fh        | 17Fh        |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| XSLOTCNT    | XSLOTCNT    | XSLOTCNT    | XSLOTCNT    | XSLOTCNT    | XSLOTCNT    | XSLOTCNT    | XSLOTCNT    |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 17Fh        | 17Fh        | 17Fh        | 17Fh        | 17Fh        | 17Fh        | 17Fh        | 17Fh        |

## Table 14-15468. MCASP\_XSLOT Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                       |
|-------|-------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED108 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                   |
| 9:0   | XSLOTCNT    | R      | 17Fh    | Current transmit time slot count. Legal values: 0 to 383 [17Fh]. During reset, this counter value is 383 so the next count value, which is used to encode the first DIT group of data, will be 0 and encodes the B preamble. TDM function is not supported for >32 time slots. However, TDM time slot counter may count to 383 when used to transmit a DIT block. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.34 MCASP\_XCLKCHK Register

## 14.8.1.1.2.34.1 MCASP\_XCLKCHK Register (Offset = C8h) [reset = 0h]

The transmit clock check control register (XCLKCHK) configures the transmit clock failure detection circuit.

Return to Summary Table

## Table 14-15469. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00C8h         |
| MCASP1          | 02B1 00C8h         |
| MCASP2          | 02B2 00C8h         |

## Figure 14-7656. MCASP\_XCLKCHK Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| XCNT        | XCNT        | XCNT        | XCNT        | XCNT        | XCNT        | XCNT        | XCNT        |
| 22          | 22          | 22          | 22          | 22          | 22          | 22          | 22          |
| 21          | 21          | 21          | 21          | 21          | 21          | 21          | 21          |
| 23 20 15    | 19          | 18          | 17          | 16          | XMAX        | R/W 0h 14   | 13          |
| 12          | 12          | 12          | 12          | 12          | 12          | 12          | 12          |
| 11          | 11          | 11          | 11          | 11          | 11          | 11          | 11          |
| 10          | 10          | 10          | 10          | 10          | 10          | 10          | 10          |
| 9 7         | 8           | XMIN        | 6           | 5           | 4           | R/W 0h 3    | 2           |
| 1           | 1           | 1           | 1           | 1           | 1           | 1           | 1           |
| 0           | 0           | 0           | 0           | 0           | 0           | 0           | 0           |
| RESERVED109 | RESERVED109 | RESERVED109 | RESERVED109 | RESERVED109 | RESERVED109 | RESERVED109 | RESERVED109 |
| XPS R       |             | 0h          | 0h          | R/W         |             |             |             |

## Table 14-15470. MCASP\_XCLKCHK Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                         |
|-------|-------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | XCNT        | R      | 0h      | Transmit clock count value [from previous measurement]. The clock circuit continually counts the number of system clocks for every 32 transmit high-frequency controller clock [AHCLKX] signals, and stores the count in XCNT until the next measurement is taken.                                                                                                                  |
| 23:16 | XMAX        | R/W    | 0h      | Transmit clock maximum boundary. This 8 bit unsigned value sets the maximum allowed boundary for the clock check counter after 32 transmit high-frequency controller clock [AHCLKX] signals have been received. If the current counter value is greater than XMAX after counting 32 AHCLKX signals, XCKFAIL in XSTAT is set. The comparison is performed using unsigned arithmetic. |
| 15:8  | XMIN        | R/W    | 0h      | Transmit clock minimum boundary. This 8 bit unsigned value sets the minimum allowed boundary for the clock check counter after 32 transmit high-frequency controller clock [AHCLKX] signals have been received. If XCNT is less than XMIN after counting 32 AHCLKX signals, XCKFAIL in XSTAT is set. The comparison is performed using unsigned arithmetic.                         |
| 7:4   | RESERVED109 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                     |

<!-- image -->

## Table 14-15470. MCASP\_XCLKCHK Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3:0   | XPS     | R/W    | 0h      | Transmit clock check prescaler value. Fh = Reserved from 9h to Fh. 0 McASP system clock divided by 1. 1 McASP system clock divided by 2. 2 McASP system clock divided by 4. 3 McASP system clock divided by 8. 4 McASP system clock divided by 16. 5 McASP system clock divided by 32. 6 McASP system clock divided by 64. 7 McASP system clock divided by 128. 8 McASP system clock divided by 256. 9 Reserved from 9h to Fh. |

<!-- image -->

## 14.8.1.1.2.35 MCASP\_XEVTCTL Register

## 14.8.1.1.2.35.1 MCASP\_XEVTCTL Register (Offset = CCh) [reset = 0h]

The transmitter DMA event control register (XEVTCTL) contains a disable bit for the transmit DMA event. Note for device-specific registers: Accessing XEVTCTL not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15471. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 00CCh         |
| MCASP1          | 02B1 00CCh         |
| MCASP2          | 02B2 00CCh         |

## Figure 14-7657. MCASP\_XEVTCTL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | RESERVED110 | XDATDMA     |
| R           | R           | R           | R           | R           | R           | R           | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15472. MCASP\_XEVTCTL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                           |
|-------|-------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED110 | R      | 0h      |                                                                                                                                                       |
| 0     | XDATDMA     | R/W    | 0h      | Transmit data DMA request enable bit. If Writing to this bit, always write the default value of 0. 0 Transmit data DMA request is enabled. 1 Reserved |

## 14.8.1.1.2.36 MCASP\_DITCSRA0 Register

## 14.8.1.1.2.36.1 MCASP\_DITCSRA0 Register (Offset = 100h) [reset = 0h]

The DIT left channel status registers (DITCSRA0) provide the status of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15473. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0100h         |
| MCASP1          | 02B1 0100h         |
| MCASP2          | 02B2 0100h         |

## Figure 14-7658. MCASP\_DITCSRA0 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15474. MCASP\_DITCSRA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                        |
|-------|---------|--------|---------|------------------------------------|
| 31:0  | DITCSRA | R/W    | 0h      | DIT left channel status registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.37 MCASP\_DITCSRA1 Register

## 14.8.1.1.2.37.1 MCASP\_DITCSRA1 Register (Offset = 104h) [reset = 0h]

The DIT left channel status registers (DITCSRA) provide the status of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

## Table 14-15475. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0104h         |
| MCASP1          | 02B1 0104h         |
| MCASP2          | 02B2 0104h         |

## Figure 14-7659. MCASP\_DITCSRA1 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15476. MCASP\_DITCSRA1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                        |
|-------|---------|--------|---------|------------------------------------|
| 31:0  | DITCSRA | R/W    | 0h      | DIT left channel status registers. |

## 14.8.1.1.2.38 MCASP\_DITCSRA2 Register

## 14.8.1.1.2.38.1 MCASP\_DITCSRA2 Register (Offset = 108h) [reset = 0h]

The DIT left channel status registers (DITCSRA) provide the status of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15477. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0108h         |
| MCASP1          | 02B1 0108h         |
| MCASP2          | 02B2 0108h         |

## Figure 14-7660. MCASP\_DITCSRA2 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15478. MCASP\_DITCSRA2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                        |
|-------|---------|--------|---------|------------------------------------|
| 31:0  | DITCSRA | R/W    | 0h      | DIT left channel status registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.39 MCASP\_DITCSRA3 Register

## 14.8.1.1.2.39.1 MCASP\_DITCSRA3 Register (Offset = 10Ch) [reset = 0h]

The DIT left channel status registers (DITCSRA) provide the status of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15479. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 010Ch         |
| MCASP1          | 02B1 010Ch         |
| MCASP2          | 02B2 010Ch         |

## Figure 14-7661. MCASP\_DITCSRA3 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15480. MCASP\_DITCSRA3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                        |
|-------|---------|--------|---------|------------------------------------|
| 31:0  | DITCSRA | R/W    | 0h      | DIT left channel status registers. |

## 14.8.1.1.2.40 MCASP\_DITCSRA4 Register

## 14.8.1.1.2.40.1 MCASP\_DITCSRA4 Register (Offset = 110h) [reset = 0h]

The DIT left channel status registers (DITCSRA) provide the status of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15481. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0110h         |
| MCASP1          | 02B1 0110h         |
| MCASP2          | 02B2 0110h         |

## Figure 14-7662. MCASP\_DITCSRA4 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15482. MCASP\_DITCSRA4 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                        |
|-------|---------|--------|---------|------------------------------------|
| 31:0  | DITCSRA | R/W    | 0h      | DIT left channel status registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.41 MCASP\_DITCSRA5 Register

## 14.8.1.1.2.41.1 MCASP\_DITCSRA5 Register (Offset = 114h) [reset = 0h]

The DIT left channel status registers (DITCSRA) provide the status of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15483. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0114h         |
| MCASP1          | 02B1 0114h         |
| MCASP2          | 02B2 0114h         |

## Figure 14-7663. MCASP\_DITCSRA5 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA | DITCSRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15484. MCASP\_DITCSRA5 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                        |
|-------|---------|--------|---------|------------------------------------|
| 31:0  | DITCSRA | R/W    | 0h      | DIT left channel status registers. |

## 14.8.1.1.2.42 MCASP\_DITCSRB0 Register

## 14.8.1.1.2.42.1 MCASP\_DITCSRB0 Register (Offset = 118h) [reset = 0h]

The DIT right channel status registers (DITCSRB0) provide the status of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15485. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0118h         |
| MCASP1          | 02B1 0118h         |
| MCASP2          | 02B2 0118h         |

## Figure 14-7664. MCASP\_DITCSRB0 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15486. MCASP\_DITCSRB0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                         |
|-------|---------|--------|---------|-------------------------------------|
| 31:0  | DITCSRB | R/W    | 0h      | DIT right channel status registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.43 MCASP\_DITCSRB1 Register

## 14.8.1.1.2.43.1 MCASP\_DITCSRB1 Register (Offset = 11Ch) [reset = 0h]

The DIT right channel status registers (DITCSRB0) provide the status of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15487. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 011Ch         |
| MCASP1          | 02B1 011Ch         |
| MCASP2          | 02B2 011Ch         |

## Figure 14-7665. MCASP\_DITCSRB1 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15488. MCASP\_DITCSRB1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                         |
|-------|---------|--------|---------|-------------------------------------|
| 31:0  | DITCSRB | R/W    | 0h      | DIT right channel status registers. |

## 14.8.1.1.2.44 MCASP\_DITCSRB2 Register

## 14.8.1.1.2.44.1 MCASP\_DITCSRB2 Register (Offset = 120h) [reset = 0h]

The DIT right channel status registers (DITCSRB0) provide the status of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15489. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0120h         |
| MCASP1          | 02B1 0120h         |
| MCASP2          | 02B2 0120h         |

## Figure 14-7666. MCASP\_DITCSRB2 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15490. MCASP\_DITCSRB2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                         |
|-------|---------|--------|---------|-------------------------------------|
| 31:0  | DITCSRB | R/W    | 0h      | DIT right channel status registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.45 MCASP\_DITCSRB3 Register

## 14.8.1.1.2.45.1 MCASP\_DITCSRB3 Register (Offset = 124h) [reset = 0h]

The DIT right channel status registers (DITCSRB0) provide the status of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15491. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0124h         |
| MCASP1          | 02B1 0124h         |
| MCASP2          | 02B2 0124h         |

## Figure 14-7667. MCASP\_DITCSRB3 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15492. MCASP\_DITCSRB3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                         |
|-------|---------|--------|---------|-------------------------------------|
| 31:0  | DITCSRB | R/W    | 0h      | DIT right channel status registers. |

## 14.8.1.1.2.46 MCASP\_DITCSRB4 Register

## 14.8.1.1.2.46.1 MCASP\_DITCSRB4 Register (Offset = 128h) [reset = 0h]

The DIT right channel status registers (DITCSRB0) provide the status of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15493. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0128h         |
| MCASP1          | 02B1 0128h         |
| MCASP2          | 02B2 0128h         |

## Figure 14-7668. MCASP\_DITCSRB4 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15494. MCASP\_DITCSRB4 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                         |
|-------|---------|--------|---------|-------------------------------------|
| 31:0  | DITCSRB | R/W    | 0h      | DIT right channel status registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.47 MCASP\_DITCSRB5 Register

## 14.8.1.1.2.47.1 MCASP\_DITCSRB5 Register (Offset = 12Ch) [reset = 0h]

The DIT right channel status registers (DITCSRB0) provide the status of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of channel status data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register file in time, if a different set of data need to be sent.

## Return to Summary Table

## Table 14-15495. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 012Ch         |
| MCASP1          | 02B1 012Ch         |
| MCASP2          | 02B2 012Ch         |

## Figure 14-7669. MCASP\_DITCSRB5 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB | DITCSRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15496. MCASP\_DITCSRB5 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                         |
|-------|---------|--------|---------|-------------------------------------|
| 31:0  | DITCSRB | R/W    | 0h      | DIT right channel status registers. |

## 14.8.1.1.2.48 MCASP\_DITUDRA0 Register

## 14.8.1.1.2.48.1 MCASP\_DITUDRA0 Register (Offset = 130h) [reset = 0h]

The DIT left channel user data registers (DITUDRA0) provides the user data of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15497. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0130h         |
| MCASP1          | 02B1 0130h         |
| MCASP2          | 02B2 0130h         |

## Figure 14-7670. MCASP\_DITUDRA0 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15498. MCASP\_DITUDRA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                           |
|-------|---------|--------|---------|---------------------------------------|
| 31:0  | DITUDRA | R/W    | 0h      | DIT left channel user data registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.49 MCASP\_DITUDRA1 Register

## 14.8.1.1.2.49.1 MCASP\_DITUDRA1 Register (Offset = 134h) [reset = 0h]

The DIT left channel user data registers (DITUDRA0) provides the user data of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

## Table 14-15499. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0134h         |
| MCASP1          | 02B1 0134h         |
| MCASP2          | 02B2 0134h         |

## Figure 14-7671. MCASP\_DITUDRA1 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15500. MCASP\_DITUDRA1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                           |
|-------|---------|--------|---------|---------------------------------------|
| 31:0  | DITUDRA | R/W    | 0h      | DIT left channel user data registers. |

## 14.8.1.1.2.50 MCASP\_DITUDRA2 Register

## 14.8.1.1.2.50.1 MCASP\_DITUDRA2 Register (Offset = 138h) [reset = 0h]

The DIT left channel user data registers (DITUDRA0) provides the user data of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15501. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0138h         |
| MCASP1          | 02B1 0138h         |
| MCASP2          | 02B2 0138h         |

## Figure 14-7672. MCASP\_DITUDRA2 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15502. MCASP\_DITUDRA2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                           |
|-------|---------|--------|---------|---------------------------------------|
| 31:0  | DITUDRA | R/W    | 0h      | DIT left channel user data registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.51 MCASP\_DITUDRA3 Register

## 14.8.1.1.2.51.1 MCASP\_DITUDRA3 Register (Offset = 13Ch) [reset = 0h]

The DIT left channel user data registers (DITUDRA0) provides the user data of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15503. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 013Ch         |
| MCASP1          | 02B1 013Ch         |
| MCASP2          | 02B2 013Ch         |

## Figure 14-7673. MCASP\_DITUDRA3 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15504. MCASP\_DITUDRA3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                           |
|-------|---------|--------|---------|---------------------------------------|
| 31:0  | DITUDRA | R/W    | 0h      | DIT left channel user data registers. |

## 14.8.1.1.2.52 MCASP\_DITUDRA4 Register

## 14.8.1.1.2.52.1 MCASP\_DITUDRA4 Register (Offset = 140h) [reset = 0h]

The DIT left channel user data registers (DITUDRA0) provides the user data of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15505. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0140h         |
| MCASP1          | 02B1 0140h         |
| MCASP2          | 02B2 0140h         |

## Figure 14-7674. MCASP\_DITUDRA4 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15506. MCASP\_DITUDRA4 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                           |
|-------|---------|--------|---------|---------------------------------------|
| 31:0  | DITUDRA | R/W    | 0h      | DIT left channel user data registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.53 MCASP\_DITUDRA5 Register

## 14.8.1.1.2.53.1 MCASP\_DITUDRA5 Register (Offset = 144h) [reset = 0h]

The DIT left channel user data registers (DITUDRA0) provides the user data of each left channel (even TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15507. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0144h         |
| MCASP1          | 02B1 0144h         |
| MCASP2          | 02B2 0144h         |

## Figure 14-7675. MCASP\_DITUDRA5 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA | DITUDRA |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15508. MCASP\_DITUDRA5 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                           |
|-------|---------|--------|---------|---------------------------------------|
| 31:0  | DITUDRA | R/W    | 0h      | DIT left channel user data registers. |

## 14.8.1.1.2.54 MCASP\_DITUDRB0 Register

## 14.8.1.1.2.54.1 MCASP\_DITUDRB0 Register (Offset = 148h) [reset = 0h]

The DIT right channel user data registers (DITUDRB0) provides the user data of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

Table 14-15509. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0148h         |
| MCASP1          | 02B1 0148h         |
| MCASP2          | 02B2 0148h         |

## Figure 14-7676. MCASP\_DITUDRB0 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15510. MCASP\_DITUDRB0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                            |
|-------|---------|--------|---------|----------------------------------------|
| 31:0  | DITUDRB | R/W    | 0h      | DIT right channel user data registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.55 MCASP\_DITUDRB1 Register

## 14.8.1.1.2.55.1 MCASP\_DITUDRB1 Register (Offset = 14Ch) [reset = 0h]

The DIT right channel user data registers (DITUDRB0) provides the user data of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

## Table 14-15511. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 014Ch         |
| MCASP1          | 02B1 014Ch         |
| MCASP2          | 02B2 014Ch         |

## Figure 14-7677. MCASP\_DITUDRB1 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15512. MCASP\_DITUDRB1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                            |
|-------|---------|--------|---------|----------------------------------------|
| 31:0  | DITUDRB | R/W    | 0h      | DIT right channel user data registers. |

## 14.8.1.1.2.56 MCASP\_DITUDRB2 Register

## 14.8.1.1.2.56.1 MCASP\_DITUDRB2 Register (Offset = 150h) [reset = 0h]

The DIT right channel user data registers (DITUDRB0) provides the user data of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

## Table 14-15513. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0150h         |
| MCASP1          | 02B1 0150h         |
| MCASP2          | 02B2 0150h         |

## Figure 14-7678. MCASP\_DITUDRB2 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15514. MCASP\_DITUDRB2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                            |
|-------|---------|--------|---------|----------------------------------------|
| 31:0  | DITUDRB | R/W    | 0h      | DIT right channel user data registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.57 MCASP\_DITUDRB3 Register

## 14.8.1.1.2.57.1 MCASP\_DITUDRB3 Register (Offset = 154h) [reset = 0h]

The DIT right channel user data registers (DITUDRB0) provides the user data of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

## Table 14-15515. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0154h         |
| MCASP1          | 02B1 0154h         |
| MCASP2          | 02B2 0154h         |

## Figure 14-7679. MCASP\_DITUDRB3 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15516. MCASP\_DITUDRB3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                            |
|-------|---------|--------|---------|----------------------------------------|
| 31:0  | DITUDRB | R/W    | 0h      | DIT right channel user data registers. |

## 14.8.1.1.2.58 MCASP\_DITUDRB4 Register

## 14.8.1.1.2.58.1 MCASP\_DITUDRB4 Register (Offset = 158h) [reset = 0h]

The DIT right channel user data registers (DITUDRB0) provides the user data of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

## Table 14-15517. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0158h         |
| MCASP1          | 02B1 0158h         |
| MCASP2          | 02B2 0158h         |

## Figure 14-7680. MCASP\_DITUDRB4 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15518. MCASP\_DITUDRB4 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                            |
|-------|---------|--------|---------|----------------------------------------|
| 31:0  | DITUDRB | R/W    | 0h      | DIT right channel user data registers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.59 MCASP\_DITUDRB5 Register

## 14.8.1.1.2.59.1 MCASP\_DITUDRB5 Register (Offset = 15Ch) [reset = 0h]

The DIT right channel user data registers (DITUDRB0) provides the user data of each right channel (odd TDM time slot). Each of the six 32-bit registers can store 192 bits of user data for a complete block of transmission. The DIT reuses the same data for the next block. It is your responsibility to update the register in time, if a different set of data need to be sent.

## Return to Summary Table

## Table 14-15519. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 015Ch         |
| MCASP1          | 02B1 015Ch         |
| MCASP2          | 02B2 015Ch         |

## Figure 14-7681. MCASP\_DITUDRB5 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB | DITUDRB |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-15520. MCASP\_DITUDRB5 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                            |
|-------|---------|--------|---------|----------------------------------------|
| 31:0  | DITUDRB | R/W    | 0h      | DIT right channel user data registers. |

## 14.8.1.1.2.60 MCASP\_SRCTL0 Register

## 14.8.1.1.2.60.1 MCASP\_SRCTL0 Register (Offset = 180h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15521. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0180h         |
| MCASP1          | 02B1 0180h         |
| MCASP2          | 02B2 0180h         |

## Figure 14-7682. MCASP\_SRCTL0 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 | RESERVED111 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED111 | RESERVED111 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15522. MCASP\_SRCTL0 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED111 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15522. MCASP\_SRCTL0 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.61 MCASP\_SRCTL1 Register

## 14.8.1.1.2.61.1 MCASP\_SRCTL1 Register (Offset = 184h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15523. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0184h         |
| MCASP1          | 02B1 0184h         |
| MCASP2          | 02B2 0184h         |

## Figure 14-7683. MCASP\_SRCTL1 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 | RESERVED112 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED112 | RESERVED112 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15524. MCASP\_SRCTL1 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED112 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15524. MCASP\_SRCTL1 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.62 MCASP\_SRCTL2 Register

## 14.8.1.1.2.62.1 MCASP\_SRCTL2 Register (Offset = 188h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15525. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0188h         |
| MCASP1          | 02B1 0188h         |
| MCASP2          | 02B2 0188h         |

## Figure 14-7684. MCASP\_SRCTL2 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 | RESERVED113 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED113 | RESERVED113 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15526. MCASP\_SRCTL2 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED113 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15526. MCASP\_SRCTL2 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.63 MCASP\_SRCTL3 Register

## 14.8.1.1.2.63.1 MCASP\_SRCTL3 Register (Offset = 18Ch) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15527. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 018Ch         |
| MCASP1          | 02B1 018Ch         |
| MCASP2          | 02B2 018Ch         |

## Figure 14-7685. MCASP\_SRCTL3 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 | RESERVED114 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED114 | RESERVED114 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15528. MCASP\_SRCTL3 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED114 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15528. MCASP\_SRCTL3 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.64 MCASP\_SRCTL4 Register

## 14.8.1.1.2.64.1 MCASP\_SRCTL4 Register (Offset = 190h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15529. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0190h         |
| MCASP1          | 02B1 0190h         |
| MCASP2          | 02B2 0190h         |

## Figure 14-7686. MCASP\_SRCTL4 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 | RESERVED115 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED115 | RESERVED115 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15530. MCASP\_SRCTL4 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED115 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15530. MCASP\_SRCTL4 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.65 MCASP\_SRCTL5 Register

## 14.8.1.1.2.65.1 MCASP\_SRCTL5 Register (Offset = 194h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15531. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0194h         |
| MCASP1          | 02B1 0194h         |
| MCASP2          | 02B2 0194h         |

## Figure 14-7687. MCASP\_SRCTL5 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 | RESERVED116 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED116 | RESERVED116 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15532. MCASP\_SRCTL5 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED116 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15532. MCASP\_SRCTL5 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.66 MCASP\_SRCTL6 Register

## 14.8.1.1.2.66.1 MCASP\_SRCTL6 Register (Offset = 198h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15533. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0198h         |
| MCASP1          | 02B1 0198h         |
| MCASP2          | 02B2 0198h         |

## Figure 14-7688. MCASP\_SRCTL6 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 | RESERVED117 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED117 | RESERVED117 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15534. MCASP\_SRCTL6 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED117 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15534. MCASP\_SRCTL6 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.67 MCASP\_SRCTL7 Register

## 14.8.1.1.2.67.1 MCASP\_SRCTL7 Register (Offset = 19Ch) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15535. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 019Ch         |
| MCASP1          | 02B1 019Ch         |
| MCASP2          | 02B2 019Ch         |

## Figure 14-7689. MCASP\_SRCTL7 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 | RESERVED118 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED118 | RESERVED118 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15536. MCASP\_SRCTL7 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED118 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15536. MCASP\_SRCTL7 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.68 MCASP\_SRCTL8 Register

## 14.8.1.1.2.68.1 MCASP\_SRCTL8 Register (Offset = 1A0h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15537. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 01A0h         |
| MCASP1          | 02B1 01A0h         |
| MCASP2          | 02B2 01A0h         |

## Figure 14-7690. MCASP\_SRCTL8 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 | RESERVED119 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED119 | RESERVED119 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15538. MCASP\_SRCTL8 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED119 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15538. MCASP\_SRCTL8 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.69 MCASP\_SRCTL9 Register

## 14.8.1.1.2.69.1 MCASP\_SRCTL9 Register (Offset = 1A4h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15539. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 01A4h         |
| MCASP1          | 02B1 01A4h         |
| MCASP2          | 02B2 01A4h         |

## Figure 14-7691. MCASP\_SRCTL9 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 | RESERVED120 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED120 | RESERVED120 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15540. MCASP\_SRCTL9 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED120 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15540. MCASP\_SRCTL9 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.70 MCASP\_SRCTL10 Register

## 14.8.1.1.2.70.1 MCASP\_SRCTL10 Register (Offset = 1A8h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15541. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 01A8h         |
| MCASP1          | 02B1 01A8h         |
| MCASP2          | 02B2 01A8h         |

## Figure 14-7692. MCASP\_SRCTL10 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 | RESERVED121 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED121 | RESERVED121 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15542. MCASP\_SRCTL10 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED121 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15542. MCASP\_SRCTL10 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.71 MCASP\_SRCTL11 Register

## 14.8.1.1.2.71.1 MCASP\_SRCTL11 Register (Offset = 1ACh) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

Table 14-15543. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 01ACh         |
| MCASP1          | 02B1 01ACh         |
| MCASP2          | 02B2 01ACh         |

## Figure 14-7693. MCASP\_SRCTL11 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 | RESERVED122 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED122 | RESERVED122 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15544. MCASP\_SRCTL11 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED122 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15544. MCASP\_SRCTL11 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.72 MCASP\_SRCTL12 Register

## 14.8.1.1.2.72.1 MCASP\_SRCTL12 Register (Offset = 1B0h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15545. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 01B0h         |
| MCASP1          | 02B1 01B0h         |
| MCASP2          | 02B2 01B0h         |

## Figure 14-7694. MCASP\_SRCTL12 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 | RESERVED123 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED123 | RESERVED123 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15546. MCASP\_SRCTL12 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED123 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15546. MCASP\_SRCTL12 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.73 MCASP\_SRCTL13 Register

## 14.8.1.1.2.73.1 MCASP\_SRCTL13 Register (Offset = 1B4h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

Table 14-15547. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 01B4h         |
| MCASP1          | 02B1 01B4h         |
| MCASP2          | 02B2 01B4h         |

## Figure 14-7695. MCASP\_SRCTL13 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 | RESERVED124 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED124 | RESERVED124 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15548. MCASP\_SRCTL13 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED124 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15548. MCASP\_SRCTL13 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.74 MCASP\_SRCTL14 Register

## 14.8.1.1.2.74.1 MCASP\_SRCTL14 Register (Offset = 1B8h) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15549. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 01B8h         |
| MCASP1          | 02B1 01B8h         |
| MCASP2          | 02B2 01B8h         |

## Figure 14-7696. MCASP\_SRCTL14 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 | RESERVED125 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED125 | RESERVED125 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15550. MCASP\_SRCTL14 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED125 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15550. MCASP\_SRCTL14 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.75 MCASP\_SRCTL15 Register

## 14.8.1.1.2.75.1 MCASP\_SRCTL15 Register (Offset = 1BCh) [reset = 0h]

Each serializer on the McASP has a serializer control register (SRCTL0). There are up to 16 serializers per McASP. Note for device-specific registers: Accessing SRCTL0n not implemented on a specific device may cause improper device operation.

Return to Summary Table

Table 14-15551. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 01BCh         |
| MCASP1          | 02B1 01BCh         |
| MCASP2          | 02B2 01BCh         |

## Figure 14-7697. MCASP\_SRCTL15 Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 | RESERVED126 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED126 | RESERVED126 | RRDY        | XRDY        | DISMOD      | DISMOD      | SRMOD       | SRMOD       |
| R           | R           | R           | R           | R/W         | R/W         | R/W         | R/W         |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15552. MCASP\_SRCTL15 Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED126 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 5     | RRDY        | R      | 0h      | Receive buffer ready bit. RRDY indicates the current receive buffer state. Always reads 0 when programmed as a transmitter or as inactive. If SRMOD bit is set to receive [2h], RRDY switches from 0 to 1 whenever data is transferred from XRSR to RBUF. 0 Receive buffer (RBUF) is empty. 1 Receive buffer (RBUF) contains data and needs to be read before the start of the next time slot or a receiver overrun occurs. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-15552. MCASP\_SRCTL15 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | XRDY    | R      | 0h      | Transmit buffer ready bit. XRDY indicates the current transmit buffer state. Always reads 0 when programmed as a receiver or as inactive. If SRMOD bit is set to transmit [1h], XRDY switches from 0 to 1 when XSRCLR in GBLCTL is switched from 0 to 1 to indicate an empty transmitter. XRDY remains set until XSRCLR is forced to 0, data is written to the corresponding transmit buffer, or SRMOD bit is changed to receive [2h] or inactive [0]. 0 Transmit buffer (XBUF) contains data. 1 Transmit buffer (XBUF) is empty and needs to be written before the start of the next time slot or a transmit underrun occurs. |
| 3:2   | DISMOD  | R/W    | 0h      | Serializer pin drive mode bit. Drive on pin when in inactive TDM slot of transmit mode or when serializer is inactive. This field only applies if the pin is configured as a McASP pin [PFUNC = 0]. 0 Drive on pin is 3-state. 1 Reserved. 2 Drive on pin is logic low. 3 Drive on pin is logic high.                                                                                                                                                                                                                                                                                                                          |
| 1:0   | SRMOD   | R/W    | 0h      | Serializer mode bit. 0 Serializer is inactive. 1 Serializer is transmitter. 2 Serializer is receiver. 3 Reserved.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 14.8.1.1.2.76 MCASP\_XBUF0 Register

## 14.8.1.1.2.76.1 MCASP\_XBUF0 Register (Offset = 200h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

## Return to Summary Table

## Table 14-15553. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0200h         |
| MCASP1          | 02B1 0200h         |
| MCASP2          | 02B2 0200h         |

## Figure 14-7698. MCASP\_XBUF0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15554. MCASP\_XBUF0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.77 MCASP\_XBUF1 Register

## 14.8.1.1.2.77.1 MCASP\_XBUF1 Register (Offset = 204h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15555. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0204h         |
| MCASP1          | 02B1 0204h         |
| MCASP2          | 02B2 0204h         |

## Figure 14-7699. MCASP\_XBUF1 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15556. MCASP\_XBUF1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

## 14.8.1.1.2.78 MCASP\_XBUF2 Register

## 14.8.1.1.2.78.1 MCASP\_XBUF2 Register (Offset = 208h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

## Return to Summary Table

## Table 14-15557. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0208h         |
| MCASP1          | 02B1 0208h         |
| MCASP2          | 02B2 0208h         |

## Figure 14-7700. MCASP\_XBUF2 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15558. MCASP\_XBUF2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.79 MCASP\_XBUF3 Register

## 14.8.1.1.2.79.1 MCASP\_XBUF3 Register (Offset = 20Ch) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15559. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 020Ch         |
| MCASP1          | 02B1 020Ch         |
| MCASP2          | 02B2 020Ch         |

## Figure 14-7701. MCASP\_XBUF3 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15560. MCASP\_XBUF3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

## 14.8.1.1.2.80 MCASP\_XBUF4 Register

## 14.8.1.1.2.80.1 MCASP\_XBUF4 Register (Offset = 210h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

## Return to Summary Table

Table 14-15561. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0210h         |
| MCASP1          | 02B1 0210h         |
| MCASP2          | 02B2 0210h         |

## Figure 14-7702. MCASP\_XBUF4 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15562. MCASP\_XBUF4 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.81 MCASP\_XBUF5 Register

## 14.8.1.1.2.81.1 MCASP\_XBUF5 Register (Offset = 214h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15563. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0214h         |
| MCASP1          | 02B1 0214h         |
| MCASP2          | 02B2 0214h         |

## Figure 14-7703. MCASP\_XBUF5 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15564. MCASP\_XBUF5 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

## 14.8.1.1.2.82 MCASP\_XBUF6 Register

## 14.8.1.1.2.82.1 MCASP\_XBUF6 Register (Offset = 218h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

## Return to Summary Table

## Table 14-15565. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0218h         |
| MCASP1          | 02B1 0218h         |
| MCASP2          | 02B2 0218h         |

## Figure 14-7704. MCASP\_XBUF6 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15566. MCASP\_XBUF6 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.83 MCASP\_XBUF7 Register

## 14.8.1.1.2.83.1 MCASP\_XBUF7 Register (Offset = 21Ch) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15567. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 021Ch         |
| MCASP1          | 02B1 021Ch         |
| MCASP2          | 02B2 021Ch         |

## Figure 14-7705. MCASP\_XBUF7 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15568. MCASP\_XBUF7 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

## 14.8.1.1.2.84 MCASP\_XBUF8 Register

## 14.8.1.1.2.84.1 MCASP\_XBUF8 Register (Offset = 220h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

## Return to Summary Table

## Table 14-15569. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0220h         |
| MCASP1          | 02B1 0220h         |
| MCASP2          | 02B2 0220h         |

## Figure 14-7706. MCASP\_XBUF8 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15570. MCASP\_XBUF8 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.85 MCASP\_XBUF9 Register

## 14.8.1.1.2.85.1 MCASP\_XBUF9 Register (Offset = 224h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15571. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0224h         |
| MCASP1          | 02B1 0224h         |
| MCASP2          | 02B2 0224h         |

## Figure 14-7707. MCASP\_XBUF9 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15572. MCASP\_XBUF9 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

## 14.8.1.1.2.86 MCASP\_XBUF10 Register

## 14.8.1.1.2.86.1 MCASP\_XBUF10 Register (Offset = 228h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

## Return to Summary Table

## Table 14-15573. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0228h         |
| MCASP1          | 02B1 0228h         |
| MCASP2          | 02B2 0228h         |

## Figure 14-7708. MCASP\_XBUF10 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15574. MCASP\_XBUF10 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.87 MCASP\_XBUF11 Register

## 14.8.1.1.2.87.1 MCASP\_XBUF11 Register (Offset = 22Ch) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15575. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 022Ch         |
| MCASP1          | 02B1 022Ch         |
| MCASP2          | 02B2 022Ch         |

## Figure 14-7709. MCASP\_XBUF11 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15576. MCASP\_XBUF11 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

## 14.8.1.1.2.88 MCASP\_XBUF12 Register

## 14.8.1.1.2.88.1 MCASP\_XBUF12 Register (Offset = 230h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

## Return to Summary Table

## Table 14-15577. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0230h         |
| MCASP1          | 02B1 0230h         |
| MCASP2          | 02B2 0230h         |

## Figure 14-7710. MCASP\_XBUF12 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15578. MCASP\_XBUF12 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.89 MCASP\_XBUF13 Register

## 14.8.1.1.2.89.1 MCASP\_XBUF13 Register (Offset = 234h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15579. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0234h         |
| MCASP1          | 02B1 0234h         |
| MCASP2          | 02B2 0234h         |

## Figure 14-7711. MCASP\_XBUF13 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15580. MCASP\_XBUF13 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

## 14.8.1.1.2.90 MCASP\_XBUF14 Register

## 14.8.1.1.2.90.1 MCASP\_XBUF14 Register (Offset = 238h) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

## Return to Summary Table

## Table 14-15581. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0238h         |
| MCASP1          | 02B1 0238h         |
| MCASP2          | 02B2 0238h         |

## Figure 14-7712. MCASP\_XBUF14 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15582. MCASP\_XBUF14 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.91 MCASP\_XBUF15 Register

## 14.8.1.1.2.91.1 MCASP\_XBUF15 Register (Offset = 23Ch) [reset = 0h]

The transmit buffers for the serializers (XBUF0) hold data from the transmit format unit. For transmit operations, the XBUF0 is an alias of the XRBUF in the serializer. Accessing XBUF0 registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15583. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 023Ch         |
| MCASP1          | 02B1 023Ch         |
| MCASP2          | 02B2 023Ch         |

## Figure 14-7713. MCASP\_XBUF15 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF | XBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15584. MCASP\_XBUF15 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                       |
|-------|---------|--------|---------|-----------------------------------|
| 31:0  | XBUF    | R/W    | 0h      | Transmit buffers for serializers. |

## 14.8.1.1.2.92 MCASP\_RBUF0 Register

## 14.8.1.1.2.92.1 MCASP\_RBUF0 Register (Offset = 280h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15585. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0280h         |
| MCASP1          | 02B1 0280h         |
| MCASP2          | 02B2 0280h         |

## Figure 14-7714. MCASP\_RBUF0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15586. MCASP\_RBUF0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.93 MCASP\_RBUF1 Register

## 14.8.1.1.2.93.1 MCASP\_RBUF1 Register (Offset = 284h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15587. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0284h         |
| MCASP1          | 02B1 0284h         |
| MCASP2          | 02B2 0284h         |

## Figure 14-7715. MCASP\_RBUF1 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15588. MCASP\_RBUF1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

## 14.8.1.1.2.94 MCASP\_RBUF2 Register

## 14.8.1.1.2.94.1 MCASP\_RBUF2 Register (Offset = 288h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15589. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0288h         |
| MCASP1          | 02B1 0288h         |
| MCASP2          | 02B2 0288h         |

## Figure 14-7716. MCASP\_RBUF2 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15590. MCASP\_RBUF2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.95 MCASP\_RBUF3 Register

## 14.8.1.1.2.95.1 MCASP\_RBUF3 Register (Offset = 28Ch) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15591. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 028Ch         |
| MCASP1          | 02B1 028Ch         |
| MCASP2          | 02B2 028Ch         |

## Figure 14-7717. MCASP\_RBUF3 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15592. MCASP\_RBUF3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

## 14.8.1.1.2.96 MCASP\_RBUF4 Register

## 14.8.1.1.2.96.1 MCASP\_RBUF4 Register (Offset = 290h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15593. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0290h         |
| MCASP1          | 02B1 0290h         |
| MCASP2          | 02B2 0290h         |

## Figure 14-7718. MCASP\_RBUF4 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15594. MCASP\_RBUF4 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.97 MCASP\_RBUF5 Register

## 14.8.1.1.2.97.1 MCASP\_RBUF5 Register (Offset = 294h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15595. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0294h         |
| MCASP1          | 02B1 0294h         |
| MCASP2          | 02B2 0294h         |

## Figure 14-7719. MCASP\_RBUF5 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15596. MCASP\_RBUF5 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

## 14.8.1.1.2.98 MCASP\_RBUF6 Register

## 14.8.1.1.2.98.1 MCASP\_RBUF6 Register (Offset = 298h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15597. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 0298h         |
| MCASP1          | 02B1 0298h         |
| MCASP2          | 02B2 0298h         |

## Figure 14-7720. MCASP\_RBUF6 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15598. MCASP\_RBUF6 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.99 MCASP\_RBUF7 Register

## 14.8.1.1.2.99.1 MCASP\_RBUF7 Register (Offset = 29Ch) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15599. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 029Ch         |
| MCASP1          | 02B1 029Ch         |
| MCASP2          | 02B2 029Ch         |

## Figure 14-7721. MCASP\_RBUF7 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15600. MCASP\_RBUF7 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

## 14.8.1.1.2.100 MCASP\_RBUF8 Register

## 14.8.1.1.2.100.1 MCASP\_RBUF8 Register (Offset = 2A0h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15601. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 02A0h         |
| MCASP1          | 02B1 02A0h         |
| MCASP2          | 02B2 02A0h         |

## Figure 14-7722. MCASP\_RBUF8 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15602. MCASP\_RBUF8 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.101 MCASP\_RBUF9 Register

## 14.8.1.1.2.101.1 MCASP\_RBUF9 Register (Offset = 2A4h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15603. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 02A4h         |
| MCASP1          | 02B1 02A4h         |
| MCASP2          | 02B2 02A4h         |

## Figure 14-7723. MCASP\_RBUF9 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15604. MCASP\_RBUF9 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

## 14.8.1.1.2.102 MCASP\_RBUF10 Register

## 14.8.1.1.2.102.1 MCASP\_RBUF10 Register (Offset = 2A8h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15605. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 02A8h         |
| MCASP1          | 02B1 02A8h         |
| MCASP2          | 02B2 02A8h         |

## Figure 14-7724. MCASP\_RBUF10 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15606. MCASP\_RBUF10 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.103 MCASP\_RBUF11 Register

## 14.8.1.1.2.103.1 MCASP\_RBUF11 Register (Offset = 2ACh) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15607. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 02ACh         |
| MCASP1          | 02B1 02ACh         |
| MCASP2          | 02B2 02ACh         |

## Figure 14-7725. MCASP\_RBUF11 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15608. MCASP\_RBUF11 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

## 14.8.1.1.2.104 MCASP\_RBUF12 Register

## 14.8.1.1.2.104.1 MCASP\_RBUF12 Register (Offset = 2B0h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15609. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 02B0h         |
| MCASP1          | 02B1 02B0h         |
| MCASP2          | 02B2 02B0h         |

## Figure 14-7726. MCASP\_RBUF12 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15610. MCASP\_RBUF12 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.105 MCASP\_RBUF13 Register

## 14.8.1.1.2.105.1 MCASP\_RBUF13 Register (Offset = 2B4h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15611. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 02B4h         |
| MCASP1          | 02B1 02B4h         |
| MCASP2          | 02B2 02B4h         |

## Figure 14-7727. MCASP\_RBUF13 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15612. MCASP\_RBUF13 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

## 14.8.1.1.2.106 MCASP\_RBUF14 Register

## 14.8.1.1.2.106.1 MCASP\_RBUF14 Register (Offset = 2B8h) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15613. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 02B8h         |
| MCASP1          | 02B1 02B8h         |
| MCASP2          | 02B2 02B8h         |

## Figure 14-7728. MCASP\_RBUF14 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15614. MCASP\_RBUF14 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

<!-- image -->

<!-- image -->

## 14.8.1.1.2.107 MCASP\_RBUF15 Register

## 14.8.1.1.2.107.1 MCASP\_RBUF15 Register (Offset = 2BCh) [reset = 0h]

The receive buffers for the serializers (RBUF0) hold data from the serializer before the data goes to the receive format unit. For receive operations, the RBUF0 is an alias of the XRBUF0 in the serializer. Accessing XBUF registers not implemented on a specific device may cause improper device operation.

Return to Summary Table

## Table 14-15615. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 02BCh         |
| MCASP1          | 02B1 02BCh         |
| MCASP2          | 02B2 02BCh         |

## Figure 14-7729. MCASP\_RBUF15 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF | RBUF |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-15616. MCASP\_RBUF15 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                      |
|-------|---------|--------|---------|----------------------------------|
| 31:0  | RBUF    | R/W    | 0h      | Receive buffers for serializers. |

## 14.8.1.1.2.108 MCASP\_WFIFOCTL Register

## 14.8.1.1.2.108.1 MCASP\_WFIFOCTL Register (Offset = 1000h) [reset = 1004h]

The WNUMEVT and WNUMDMA values must be set prior to enabling the Write FIFO. If the Write FIFO is to be enabled, it must be enabled prior to taking the McASP out of reset

Return to Summary Table

Table 14-15617. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 1000h         |
| MCASP1          | 02B1 1000h         |
| MCASP2          | 02B2 1000h         |

## Figure 14-7730. MCASP\_WFIFOCTL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED127 | RESERVED127 | RESERVED127 | RESERVED127 | RESERVED127 | RESERVED127 | RESERVED127 | RESERVED127 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
|             |             |             | RESERVED127 |             |             |             | WENA        |
|             |             |             | R           |             |             |             | R/W         |
|             |             |             | 0h          |             |             |             | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| WNUMEVT     | WNUMEVT     | WNUMEVT     | WNUMEVT     | WNUMEVT     | WNUMEVT     | WNUMEVT     | WNUMEVT     |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 10h         | 10h         | 10h         | 10h         | 10h         | 10h         | 10h         | 10h         |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| WNUMDMA     | WNUMDMA     | WNUMDMA     | WNUMDMA     | WNUMDMA     | WNUMDMA     | WNUMDMA     | WNUMDMA     |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 4h          | 4h          | 4h          | 4h          | 4h          | 4h          | 4h          | 4h          |

## Table 14-15618. MCASP\_WFIFOCTL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|-------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:17 | RESERVED127 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 16    | WENA        | R/W    | 0h      | Write FIFO enable bit. 0 Write FIFO is disabled. The WLVL bit in the Write FIFO status register (WFIFOSTS) is reset to 0 and pointers are initialized, that is, the Write FIFO is flushed. 1 Write FIFO is enabled. If Write FIFO is to be enabled, it must be enabled prior to taking McASP out of reset.                                                                                                                                                                                                                    |
| 15:8  | WNUMEVT     | R/W    | 10h     | Write word count per DMA event [32 bit]. When the Write FIFO has space for at least WNUMEVT words of data, then an AXEVT [transmit DMA event] is generated to the host/DMA controller. This value should be set to a non-zero integer multiple of the number of serializers enabled as transmitters. This value must be set prior to enabling the Write FIFO. 416h = 3 to 64 words from 3h to 416h. FFh = Reserved from 41h to FFh. 0 0 words 1 1 word 2 2 words 3 3 to 64 words from 3h to 40h. 65 Reserved from 41h to FFh. |

<!-- image -->

<!-- image -->

## Table 14-15618. MCASP\_WFIFOCTL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                         |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:0   | WNUMDMA | R/W    | 4h      | Write word count per transfer [32 bit words]. Upon a transmit DMA event from the McASP, WNUMDMA words are transferred from the Write FIFO to the McASP. This value must equal the number of McASP serializers used as transmitters. This value must be set prior to enabling the Write FIFO. FFh = Reserved from 11h to FFh. 0 0 words 1 1 word 2 2 words 3 3-16 words from 3h to 10h. 17 Reserved from 11h to FFh. |

## 14.8.1.1.2.109 MCASP\_WFIFOSTS Register

## 14.8.1.1.2.109.1 MCASP\_WFIFOSTS Register (Offset = 1004h) [reset = 0h]

Return to Summary Table

Table 14-15619. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 1004h         |
| MCASP1          | 02B1 1004h         |
| MCASP2          | 02B2 1004h         |

## Figure 14-7731. MCASP\_WFIFOSTS Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 | RESERVED128 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| WLVL        | WLVL        | WLVL        | WLVL        | WLVL        | WLVL        | WLVL        | WLVL        |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-15620. MCASP\_WFIFOSTS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                           |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED128 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                       |
| 7:0   | WLVL        | R      | 0h      | Write level [read-only]. Number of 32 bit words currently in the Write FIFO. 40h = 3 to 64 words currently in Write FIFO from 3h to 40h. FFh = Reserved from 41h to FFh. 0 0 words currently in Write FIFO. 1 1 word currently in Write FIFO. 2 2 words currently in Write FIFO. 3 3 to 64 words currently in Write FIFO from 3h to 40h. 65 Reserved from 41h to FFh. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.1.1.2.110 MCASP\_RFIFOCTL Register

## 14.8.1.1.2.110.1 MCASP\_RFIFOCTL Register (Offset = 1008h) [reset = 1004h]

The RNUMEVT and RNUMDMA values must be set prior to enabling the Read FIFO. If the Read FIFO is to be enabled, it must be enabled prior to taking the McASP out of reset

Return to Summary Table

Table 14-15621. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCASP0          | 02B0 1008h         |
| MCASP1          | 02B1 1008h         |
| MCASP2          | 02B2 1008h         |

## Figure 14-7732. MCASP\_RFIFOCTL Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| RESERVED129 | RESERVED129 | RESERVED129 | RESERVED129 | RESERVED129 | RESERVED129 | RESERVED129 | RESERVED129 |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
|             |             |             | RESERVED129 |             |             |             | RENA        |
|             |             |             | R           |             |             |             | R/W         |
|             |             |             | 0h          |             |             |             | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| RNUMEVT     | RNUMEVT     | RNUMEVT     | RNUMEVT     | RNUMEVT     | RNUMEVT     | RNUMEVT     | RNUMEVT     |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 10h         | 10h         | 10h         | 10h         | 10h         | 10h         | 10h         | 10h         |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RNUMDMA     | RNUMDMA     | RNUMDMA     | RNUMDMA     | RNUMDMA     | RNUMDMA     | RNUMDMA     | RNUMDMA     |
| R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         | R/W         |
| 4h          | 4h          | 4h          | 4h          | 4h          | 4h          | 4h          | 4h          |

## Table 14-15622. MCASP\_RFIFOCTL Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|-------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:17 | RESERVED129 | R      | 0h      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 16    | RENA        | R/W    | 0h      | Read FIFO enable bit. 0 Read FIFO is disabled. The RLVL bit in the Read FIFO status register (RFIFOSTS) is reset to 0 and pointers are initialized, that is, the Read FIFO is flushed. 1 Read FIFO is enabled. If Read FIFO is to be enabled, it must be enabled prior to taking McASP out of reset.                                                                                                                                                                                                             |
| 15:8  | RNUMEVT     | R/W    | 10h     | Read word count per DMA event [32 bit]. When the Read FIFO contains at least RNUMEVT words of data, then an AREVT [receive DMA event] is generated to the host/DMA controller. This value should be set to a non-zero integer multiple of the number of serializers enabled as receivers. This value must be set prior to enabling the Read FIFO. 416h = 3 to 64 words from 3h to 416h. FFh = Reserved from 41h = FFh. 0 0 words 1 1 word 2 2 words 3 3 to 64 words from 3h to 40h. 65 Reserved from 41h to FFh. |

<!-- image -->

## Table 14-15622. MCASP\_RFIFOCTL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:0   | RNUMDMA | R/W    | 4h      | Read word count per transfer [32 bit words]. Upon a receive DMA event from the McASP, the Read FIFO reads RNUMDMA words from the McASP. This value must equal the number of McASP serializers used as receivers. This value must be set prior to enabling the Read FIFO. 10h = 3 to 16 words from 3h to 10h. FFh = Reserved from 11h to FFh. 0 0 words 1 1 word 2 2 words 3 3 to 16 words from 3h to 10h. 17 Reserved from 11h to FFh. |