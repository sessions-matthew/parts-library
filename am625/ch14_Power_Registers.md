## 14.2.1.4.2.2.11 WKUP\_SEC\_MMR\_CFG0\_CLSTR28\_CORE0\_PMSTAT Register

## 14.2.1.4.2.2.11.1 WKUP\_SEC\_MMR\_CFG0\_CLSTR28\_CORE0\_PMSTAT Register (Offset = 1C130h) [reset = 0h]

Return to Summary Table

Table 14-5730. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| WKUP_WKUP_SEC_MMR0 | 45A3 C130h         |

Figure 14-2844. WKUP\_SEC\_MMR\_CFG0\_CLSTR28\_CORE0\_PMSTAT Name Register

| 31       | 30       | 29       | 28       | 27                              | 26       | 25                         | 24                         |
|----------|----------|----------|----------|---------------------------------|----------|----------------------------|----------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                        | RESERVED | RESERVED                   | RESERVED                   |
| NONE     | NONE     | NONE     | NONE     | NONE                            | NONE     | NONE                       | NONE                       |
| 0h       | 0h       | 0h       | 0h       | 0h                              | 0h       | 0h                         | 0h                         |
| 23       | 22       | 21       | 20       | 19                              | 18       | 17                         | 16                         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                        | RESERVED | RESERVED                   | RESERVED                   |
| NONE     | NONE     | NONE     | NONE     | NONE                            | NONE     | NONE                       | NONE                       |
| 0h       | 0h       | 0h       | 0h       | 0h                              | 0h       | 0h                         | 0h                         |
| 15       | 14       | 13       | 12       | 11                              | 10       | 9                          | 8                          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                        | RESERVED | RESERVED                   | RESERVED                   |
| NONE     | NONE     | NONE     | NONE     | NONE                            | NONE     | NONE                       | NONE                       |
| 0h       | 0h       | 0h       | 0h       | 0h                              | 0h       | 0h                         | 0h                         |
| 7        | 6        | 5        | 4        | 3                               | 2        | 1                          | 0                          |
|          | RESERVED |          |          | CLSTR28_COR E0_PMSTAT_C LK_GATE | RESERVED | CLSTR28_COR E0_PMSTAT_W FE | CLSTR28_COR E0_PMSTAT_W FI |
|          | NONE     |          |          | R                               | NONE     | R                          | R                          |
|          | 0h       |          |          | X                               | 0h       | X                          | X                          |

## Table 14-5731. WKUP\_SEC\_MMR\_CFG0\_CLSTR28\_CORE0\_PMSTAT Register Field Descriptions

| Bit   | Field                          | Type   | Reset   | Description                                                                                                                                    |
|-------|--------------------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED                       | NONE   | 0h      | Reserved                                                                                                                                       |
| 3     | CLSTR28_CORE0_PMST AT_CLK_GATE | R      | X       | Core0 Clocked stopped due to WFI or WFE state Note: Informaton is only valid when core is out of reset. Reset Source: mod_g_rst_n              |
| 2     | RESERVED                       | NONE   | 0h      | Reserved                                                                                                                                       |
| 1     | CLSTR28_CORE0_PMST AT_WFE      | R      | X       | Core0 WFE When 0, indicates that Core0 is in the WFE state Note: Informaton is only valid when core is out of reset. Reset Source: mod_g_rst_n |
| 0     | CLSTR28_CORE0_PMST AT_WFI      | R      | X       | Core0 WFI When 0, indicates that Core0 is in the WFI state Note: Informaton is only valid when core is out of reset. Reset Source: mod_g_rst_n |

## 14.2.2 Power Registers

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.1 MAIN\_PSC

MAIN\_PSC

14.2.2.1.1 MAIN\_PSC Summaries

## MAIN\_PSC Summaries

Table 14-5732. PSC Registers, Base Address=0040 0000h, Length=4096

| Offset   |   Length | Register Name   | PSC0 Physical Address   |
|----------|----------|-----------------|-------------------------|
| 0h       |       32 | PSC_PID         | 0040 0000h              |
| 10h      |       32 | PSC_GBLCTL      | 0040 0010h              |
| 14h      |       32 | PSC_GBLSTAT     | 0040 0014h              |
| 18h      |       32 | PSC_INTEVAL     | 0040 0018h              |
| 40h      |       32 | PSC_MERRPR_J    | 0040 0040h + formula    |
| 50h      |       32 | PSC_MERRCR_J    | 0040 0050h + formula    |
| 60h      |       32 | PSC_PERRPR      | 0040 0060h              |
| 68h      |       32 | PSC_PERRCR      | 0040 0068h              |
| 70h      |       32 | PSC_EPCPR       | 0040 0070h              |
| 78h      |       32 | PSC_EPCCR       | 0040 0078h              |
| 100h     |       32 | PSC_RAILSTAT    | 0040 0100h              |
| 104h     |       32 | PSC_RAILCTL     | 0040 0104h              |
| 108h     |       32 | PSC_RAILSEL     | 0040 0108h              |
| 120h     |       32 | PSC_PTCMD       | 0040 0120h              |
| 128h     |       32 | PSC_PTSTAT      | 0040 0128h              |
| 200h     |       32 | PSC_PDSTAT_J    | 0040 0200h + formula    |
| 300h     |       32 | PSC_PDCTL_J     | 0040 0300h + formula    |
| 400h     |       32 | PSC_PDCFG_J     | 0040 0400h + formula    |
| 600h     |       32 | PSC_MDCFG_J     | 0040 0600h + formula    |
| 800h     |       32 | PSC_MDSTAT_J    | 0040 0800h + formula    |
| A00h     |       32 | PSC_MDCTL_J     | 0040 0A00h + formula    |

14.2.2.1.2 MAIN\_PSC Registers

MAIN\_PSC Registers

## 14.2.2.1.2.1 PSC\_PID Register

## 14.2.2.1.2.1.1 PSC\_PID Register (Offset = 0h) [reset = 44820200h]

The peripheral identification register is a constant register that contains the ID and ID revision number for that module. The PID stores version information used to identify the module. All bits within this register are read-only (writes have no effect) meaning that the values within this register should be hard-coded with the appropriate values and must not change from their hard-coded values.

## Return to Summary Table

Table 14-5733. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0000h         |

## Figure 14-2845. PSC\_PID Name Register

| 31     | 30     | 29    | 28    | 27    | 26    | 25    | 24    |
|--------|--------|-------|-------|-------|-------|-------|-------|
| SCHEME | SCHEME | BU    | BU    | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 1h     | 1h     | 0h    | 0h    | 482h  | 482h  | 482h  | 482h  |
| 23     | 22     | 21    | 20    | 19    | 18    | 17    | 16    |
| FUNC   | FUNC   | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 482h   | 482h   | 482h  | 482h  | 482h  | 482h  | 482h  | 482h  |
| 15     | 14     | 13    | 12    | 11    | 10    | 9     | 8     |
|        |        | RTL   |       |       |       | MAJOR |       |
|        |        | R     |       |       |       | R     |       |
|        |        | 0h    |       |       |       | 2h    |       |
| 7      | 6      | 5     | 4     | 3     | 2     | 1     | 0     |
| CUSTOM | CUSTOM | MINOR | MINOR | MINOR | MINOR | MINOR | MINOR |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 0h     | 0h     | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-5734. PSC\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                      |
|-------|---------|--------|---------|----------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: chip_rst.chip_1_rst_n                          |
| 29:28 | BU      | R      | 0h      | Business Unit Reset Source: chip_rst.chip_1_rst_n                                |
| 27:16 | FUNC    | R      | 482h    | Module ID Reset Source: chip_rst.chip_1_rst_n                                    |
| 15:11 | RTL     | R      | 0h      | RTL revision. Will vary depending on release Reset Source: chip_rst.chip_1_rst_n |
| 10:8  | MAJOR   | R      | 2h      | Major revision Reset Source: chip_rst.chip_1_rst_n                               |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: chip_rst.chip_1_rst_n                                       |
| 5:0   | MINOR   | R      | 0h      | Minor revision Reset Source: chip_rst.chip_1_rst_n                               |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.1.2.2 PSC\_GBLCTL Register

## 14.2.2.1.2.2.1 PSC\_GBLCTL Register (Offset = 10h) [reset = 0h]

This register contains global control to PSC.

Return to Summary Table

## Table 14-5735. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0010h         |

## Figure 14-2846. PSC\_GBLCTL Name Register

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
| IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-5736. PSC\_GBLCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                    |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                       |
| 15:8  | IO_ANA_CTL | R      | 0h      | General purpose IO/Analog PowerDown control. Directly drives io_ana_pdctl_po[7:0] outputs. Reset Source: chip_rst.chip_1_rst_n |
| 7:0   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                       |

## 14.2.2.1.2.3 PSC\_GBLSTAT Register

## 14.2.2.1.2.3.1 PSC\_GBLSTAT Register (Offset = 14h) [reset = 0h]

This register shows the PSC global status.

Return to Summary Table

## Table 14-5737. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0014h         |

## Figure 14-2847. PSC\_GBLSTAT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED   | RESERVED   | RESERVED   | RESERVED   |            | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX |
| NONE       | NONE       | NONE       | NONE       |            | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         |            | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | OVRIDE     |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-5738. PSC\_GBLSTAT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                  |
|-------|------------|--------|---------|--------------------------------------------------------------|
| 31:28 | RESERVED   | NONE   | 0h      | Reserved                                                     |
| 27:16 | EF_SMRFLEX | R      | 0h      | Smart reflex class0 bits Reset Source: chip_rst.chip_1_rst_n |
| 15:1  | RESERVED   | NONE   | 0h      | Reserved                                                     |
| 0     | OVRIDE     | R      | 0h      | PSC Override Status Reset Source: chip_rst.chip_1_rst_n      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.1.2.4 PSC\_INTEVAL Register

## 14.2.2.1.2.4.1 PSC\_INTEVAL Register (Offset = 18h) [reset = 0h]

This register has no storage. Read from this register returns 0.

Return to Summary Table

## Table 14-5739. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0018h         |

## Figure 14-2848. PSC\_INTEVAL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|          | RESERVED | RESERVED |          | GOSET    | EPCSET   | ERRSET   | RESERVED |
|          | NONE     | NONE     |          | W        | W        | W        | NONE     |
|          | 0h       | 0h       |          | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
|          |          | RESERVED |          |          | EPCEV    | ERREV    | ALLEV    |
|          |          | NONE     |          |          | W        | W        | W        |
|          |          | 0h       |          |          | 0h       | 0h       | 0h       |

## Table 14-5740. PSC\_INTEVAL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                   |
| 19    | GOSET    | W      | 0h      | GOSTAT Interrupt Set Reset Source: chip_rst.chip_1_rst_n                                                                   |
| 18    | EPCSET   | W      | 0h      | External Power Control Interrupt Set Reset Source: chip_rst.chip_1_rst_n                                                   |
| 17    | ERRSET   | W      | 0h      | Combined Interrupt Set Reset Source: chip_rst.chip_1_rst_n                                                                 |
| 16:3  | RESERVED | NONE   | 0h      | Reserved                                                                                                                   |
| 2     | EPCEV    | W      | 0h      | External Power Control Interrupt Set Reset Source: chip_rst.chip_1_rst_n                                                   |
| 1     | ERREV    | W      | 0h      | Re_evaluate Error Interrupt Reset Source: chip_rst.chip_1_rst_n                                                            |
| 0     | ALLEV    | W      | 0h      | Re_evaluate combined PSC interrupt Reset Source: chip_rst.chip_1_rst_n 1 Re-evaluate the combined PSC interrupt PSC_ALLINT |

## 14.2.2.1.2.5 PSC\_MERRPR\_j Register

## 14.2.2.1.2.5.1 PSC\_MERRPR\_j Register (Offset = 40h) [reset = 0h]

This register records pending error conditions for all modules. Each bit represents one module (index 0 for modules 0-31, index 1 for modules 32-63, etc.).

Return to Summary Table

Table 14-5741. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSC0            | 0040 0040h + formula |

## Figure 14-2849. PSC\_MERRPR\_j Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| M    | M    | M    | M    | M    | M    | M    | M    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| M    | M    | M    | M    | M    | M    | M    | M    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| M    | M    | M    | M    | M    | M    | M    | M    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| M    | M    | M    | M    | M    | M    | M    | M    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5742. PSC\_MERRPR\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                           |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------|
| 31:0  | M       | R      | 0h      | Records pending error conditions. Each bit n represents a module. Reset Source: chip_rst.chip_1_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.1.2.6 PSC\_MERRCR\_j Register

## 14.2.2.1.2.6.1 PSC\_MERRCR\_j Register (Offset = 50h) [reset = 0h]

This register has no storage. Read from this register returns 0. Each bit represents one module (index 0 for modules 0-31, index 1 for modules 32-63, etc.).

Return to Summary Table

Table 14-5743. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSC0            | 0040 0050h + formula |

## Figure 14-2850. PSC\_MERRCR\_j Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| M    | M    | M    | M    | M    | M    | M    | M    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| M    | M    | M    | M    | M    | M    | M    | M    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| M    | M    | M    | M    | M    | M    | M    | M    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| M    | M    | M    | M    | M    | M    | M    | M    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5744. PSC\_MERRCR\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------|
| 31:0  | M       | W1TC   | 0h      | Write of 1 clears the corresponding MERRPR bit. Reset Source: chip_rst.chip_1_rst_n |

## 14.2.2.1.2.7 PSC\_PERRPR Register

## 14.2.2.1.2.7.1 PSC\_PERRPR Register (Offset = 60h) [reset = 0h]

This register records pending error conditions for each power domain. Each bit represents one domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5745. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0060h         |

## Figure 14-2851. PSC\_PERRPR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| P    | P    | P    | P    | P    | P    | P    | P    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5746. PSC\_PERRPR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                               |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------|
| 31:0  | P       | R      | 0h      | Power Domain n Error Condition. Each bit n represents a power domain. Reset Source: chip_rst.chip_1_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.1.2.8 PSC\_PERRCR Register

## 14.2.2.1.2.8.1 PSC\_PERRCR Register (Offset = 68h) [reset = 0h]

This register has no storage. Read from this register returns 0. Each bit represents one domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5747. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0068h         |

## Figure 14-2852. PSC\_PERRCR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| P    | P    | P    | P    | P    | P    | P    | P    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| P    | P    | P    | P    | P    | P    | P    | P    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5748. PSC\_PERRCR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------|
| 31:0  | P       | W1TC   | 0h      | Write of 1 clears the corresponding PERRPR bit. Reset Source: chip_rst.chip_1_rst_n |

## 14.2.2.1.2.9 PSC\_EPCPR Register

## 14.2.2.1.2.9.1 PSC\_EPCPR Register (Offset = 70h) [reset = 0h]

This register records pending external power control conditions. Each bit represents one domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5749. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0070h         |

## Figure 14-2853. PSC\_EPCPR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5750. PSC\_EPCPR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                        |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------|
| 31:0  | EPC     | R      | 0h      | External Power Control Intervention Request for Power Domain n Reset Source: chip_rst.chip_1_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.1.2.10 PSC\_EPCCR Register

## 14.2.2.1.2.10.1 PSC\_EPCCR Register (Offset = 78h) [reset = 0h]

This register has no storage. Read from this register returns 0. Each bit represents one domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5751. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0078h         |

## Figure 14-2854. PSC\_EPCCR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5752. PSC\_EPCCR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                       |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------|
| 31:0  | EPC     | W1TC   | 0h      | Write of 1 clears the corresponding EPCPR bit Reset Source: chip_rst.chip_1_rst_n |

## 14.2.2.1.2.11 PSC\_RAILSTAT Register

## 14.2.2.1.2.11.1 PSC\_RAILSTAT Register (Offset = 100h) [reset = 0h]

This register is a read-only and shows the current rail requestor whose request is being granted and the current value of the counter associated with this requestor.

Return to Summary Table

Table 14-5753. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0100h         |

## Figure 14-2855. PSC\_RAILSTAT Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
|          | RESERVED |          |          |          | RAILNUM  |          |          |
|          | NONE     |          |          |          | R        |          |          |
|          | 0h       |          |          |          | 0h       |          |          |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RAILCNT  | RAILCNT  | RAILCNT  | RAILCNT  | RAILCNT  | RAILCNT  | RAILCNT  | RAILCNT  |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5754. PSC\_RAILSTAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                  |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------|
| 31:29 | RESERVED | NONE   | 0h      | Reserved                                                                                     |
| 28:24 | RAILNUM  | R      | 0h      | Indicates Current Rail Requestor being processed by GPSC Reset Source: chip_rst.chip_1_rst_n |
| 23:8  | RESERVED | NONE   | 0h      | Reserved                                                                                     |
| 7:0   | RAILCNT  | R      | 0h      | Indicates the current rail counter value Reset Source: chip_rst.chip_1_rst_n                 |

<!-- image -->

<!-- image -->

## 14.2.2.1.2.12 PSC\_RAILCTL Register

## 14.2.2.1.2.12.1 PSC\_RAILCTL Register (Offset = 104h) [reset = 0h]

This register is user programmable. It holds the counter values for rail counter. User can select one of the two counter values to be used for each power domain (see RAILSEL register).

Return to Summary Table

Table 14-5755. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0104h         |

## Figure 14-2856. PSC\_RAILCTL Name Register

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
| RAILCTR1 | RAILCTR1 | RAILCTR1 | RAILCTR1 | RAILCTR1 | RAILCTR1 | RAILCTR1 | RAILCTR1 |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RAILCTR0 | RAILCTR0 | RAILCTR0 | RAILCTR0 | RAILCTR0 | RAILCTR0 | RAILCTR0 | RAILCTR0 |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |

## Table 14-5756. PSC\_RAILCTL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                              |
|-------|----------|--------|---------|----------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                 |
| 15:8  | RAILCTR1 | R/W    | X       | Rail Counter Value 1 Reset Source: chip_rst.chip_1_rst_n |
| 7:0   | RAILCTR0 | R/W    | X       | Rail Counter Value 0 Reset Source: chip_rst.chip_1_rst_n |

## 14.2.2.1.2.13 PSC\_RAILSEL Register

## 14.2.2.1.2.13.1 PSC\_RAILSEL Register (Offset = 108h) [reset = 0h]

User can use this register to select the counter value (RAILCTL) for each power domain.

Return to Summary Table

## Table 14-5757. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0108h         |

## Figure 14-2857. PSC\_RAILSEL Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| P    | P    | P    | P    | P    | P    | P    | P    |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| X    | X    | X    | X    | X    | X    | X    | X    |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| X    | X    | X    | X    | X    | X    | X    | X    |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| X    | X    | X    | X    | X    | X    | X    | X    |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| X    | X    | X    | X    | X    | X    | X    | X    |

## Table 14-5758. PSC\_RAILSEL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                              |
|-------|---------|--------|---------|--------------------------------------------------------------------------|
| 31:0  | P       | R/W    | X       | Rail Counter Select for Power Domain Reset Source: chip_rst.chip_1_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.1.2.14 PSC\_PTCMD Register

## 14.2.2.1.2.14.1 PSC\_PTCMD Register (Offset = 120h) [reset = 0h]

This is a pseudo-command register with no actual storage. Reads return 0. One bit for each power domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5759. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0120h         |

## Figure 14-2858. PSC\_PTCMD Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| GO   | GO   | GO   | GO   | GO   | GO   | GO   | GO   |
| W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| GO   | GO   | GO   | GO   | GO   | GO   | GO   | GO   |
| W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| GO   | GO   | GO   | GO   | GO   | GO   | GO   | GO   |
| W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| GO   | GO   | GO   | GO   | GO   | GO   | GO   | GO   |
| W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5760. PSC\_PTCMD Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | GO      | W1TS   | 0h      | Power Domain n GO Transition Reset Source: chip_rst.chip_1_rst_n 1 Sets corresponding PTSTAT.GOSTAT field which causes PSC hardware to evaluate PDCTL.NEXT and MDCTL.NEXT for this domain. |

## 14.2.2.1.2.15 PSC\_PTSTAT Register

## 14.2.2.1.2.15.1 PSC\_PTSTAT Register (Offset = 128h) [reset = 0h]

This is a status register. One bit for each power domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5761. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0            | 0040 0128h         |

## Figure 14-2859. PSC\_PTSTAT Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-5762. PSC\_PTSTAT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | GOSTAT  | R      | 0h      | Power Domain n Transition Command Status Reset Source: chip_rst.chip_1_rst_n 1 Power Domain Transition in progress. Either the power domain is transitioning, or modules on this domain are transitioning. |

<!-- image -->

<!-- image -->

## 14.2.2.1.2.16 PSC\_PDSTAT\_j Register

## 14.2.2.1.2.16.1 PSC\_PDSTAT\_j Register (Offset = 200h) [reset = 0h]

This is a status register. One register per power domain. Each register contains the status for the given power domain.

Return to Summary Table

Table 14-5763. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSC0            | 0040 0200h + formula |

## Figure 14-2860. PSC\_PDSTAT\_j Name Register

| 31              | 30       | 29       | 28         | 27       | 26       | 25          | 24       |
|-----------------|----------|----------|------------|----------|----------|-------------|----------|
| RESERVED        | RESERVED | RESERVED | RESERVED   | RESERVED | RESERVED | RESERVED    | RESERVED |
| 22              | 22       | 22       | 22         | 22       | 22       | 22          | 22       |
| 21              | 21       | 21       | 21         | 21       | 21       | 21          | 21       |
| 23 20           | 19       | 18       | 17 NONE 0h | 16       | RESERVED | 14          | 13       |
| 12              | 12       | 12       | 12         | 12       | 12       | 12          | 12       |
| 11              | 11       | 11       | 11         | 11       | 11       | 11          | 11       |
| 10              | 10       | 10       | 10         | 10       | 10       | 10          | 10       |
| 15 9            | 8        | RESERVED | PWRBAD     | PORDONE  | PORZ     | EMUIHB NONE | R        |
| R               | R        | R        | R          | R        | R        | 0h          | 0h       |
|                 |          |          |            | 0h       | 0h       | 0h          | 7        |
|                 |          |          |            | 6        | 5 0      | 4           | 3        |
| 2 RESERVED NONE | 1        | R        | 0h         | 0h       | STATE    |             |          |

## Table 14-5764. PSC\_PDSTAT\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------|
| 31:12 | RESERVED | NONE   | 0h      | Reserved                                                                            |
| 11    | EMUIHB   | R      | 0h      | Emulation Alters Domain State Reset Source: chip_rst.chip_1_rst_n                   |
| 10    | PWRBAD   | R      | 0h      | Power Bad error Reset Source: chip_rst.chip_1_rst_n                                 |
| 9     | PORDONE  | R      | 0h      | POR Done Input Status Reset Source: chip_rst.chip_1_rst_n                           |
| 8     | PORZ     | R      | 0h      | PORz output actual status Reset Source: chip_rst.chip_1_rst_n                       |
| 7:5   | RESERVED | NONE   | 0h      | Reserved                                                                            |
| 4:0   | STATE    | R      | 0h      | Current Power Domain State Reset Source: chip_rst.chip_1_rst_n 1 Power domain is on |

## 14.2.2.1.2.17 PSC\_PDCTL\_j Register

## 14.2.2.1.2.17.1 PSC\_PDCTL\_j Register (Offset = 300h) [reset = 0h]

This is a control register. One register per power domain.

Return to Summary Table

Table 14-5765. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSC0            | 0040 0300h + formula |

## Figure 14-2861. PSC\_PDCTL\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| FORCE    | RESERVED | PWRSW    | ISO      | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W      | NONE     | R/W      | R/W      | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| WAKECNT  | WAKECNT  | WAKECNT  | WAKECNT  | WAKECNT  | WAKECNT  | WAKECNT  | WAKECNT  |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | PDMODE   | PDMODE   | PDMODE   | RESERVED | RESERVED | EMUIHBIE | EPCGOOD  |
| NONE     | R/W      | R/W      | R/W      | NONE     | NONE     | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | NEXT     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5766. PSC\_PDCTL\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------|
| 31    | FORCE    | R/W    | 0h      | Force Bit Reset Source: chip_rst.chip_1_rst_n                     |
| 30    | RESERVED | NONE   | 0h      | Reserved                                                          |
| 29    | PWRSW    | R/W    | 0h      | Power shorting Switch Control Reset Source: chip_rst.chip_1_rst_n |
| 28    | ISO      | R/W    | 0h      | Isolation Cell control Reset Source: chip_rst.chip_1_rst_n        |
| 27:24 | RESERVED | NONE   | 0h      | Reserved                                                          |
| 23:16 | WAKECNT  | R/W    | 0h      | RAM wake count delay value Reset Source: chip_rst.chip_1_rst_n    |
| 15    | RESERVED | NONE   | 0h      | Reserved                                                          |

<!-- image -->

<!-- image -->

## Table 14-5766. PSC\_PDCTL\_j Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                     |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 14:12 | PDMODE   | R/W    | 0h      | Power Down mode Reset Source: chip_rst.chip_1_rst_n 8 Core Retention, RAM Array Off, RAM Periphery Off 9 Core Retention, RAM Array Retention, RAM Periphery Off 10 Core On, RAM Array Retention, RAM Periphery Off 11 Core On, RAM Array Retention, RAM Periphery On 15 Core On, RAM Array On, RAM Periphery On |
| 11:10 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                        |
| 9     | EMUIHBIE | R/W    | 0h      | Emulation alters domain state Reset Source: chip_rst.chip_1_rst_n 1 Interrupt enabled                                                                                                                                                                                                                           |
| 8     | EPCGOOD  | R/W    | 0h      | External Power Control Power Good Indication Reset Source: chip_rst.chip_1_rst_n                                                                                                                                                                                                                                |
| 7:1   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                        |
| 0     | NEXT     | R/W    | 0h      | User_Desired Next Power Domain State Reset Source: chip_rst.chip_1_rst_n 1 On                                                                                                                                                                                                                                   |

## 14.2.2.1.2.18 PSC\_PDCFG\_j Register

## 14.2.2.1.2.18.1 PSC\_PDCFG\_j Register (Offset = 400h) [reset = 0h]

This is a status register. It shows PSC settings for easy debug.

Return to Summary Table

## Table 14-5767. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSC0            | 0040 0400h + formula |

## Figure 14-2862. PSC\_PDCFG\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25        | 24       |
|----------|----------|----------|----------|----------|----------|-----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17        | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9         | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1         | 0        |
|          | RESERVED |          |          | ICEPICK  | RESERVED | MEMSLPKWK | ALWAYSON |
|          | NONE     |          |          | R        | NONE     | R         | R        |
|          | 0h       |          |          | 0h       | 0h       | 0h        | 0h       |

## Table 14-5768. PSC\_PDCFG\_j Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                 |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                    |
| 3     | ICEPICK   | R      | 0h      | Icepick support Reset Source: chip_rst.chip_1_rst_n 1 This domain has IcePick support because one or more of its LPSCs have IcePick support |
| 2     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                    |
| 1     | MEMSLPKWK | R      | 0h      | Memory sleep-wake domain Reset Source: chip_rst.chip_1_rst_n                                                                                |
| 0     | ALWAYSON  | R      | 0h      | Always on power domain Reset Source: chip_rst.chip_1_rst_n 1 This domain is an AlwaysON power domain                                        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.1.2.19 PSC\_MDCFG\_j Register

## 14.2.2.1.2.19.1 PSC\_MDCFG\_j Register (Offset = 600h) [reset = 0h]

This is a constant register showing some PSC settings for easy debug. This register is read only.

Return to Summary Table

## Table 14-5769. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSC0            | 0040 0600h + formula |

## Figure 14-2863. PSC\_MDCFG\_j Name Register

| 31             | 30                    | 29       | 28       | 27             | 26       | 25         | 24            |
|----------------|-----------------------|----------|----------|----------------|----------|------------|---------------|
| RESERVED       | RESERVED              | RESERVED | RESERVED | RESERVED       | RESERVED | RESERVED   | RESERVED      |
| 22             | 22                    | 22       | 22       | 22             | 22       | 22         | 22            |
| 21             | 21                    | 21       | 21       | 21             | 21       | 21         | 21            |
| 20             | 23 19 NONE 0h         | 18       | 17       | 16 PWRDOM R 0h | RESERVED | 15 12      | 14            |
| 13             | 13                    | 13       |          |                |          |            |               |
|                |                       |          | 11       | 11             | 11       | 11         | 11            |
| 10             | 10                    | 10       | 9        | 9              | 9        | 9          | 9             |
| 8              | AUTOONLY              | RESETISO | NEXTLOCK | ASYNC          | ICEPICK  | PERMDIS    | PLLHANDSHA KE |
| NUMSCRDISB ALE | R                     | R        | R        | R              | R        | R          | R             |
| R              | 0h                    | 0h       | 0h       | 0h             | 0h       | 0h         | 0h            |
| 0h             | 7                     | 6        | 5        | 4              | 3        | 2          | 1             |
| 0              | NUMSCRDISBALE R 0h 0h | 0h       |          | NUMCLK R       |          | NUMCLKEN R |               |

## Table 14-5770. PSC\_MDCFG\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                   |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------|
| 31:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                      |
| 20:16 | PWRDOM   | R      | 0h      | Indicates which power domain this module belongs to Reset Source: chip_rst.chip_1_rst_n                                       |
| 15    | AUTOONLY | R      | 0h      | 0: This LPSC supports all modes, 1: This LPSC supports Enable, AutoSleep or AutoWake only Reset Source: chip_rst.chip_1_rst_n |
| 14    | RESETISO | R      | 0h      | 0: This LPSC does not support Reset Isolation, 1: This LPSC supports Reset Isolation Reset Source: chip_rst.chip_1_rst_n      |
| 13    | NEXTLOCK | R      | 0h      | 0: MDCTL.NEXT field is writable, 1: MDCTL.NEXT field is locked Reset Source: chip_rst.chip_1_rst_n                            |
| 12    | ASYNC    | R      | 0h      | Async Lpsc Reset Source: chip_rst.chip_1_rst_n                                                                                |
| 11    | ICEPICK  | R      | 0h      | IcePick support Reset Source: chip_rst.chip_1_rst_n                                                                           |
| 10    | PERMDIS  | R      | 0h      | Permanently disable Reset Source: chip_rst.chip_1_rst_n                                                                       |

<!-- image -->

## Table 14-5770. PSC\_MDCFG\_j Register Field Descriptions (continued)

| Bit   | Field         | Type   | Reset   | Description                                                                               |
|-------|---------------|--------|---------|-------------------------------------------------------------------------------------------|
| 9     | PLLHANDSHAKE  | R      | 0h      | RTL parameter PLL_HANDSHAKE Reset Source: chip_rst.chip_1_rst_n                           |
| 8:6   | NUMSCRDISBALE | R      | 0h      | Number of PWR_SCR_DISABLE interfaces required on LPSC Reset Source: chip_rst.chip_1_rst_n |
| 5:3   | NUMCLKEN      | R      | 0h      | Number of PWR_CLK_EN interfaces required on LPSC Reset Source: chip_rst.chip_1_rst_n      |
| 2:0   | NUMCLK        | R      | 0h      | Number of PWR_CLKSTOP interfaces required on LPSC Reset Source: chip_rst.chip_1_rst_n     |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.1.2.20 PSC\_MDSTAT\_j Register

## 14.2.2.1.2.20.1 PSC\_MDSTAT\_j Register (Offset = 800h) [reset = 0h]

This register shows the status of each module. Requires one register per module on the device.

Return to Summary Table

## Table 14-5771. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSC0            | 0040 0800h + formula |

## Figure 14-2864. PSC\_MDSTAT\_j Name Register

| 31       | 30          | 29       | 28       | 27       | 26       | 25            | 24       |
|----------|-------------|----------|----------|----------|----------|---------------|----------|
| RESERVED | RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED |
| 22       | 22          | 22       | 22       | 22       | 22       | 22            | 22       |
| 21       | 21          | 21       | 21       | 21       | 21       | 21            | 21       |
| 23 20    | 19          | 18       | 17       | 16       | RESERVED | EMUIHB EMURST | NONE     |
| R        | 0h          | R        | R        | R        | R        | R             | 0h       |
|          |             |          |          |          |          | 0h            | 15       |
| 14       | 13          | 14       | 14       | 14       | 14       |               | 12       |
| 11       | 10 RESERVED | 9        | 8        | MCKOUT   | MRSTDONE | MRSTZ         | LRSTDONE |
| LRSTZ    | NONE        | LRSTZ    | R        | R        | R        | R             | R        |
| 0h       | 0h          | 0h       | X        | X        | X        | X             | 7        |
| 6        | 6           | 6        | 5        | 4        | 3        | 2             | 1        |
| 0        |             |          |          |          |          |               |          |

## Table 14-5772. PSC\_MDSTAT\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                      |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:18 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                         |
| 17    | EMUIHB   | R      | 0h      | Emulation Alters Module State. Inhibits Module Inactive or Force Module Active. Reset Source: chip_rst.chip_1_rst_n 1 Emulation alters user-desired module state |
| 16    | EMURST   | R      | 0h      | Emulation Alters Reset Reset Source: chip_rst.chip_1_rst_n 1 Emulation has altered module reset to be different from what user desires                           |
| 15:13 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                         |
| 12    | MCKOUT   | R      | 0h      | Actual modclk output to module Reset Source: chip_rst.chip_1_rst_n 1 modclk on                                                                                   |
| 11    | MRSTDONE | R      | X       | Module reset initialization done status Reset Source: chip_rst.chip_1_rst_n 1 module reset initialization done                                                   |

<!-- image -->

## Table 14-5772. PSC\_MDSTAT\_j Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 10    | MRSTZ    | R      | X       | Module reset actual status Reset Source: chip_rst.chip_1_rst_n 1 module reset modrst_po* de-asserted                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 9     | LRSTDONE | R      | X       | Module local reset initialization done status Reset Source: chip_rst.chip_1_rst_n 1 local reset initialization done                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 8     | LRSTZ    | R      | X       | Module local reset actual status Reset Source: chip_rst.chip_1_rst_n 1 local reset mod_lrst_po* de-asserted                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 7:6   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 5:0   | STATE    | R      | X       | These bits indicate the current module state Values 0x0 - 0x5 = Key States Values 0x21 - 0x2B = Transitional States Other Values = Reserved Reset Source: chip_rst.chip_1_rst_n 0 SwRstDisable 1 SyncRst 2 Disable 3 Enable 4 AutoSleep 5 AutoWake 33 Disable Clk On 34 Disable In-Prog (waiting for clkstop_ack = 1) 35 Retry Disable (new vbus_req, retry--give clkstop_req = 1 again) 36 Enable In-Prog 37 Sleep In-Prog 38 ClockOn (from SwRstDisable to SyncRst) 39 ClockOff (from SyncRst to SwRstDisable) 40 ClockOn (from Disable to DisableClkOn) 41 ClockOff (from DisableClkOn to Disable) 42 ClockOn (from AutoSleep/Wake to Sleep In- Prog) 43 ClockOff (from DisableClkOn or Sleep In- Prog to AutoSleep/Wake) OTHER Reserved |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.1.2.21 PSC\_MDCTL\_j Register

## 14.2.2.1.2.21.1 PSC\_MDCTL\_j Register (Offset = A00h) [reset = 0h]

This register provides specific control for the individual module. One register per module on the device.

Return to Summary Table

## Table 14-5773. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSC0            | 0040 0A00h + formula |

## Figure 14-2865. PSC\_MDCTL\_j Name Register

| 31       | 30       | 29       | 28       | 27          | 26       | 25       | 24       |
|----------|----------|----------|----------|-------------|----------|----------|----------|
| FORCE    | RESERVED | RESERVED | RESERVED | RESERVED    | RESERVED | RESERVED | RESERVED |
| R/W      | NONE     | NONE     | NONE     | NONE        | NONE     | NONE     | NONE     |
| X        | 0h       | 0h       | 0h       | 0h          | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19          | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED    | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE        | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h          | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11          | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESETISO | BLKCHIP1RST | EMUIHBIE | EMURSTIE | LRSTZ    |
| NONE     | NONE     | NONE     | R/W      | R/W         | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h          | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3           | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | NEXT     | NEXT        | NEXT     | NEXT     | NEXT     |
| NONE     | NONE     | NONE     | R/W      | R/W         | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h          | 0h       | 0h       | 0h       |

## Table 14-5774. PSC\_MDCTL\_j Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                             |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------|
| 31    | FORCE       | R/W    | X       | Force Bit Reset Source: chip_rst.chip_1_rst_n 1 Force                                                                                   |
| 30:13 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                |
| 12    | RESETISO    | R/W    | 0h      | Reset Isolation Reset Source: chip_rst.chip_1_rst_n 1 Enable reset isolation                                                            |
| 11    | BLKCHIP1RST | R/W    | 0h      | Block Chip_1_Reset Reset Source: chip_rst.chip_1_rst_n                                                                                  |
| 10    | EMUIHBIE    | R/W    | 0h      | Emulation Alters Module State. Inhibits Module Inactive or Force Module Active. Reset Source: chip_rst.chip_1_rst_n 1 Interrupt enabled |
| 9     | EMURSTIE    | R/W    | 0h      | Emulation Alter Reset Interrupt Enable Reset Source: chip_rst.chip_1_rst_n 1 Interrupt enabled                                          |

<!-- image -->

## Table 14-5774. PSC\_MDCTL\_j Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | LRSTZ    | R/W    | 0h      | Module local reset control Reset Source: chip_rst.chip_1_rst_n 1 de-assert local reset                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 7:5   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 4:0   | NEXT     | R/W    | 0h      | Module Next State Only key states can be selected in this field. If a Reserved value is programmed into MDCTL.NEXT, hardware will internally force the state to SwRstDisable. If MDCFG.PERMDIS = 1, the module must remain in SwRstDisable after hardware places it in SwRstDisable state. The user is allowed to write this field but hardware ignores this field and always passes along MDCTL.NEXT = SwRstDisable. Reset Source: chip_rst.chip_1_rst_n 0 SwRstDisable 1 SyncRst 2 Disable 3 Enable 4 AutoSleep 5 AutoWake OTHER Reserved |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.2.2.2 PSC\_FW\_0

PSC\_FW\_0 14.2.2.2.1 PSC\_FW\_0 Summaries

## PSC\_FW\_0 Summaries

Table 14-5775. CBASS\_FW Registers, Base Address=4502 0000h, Length=1024

| Offset   |   Length | Register Name                       | PSC0_FW_0 Physical Address   |
|----------|----------|-------------------------------------|------------------------------|
| 0h       |       32 | CBASS_FW_REGION_0_CH_0_CONTROL      | 4502 0000h                   |
| 4h       |       32 | CBASS_FW_REGION_0_CH_0_PERMISSION_0 | 4502 0004h                   |
| 8h       |       32 | CBASS_FW_REGION_0_CH_0_PERMISSION_1 | 4502 0008h                   |
| Ch       |       32 | CBASS_FW_REGION_0_CH_0_PERMISSION_2 | 4502 000Ch                   |
| 20h      |       32 | CBASS_FW_REGION_1_CH_0_CONTROL      | 4502 0020h                   |
| 24h      |       32 | CBASS_FW_REGION_1_CH_0_PERMISSION_0 | 4502 0024h                   |
| 28h      |       32 | CBASS_FW_REGION_1_CH_0_PERMISSION_1 | 4502 0028h                   |
| 2Ch      |       32 | CBASS_FW_REGION_1_CH_0_PERMISSION_2 | 4502 002Ch                   |
| 40h      |       32 | CBASS_FW_REGION_2_CH_0_CONTROL      | 4502 0040h                   |
| 44h      |       32 | CBASS_FW_REGION_2_CH_0_PERMISSION_0 | 4502 0044h                   |
| 48h      |       32 | CBASS_FW_REGION_2_CH_0_PERMISSION_1 | 4502 0048h                   |
| 4Ch      |       32 | CBASS_FW_REGION_2_CH_0_PERMISSION_2 | 4502 004Ch                   |
| 60h      |       32 | CBASS_FW_REGION_3_CH_0_CONTROL      | 4502 0060h                   |
| 64h      |       32 | CBASS_FW_REGION_3_CH_0_PERMISSION_0 | 4502 0064h                   |
| 68h      |       32 | CBASS_FW_REGION_3_CH_0_PERMISSION_1 | 4502 0068h                   |
| 6Ch      |       32 | CBASS_FW_REGION_3_CH_0_PERMISSION_2 | 4502 006Ch                   |
| 80h      |       32 | CBASS_FW_REGION_4_CH_0_CONTROL      | 4502 0080h                   |
| 84h      |       32 | CBASS_FW_REGION_4_CH_0_PERMISSION_0 | 4502 0084h                   |
| 88h      |       32 | CBASS_FW_REGION_4_CH_0_PERMISSION_1 | 4502 0088h                   |
| 8Ch      |       32 | CBASS_FW_REGION_4_CH_0_PERMISSION_2 | 4502 008Ch                   |

Table 14-5776. CBASS\_GLB Registers, Base Address=45B0 9000h, Length=1024

| Offset   |   Length | Register Name                       | PSC0_FW_0 Physical Address   |
|----------|----------|-------------------------------------|------------------------------|
| 0h       |       32 | CBASS_GLB_PID                       | 45B0 9000h                   |
| 4h       |       32 | CBASS_GLB_DESTINATION_ID            | 45B0 9004h                   |
| 20h      |       32 | CBASS_GLB_EXCEPTION_LOGGING_CONTROL | 45B0 9020h                   |
| 24h      |       32 | CBASS_GLB_EXCEPTION_LOGGING_HEADER0 | 45B0 9024h                   |
| 28h      |       32 | CBASS_GLB_EXCEPTION_LOGGING_HEADER1 | 45B0 9028h                   |
| 2Ch      |       32 | CBASS_GLB_EXCEPTION_LOGGING_DATA0   | 45B0 902Ch                   |
| 30h      |       32 | CBASS_GLB_EXCEPTION_LOGGING_DATA1   | 45B0 9030h                   |
| 34h      |       32 | CBASS_GLB_EXCEPTION_LOGGING_DATA2   | 45B0 9034h                   |
| 38h      |       32 | CBASS_GLB_EXCEPTION_LOGGING_DATA3   | 45B0 9038h                   |
| 40h      |       32 | CBASS_GLB_EXCEPTION_PEND_SET        | 45B0 9040h                   |
| 44h      |       32 | CBASS_GLB_EXCEPTION_PEND_CLEAR      | 45B0 9044h                   |

14.2.2.2.2 PSC\_FW\_0 Registers

PSC\_FW\_0 Registers

## 14.2.2.2.2.1 CBASS\_FW\_REGION\_0\_CH\_0\_CONTROL Register

## 14.2.2.2.2.1.1 CBASS\_FW\_REGION\_0\_CH\_0\_CONTROL Register (Offset = 0h) [reset = 0h]

The FW Region 0 Channel 0 Control Register defines the control fields for the target slv0.slv region 0 channel 0 firewall.

Return to Summary Table

Table 14-5777. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0000h         |

## Figure 14-2866. CBASS\_FW\_REGION\_0\_CH\_0\_CONTROL Name Register

| 31        | 30       | 29         | 28                         | 27       | 26       | 25       | 24       |
|-----------|----------|------------|----------------------------|----------|----------|----------|----------|
| RESERVED  | RESERVED | RESERVED   | RESERVED                   | RESERVED | RESERVED | RESERVED | RESERVED |
| 22        | 22       | 22         | 22                         | 22       | 22       | 22       | 22       |
| 21        | 21       | 21         | 21                         | 21       | 21       | 21       | 21       |
| 23 20     | 19       | 18 NONE 0h | 17                         | 16       | RESERVED | 14       | 13       |
| 12        | 12       | 12         | 12                         | 12       | 12       | 12       | 12       |
| 11        | 11       | 11         | 11                         | 11       | 11       | 11       | 11       |
| 10        | 10       | 10         | 10                         | 10       | 10       | 10       | 10       |
| 15 9      | 8        | RESERVED   | CACHE_MODE RESERVED R/W 0h | NONE     | NONE     | 0h       | 0h       |
| 7         | 7        | 7          | 7                          | 7        | 7        | 6        | 5        |
| 4         | 4        | 4          | 4                          | 4        | 4        | 3        | 2        |
| 1         | 1        | 1          | 1                          | 1        | 1        | 0        | RESERVED |
| LOCK NONE | ENABLE   | R/W1TS     | R/W                        | 0h       | 0h       | 0h       |          |

## Table 14-5778. CBASS\_FW\_REGION\_0\_CH\_0\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                      |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                         |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: main_mod_g_rst_n |
| 8:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                         |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: main_mod_g_rst_n                                           |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: main_mod_g_rst_n                                            |

<!-- image -->

<!-- image -->

## 14.2.2.2.2.2 CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_0 Register

## 14.2.2.2.2.2.1 CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_0 Register (Offset = 4h) [reset = 0h]

The FW Region 0 Channel 0 Permission 0 Register defines the permissions for the target slv0.slv region 0 channel 0 firewall.

Return to Summary Table

Table 14-5779. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0004h         |

## Figure 14-2867. CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_0 Name Register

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

## Table 14-5780. CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

## Table 14-5780. CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

<!-- image -->

## 14.2.2.2.2.3 CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_1 Register

## 14.2.2.2.2.3.1 CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_1 Register (Offset = 8h) [reset = 0h]

The FW Region 0 Channel 0 Permission 1 Register defines the permissions for the target slv0.slv region 0 channel 0 firewall.

Return to Summary Table

Table 14-5781. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0008h         |

## Figure 14-2868. CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_1 Name Register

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

## Table 14-5782. CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

## Table 14-5782. CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

<!-- image -->

## 14.2.2.2.2.4 CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_2 Register

## 14.2.2.2.2.4.1 CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_2 Register (Offset = Ch) [reset = 0h]

The FW Region 0 Channel 0 Permission 2 Register defines the permissions for the target slv0.slv region 0 channel 0 firewall.

Return to Summary Table

Table 14-5783. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 000Ch         |

## Figure 14-2869. CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_2 Name Register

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

## Table 14-5784. CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

## Table 14-5784. CBASS\_FW\_REGION\_0\_CH\_0\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

<!-- image -->

## 14.2.2.2.2.5 CBASS\_FW\_REGION\_1\_CH\_0\_CONTROL Register

## 14.2.2.2.2.5.1 CBASS\_FW\_REGION\_1\_CH\_0\_CONTROL Register (Offset = 20h) [reset = 0h]

The FW Region 1 Channel 0 Control Register defines the control fields for the target slv0.slv region 1 channel 0 firewall.

Return to Summary Table

Table 14-5785. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0020h         |

## Figure 14-2870. CBASS\_FW\_REGION\_1\_CH\_0\_CONTROL Name Register

| 31        | 30       | 29         | 28                         | 27       | 26       | 25       | 24       |
|-----------|----------|------------|----------------------------|----------|----------|----------|----------|
| RESERVED  | RESERVED | RESERVED   | RESERVED                   | RESERVED | RESERVED | RESERVED | RESERVED |
| 22        | 22       | 22         | 22                         | 22       | 22       | 22       | 22       |
| 21        | 21       | 21         | 21                         | 21       | 21       | 21       | 21       |
| 23 20     | 19       | 18 NONE 0h | 17                         | 16       | RESERVED | 14       | 13       |
| 12        | 12       | 12         | 12                         | 12       | 12       | 12       | 12       |
| 11        | 11       | 11         | 11                         | 11       | 11       | 11       | 11       |
| 10        | 10       | 10         | 10                         | 10       | 10       | 10       | 10       |
| 15 9      | 8        | RESERVED   | CACHE_MODE RESERVED R/W 0h | NONE     | NONE     | 0h       | 0h       |
| 7         | 7        | 7          | 7                          | 7        | 7        | 6        | 5        |
| 4         | 4        | 4          | 4                          | 4        | 4        | 3        | 2        |
| 1         | 1        | 1          | 1                          | 1        | 1        | 0        | RESERVED |
| LOCK NONE | ENABLE   | R/W1TS     | R/W                        | 0h       | 0h       | 0h       |          |

## Table 14-5786. CBASS\_FW\_REGION\_1\_CH\_0\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                      |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                         |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: main_mod_g_rst_n |
| 8:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                         |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: main_mod_g_rst_n                                           |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: main_mod_g_rst_n                                            |

## 14.2.2.2.2.6 CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_0 Register

## 14.2.2.2.2.6.1 CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_0 Register (Offset = 24h) [reset = 0h]

The FW Region 1 Channel 0 Permission 0 Register defines the permissions for the target slv0.slv region 1 channel 0 firewall.

Return to Summary Table

Table 14-5787. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0024h         |

## Figure 14-2871. CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_0 Name Register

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

## Table 14-5788. CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-5788. CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

## 14.2.2.2.2.7 CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_1 Register

## 14.2.2.2.2.7.1 CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_1 Register (Offset = 28h) [reset = 0h]

The FW Region 1 Channel 0 Permission 1 Register defines the permissions for the target slv0.slv region 1 channel 0 firewall.

Return to Summary Table

Table 14-5789. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0028h         |

## Figure 14-2872. CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_1 Name Register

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

## Table 14-5790. CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-5790. CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

## 14.2.2.2.2.8 CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_2 Register

## 14.2.2.2.2.8.1 CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_2 Register (Offset = 2Ch) [reset = 0h]

The FW Region 1 Channel 0 Permission 2 Register defines the permissions for the target slv0.slv region 1 channel 0 firewall.

Return to Summary Table

Table 14-5791. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 002Ch         |

## Figure 14-2873. CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_2 Name Register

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

## Table 14-5792. CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-5792. CBASS\_FW\_REGION\_1\_CH\_0\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

## 14.2.2.2.2.9 CBASS\_FW\_REGION\_2\_CH\_0\_CONTROL Register

## 14.2.2.2.2.9.1 CBASS\_FW\_REGION\_2\_CH\_0\_CONTROL Register (Offset = 40h) [reset = 0h]

The FW Region 2 Channel 0 Control Register defines the control fields for the target slv0.slv region 2 channel 0 firewall.

Return to Summary Table

Table 14-5793. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0040h         |

## Figure 14-2874. CBASS\_FW\_REGION\_2\_CH\_0\_CONTROL Name Register

| 31        | 30       | 29         | 28                         | 27       | 26       | 25       | 24       |
|-----------|----------|------------|----------------------------|----------|----------|----------|----------|
| RESERVED  | RESERVED | RESERVED   | RESERVED                   | RESERVED | RESERVED | RESERVED | RESERVED |
| 22        | 22       | 22         | 22                         | 22       | 22       | 22       | 22       |
| 21        | 21       | 21         | 21                         | 21       | 21       | 21       | 21       |
| 23 20     | 19       | 18 NONE 0h | 17                         | 16       | RESERVED | 14       | 13       |
| 12        | 12       | 12         | 12                         | 12       | 12       | 12       | 12       |
| 11        | 11       | 11         | 11                         | 11       | 11       | 11       | 11       |
| 10        | 10       | 10         | 10                         | 10       | 10       | 10       | 10       |
| 15 9      | 8        | RESERVED   | CACHE_MODE RESERVED R/W 0h | NONE     | NONE     | 0h       | 0h       |
| 7         | 7        | 7          | 7                          | 7        | 7        | 6        | 5        |
| 4         | 4        | 4          | 4                          | 4        | 4        | 3        | 2        |
| 1         | 1        | 1          | 1                          | 1        | 1        | 0        | RESERVED |
| LOCK NONE | ENABLE   | R/W1TS     | R/W                        | 0h       | 0h       | 0h       |          |

## Table 14-5794. CBASS\_FW\_REGION\_2\_CH\_0\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                      |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                         |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: main_mod_g_rst_n |
| 8:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                         |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: main_mod_g_rst_n                                           |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: main_mod_g_rst_n                                            |

<!-- image -->

<!-- image -->

## 14.2.2.2.2.10 CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_0 Register

## 14.2.2.2.2.10.1 CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_0 Register (Offset = 44h) [reset = 0h]

The FW Region 2 Channel 0 Permission 0 Register defines the permissions for the target slv0.slv region 2 channel 0 firewall.

Return to Summary Table

Table 14-5795. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0044h         |

## Figure 14-2875. CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_0 Name Register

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

## Table 14-5796. CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

## Table 14-5796. CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

<!-- image -->

## 14.2.2.2.2.11 CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_1 Register

## 14.2.2.2.2.11.1 CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_1 Register (Offset = 48h) [reset = 0h]

The FW Region 2 Channel 0 Permission 1 Register defines the permissions for the target slv0.slv region 2 channel 0 firewall.

Return to Summary Table

Table 14-5797. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0048h         |

## Figure 14-2876. CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_1 Name Register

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

## Table 14-5798. CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

## Table 14-5798. CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

<!-- image -->

## 14.2.2.2.2.12 CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_2 Register

## 14.2.2.2.2.12.1 CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_2 Register (Offset = 4Ch) [reset = 0h]

The FW Region 2 Channel 0 Permission 2 Register defines the permissions for the target slv0.slv region 2 channel 0 firewall.

Return to Summary Table

Table 14-5799. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 004Ch         |

## Figure 14-2877. CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_2 Name Register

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

## Table 14-5800. CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

## Table 14-5800. CBASS\_FW\_REGION\_2\_CH\_0\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

<!-- image -->

## 14.2.2.2.2.13 CBASS\_FW\_REGION\_3\_CH\_0\_CONTROL Register

## 14.2.2.2.2.13.1 CBASS\_FW\_REGION\_3\_CH\_0\_CONTROL Register (Offset = 60h) [reset = 0h]

The FW Region 3 Channel 0 Control Register defines the control fields for the target slv0.slv region 3 channel 0 firewall.

Return to Summary Table

Table 14-5801. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0060h         |

## Figure 14-2878. CBASS\_FW\_REGION\_3\_CH\_0\_CONTROL Name Register

| 31        | 30       | 29         | 28                         | 27       | 26       | 25       | 24       |
|-----------|----------|------------|----------------------------|----------|----------|----------|----------|
| RESERVED  | RESERVED | RESERVED   | RESERVED                   | RESERVED | RESERVED | RESERVED | RESERVED |
| 22        | 22       | 22         | 22                         | 22       | 22       | 22       | 22       |
| 21        | 21       | 21         | 21                         | 21       | 21       | 21       | 21       |
| 23 20     | 19       | 18 NONE 0h | 17                         | 16       | RESERVED | 14       | 13       |
| 12        | 12       | 12         | 12                         | 12       | 12       | 12       | 12       |
| 11        | 11       | 11         | 11                         | 11       | 11       | 11       | 11       |
| 10        | 10       | 10         | 10                         | 10       | 10       | 10       | 10       |
| 15 9      | 8        | RESERVED   | CACHE_MODE RESERVED R/W 0h | NONE     | NONE     | 0h       | 0h       |
| 7         | 7        | 7          | 7                          | 7        | 7        | 6        | 5        |
| 4         | 4        | 4          | 4                          | 4        | 4        | 3        | 2        |
| 1         | 1        | 1          | 1                          | 1        | 1        | 0        | RESERVED |
| LOCK NONE | ENABLE   | R/W1TS     | R/W                        | 0h       | 0h       | 0h       |          |

## Table 14-5802. CBASS\_FW\_REGION\_3\_CH\_0\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                      |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                         |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: main_mod_g_rst_n |
| 8:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                         |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: main_mod_g_rst_n                                           |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: main_mod_g_rst_n                                            |

## 14.2.2.2.2.14 CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_0 Register

## 14.2.2.2.2.14.1 CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_0 Register (Offset = 64h) [reset = 0h]

The FW Region 3 Channel 0 Permission 0 Register defines the permissions for the target slv0.slv region 3 channel 0 firewall.

Return to Summary Table

Table 14-5803. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0064h         |

## Figure 14-2879. CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_0 Name Register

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

## Table 14-5804. CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-5804. CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

## 14.2.2.2.2.15 CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_1 Register

## 14.2.2.2.2.15.1 CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_1 Register (Offset = 68h) [reset = 0h]

The FW Region 3 Channel 0 Permission 1 Register defines the permissions for the target slv0.slv region 3 channel 0 firewall.

Return to Summary Table

Table 14-5805. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0068h         |

## Figure 14-2880. CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_1 Name Register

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

## Table 14-5806. CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-5806. CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

## 14.2.2.2.2.16 CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_2 Register

## 14.2.2.2.2.16.1 CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_2 Register (Offset = 6Ch) [reset = 0h]

The FW Region 3 Channel 0 Permission 2 Register defines the permissions for the target slv0.slv region 3 channel 0 firewall.

Return to Summary Table

Table 14-5807. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 006Ch         |

## Figure 14-2881. CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_2 Name Register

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

## Table 14-5808. CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

<!-- image -->

## Table 14-5808. CBASS\_FW\_REGION\_3\_CH\_0\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

## 14.2.2.2.2.17 CBASS\_FW\_REGION\_4\_CH\_0\_CONTROL Register

## 14.2.2.2.2.17.1 CBASS\_FW\_REGION\_4\_CH\_0\_CONTROL Register (Offset = 80h) [reset = 0h]

The FW Region 4 Channel 0 Control Register defines the control fields for the target slv0.slv region 4 channel 0 firewall.

Return to Summary Table

Table 14-5809. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0080h         |

## Figure 14-2882. CBASS\_FW\_REGION\_4\_CH\_0\_CONTROL Name Register

| 31        | 30       | 29         | 28                         | 27       | 26       | 25       | 24       |
|-----------|----------|------------|----------------------------|----------|----------|----------|----------|
| RESERVED  | RESERVED | RESERVED   | RESERVED                   | RESERVED | RESERVED | RESERVED | RESERVED |
| 22        | 22       | 22         | 22                         | 22       | 22       | 22       | 22       |
| 21        | 21       | 21         | 21                         | 21       | 21       | 21       | 21       |
| 23 20     | 19       | 18 NONE 0h | 17                         | 16       | RESERVED | 14       | 13       |
| 12        | 12       | 12         | 12                         | 12       | 12       | 12       | 12       |
| 11        | 11       | 11         | 11                         | 11       | 11       | 11       | 11       |
| 10        | 10       | 10         | 10                         | 10       | 10       | 10       | 10       |
| 15 9      | 8        | RESERVED   | CACHE_MODE RESERVED R/W 0h | NONE     | NONE     | 0h       | 0h       |
| 7         | 7        | 7          | 7                          | 7        | 7        | 6        | 5        |
| 4         | 4        | 4          | 4                          | 4        | 4        | 3        | 2        |
| 1         | 1        | 1          | 1                          | 1        | 1        | 0        | RESERVED |
| LOCK NONE | ENABLE   | R/W1TS     | R/W                        | 0h       | 0h       | 0h       |          |

## Table 14-5810. CBASS\_FW\_REGION\_4\_CH\_0\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                      |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                         |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: main_mod_g_rst_n |
| 8:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                         |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: main_mod_g_rst_n                                           |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: main_mod_g_rst_n                                            |

<!-- image -->

<!-- image -->

## 14.2.2.2.2.18 CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_0 Register

## 14.2.2.2.2.18.1 CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_0 Register (Offset = 84h) [reset = 0h]

The FW Region 4 Channel 0 Permission 0 Register defines the permissions for the target slv0.slv region 4 channel 0 firewall.

Return to Summary Table

Table 14-5811. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0084h         |

## Figure 14-2883. CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_0 Name Register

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

## Table 14-5812. CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

## Table 14-5812. CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

<!-- image -->

## 14.2.2.2.2.19 CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_1 Register

## 14.2.2.2.2.19.1 CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_1 Register (Offset = 88h) [reset = 0h]

The FW Region 4 Channel 0 Permission 1 Register defines the permissions for the target slv0.slv region 4 channel 0 firewall.

Return to Summary Table

Table 14-5813. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 0088h         |

## Figure 14-2884. CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_1 Name Register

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

## Table 14-5814. CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

## Table 14-5814. CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

<!-- image -->

## 14.2.2.2.2.20 CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_2 Register

## 14.2.2.2.2.20.1 CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_2 Register (Offset = 8Ch) [reset = 0h]

The FW Region 4 Channel 0 Permission 2 Register defines the permissions for the target slv0.slv region 4 channel 0 firewall.

Return to Summary Table

Table 14-5815. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 4502 008Ch         |

## Figure 14-2885. CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_2 Name Register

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

## Table 14-5816. CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                             |
|-------|------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: main_mod_g_rst_n                          |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: main_mod_g_rst_n           |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: main_mod_g_rst_n            |
| 12    | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: main_mod_g_rst_n           |
| 11    | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
| 10    | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |

<!-- image -->

## Table 14-5816. CBASS\_FW\_REGION\_4\_CH\_0\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field               | Type   | Reset   | Description                                                         |
|-------|---------------------|--------|---------|---------------------------------------------------------------------|
|     9 | NONSEC_SUPV_READ    | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: main_mod_g_rst_n  |
|     8 | NONSEC_SUPV_WRITE   | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: main_mod_g_rst_n |
|     7 | SEC_USER_DEBUG      | R/W    | 0h      | Secure user debug allowed. Reset Source: main_mod_g_rst_n           |
|     6 | SEC_USER_CACHEABL E | R/W    | 0h      | Secure user cacheable allowed. Reset Source: main_mod_g_rst_n       |
|     5 | SEC_USER_READ       | R/W    | 0h      | Secure user read allowed. Reset Source: main_mod_g_rst_n            |
|     4 | SEC_USER_WRITE      | R/W    | 0h      | Secure user write allowed. Reset Source: main_mod_g_rst_n           |
|     3 | SEC_SUPV_DEBUG      | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: main_mod_g_rst_n     |
|     2 | SEC_SUPV_CACHEABL E | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: main_mod_g_rst_n |
|     1 | SEC_SUPV_READ       | R/W    | 0h      | Secure supervisor read allowed. Reset Source: main_mod_g_rst_n      |
|     0 | SEC_SUPV_WRITE      | R/W    | 0h      | Secure supervisor write allowed. Reset Source: main_mod_g_rst_n     |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.2.2.21 CBASS\_GLB\_PID Register

## 14.2.2.2.2.21.1 CBASS\_GLB\_PID Register (Offset = 0h) [reset = 6600F901h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

## Table 14-5817. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 9000h         |

## Figure 14-2886. CBASS\_GLB\_PID Name Register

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
|        |        | 1Fh   |       |       |       | 1h    |       |
| 7      | 6      | 5     | 4     | 3     | 2     | 1     | 0     |
| CUSTOM | CUSTOM | MINOR | MINOR | MINOR | MINOR | MINOR | MINOR |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 0h     | 0h     | 1h    | 1h    | 1h    | 1h    | 1h    | 1h    |

## Table 14-5818. CBASS\_GLB\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                  |
|-------|---------|--------|---------|------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: main_mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: main_mod_g_rst_n                |
| 27:16 | FUNC    | R      | 600h    | Module ID Reset Source: main_mod_g_rst_n                                     |
| 15:11 | RTL     | R      | 1Fh     | RTL revision. Will vary depending on release. Reset Source: main_mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: main_mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: main_mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 1h      | Minor revision Reset Source: main_mod_g_rst_n                                |

## 14.2.2.2.2.22 CBASS\_GLB\_DESTINATION\_ID Register

## 14.2.2.2.2.22.1 CBASS\_GLB\_DESTINATION\_ID Register (Offset = 4h) [reset = 0h]

The Destination ID Register defines the destination ID value for error messages.

Return to Summary Table

## Table 14-5819. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 9004h         |

## Figure 14-2887. CBASS\_GLB\_DESTINATION\_ID Name Register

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

## Table 14-5820. CBASS\_GLB\_DESTINATION\_ID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                        |
|-------|----------|--------|---------|----------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                           |
| 7:0   | DEST_ID  | R/W    | 0h      | The destination ID. Reset Source: main_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.2.2.23 CBASS\_GLB\_EXCEPTION\_LOGGING\_CONTROL Register

## 14.2.2.2.2.23.1 CBASS\_GLB\_EXCEPTION\_LOGGING\_CONTROL Register (Offset = 20h) [reset = 0h]

The Exception Logging Control Register controls the exception logging.

Return to Summary Table

## Table 14-5821. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 9020h         |

Figure 14-2888. CBASS\_GLB\_EXCEPTION\_LOGGING\_CONTROL Name Register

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

## Table 14-5822. CBASS\_GLB\_EXCEPTION\_LOGGING\_CONTROL Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                       |
|-------|--------------|--------|---------|-------------------------------------------------------------------|
| 31:2  | RESERVED     | NONE   | 0h      | Reserved                                                          |
| 1     | DISABLE_PEND | R/W    | 0h      | Disables logging pending when set. Reset Source: main_mod_g_rst_n |
| 0     | DISABLE_F    | R/W    | 0h      | Disables logging when set. Reset Source: main_mod_g_rst_n         |

## 14.2.2.2.2.24 CBASS\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Register

## 14.2.2.2.2.24.1 CBASS\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Register (Offset = 24h) [reset = 0h]

The Exception Logging Header 0 Register contains the first word of the header.

Return to Summary Table

## Table 14-5823. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 9024h         |

Figure 14-2889. CBASS\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Name Register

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

## Table 14-5824. CBASS\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                    |
|-------|---------|--------|---------|------------------------------------------------|
| 31:24 | TYPE_F  | R      | 0h      | Type. Reset Source: main_mod_g_rst_n           |
| 23:8  | SRC_ID  | R      | 0h      | Source ID. Reset Source: main_mod_g_rst_n      |
| 7:0   | DEST_ID | R      | 0h      | Destination ID. Reset Source: main_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.2.2.25 CBASS\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Register

## 14.2.2.2.2.25.1 CBASS\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Register (Offset = 28h) [reset = 0h]

The Exception Logging Header 1 Register contains the second word of the header.

Return to Summary Table

## Table 14-5825. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 9028h         |

Figure 14-2890. CBASS\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Name Register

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

## Table 14-5826. CBASS\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                           |
|-------|----------|--------|---------|---------------------------------------|
| 31:24 | GROUP    | R      | 0h      | Group. Reset Source: main_mod_g_rst_n |
| 23:16 | CODE     | R      | 0h      | Code. Reset Source: main_mod_g_rst_n  |
| 15:0  | RESERVED | NONE   | 0h      | Reserved                              |

## 14.2.2.2.2.26 CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA0 Register

## 14.2.2.2.2.26.1 CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA0 Register (Offset = 2Ch) [reset = 0h]

The Exception Logging Data 0 Register contains the first word of the data.

Return to Summary Table

## Table 14-5827. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 902Ch         |

## Figure 14-2891. CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA0 Name Register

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

## Table 14-5828. CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description            |
|-------|---------|--------|---------|------------------------|
| 31:0  | ADDR_L  | R      | 0h      | Address lower 32 bits. |

<!-- image -->

<!-- image -->

## 14.2.2.2.2.27 CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA1 Register

## 14.2.2.2.2.27.1 CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA1 Register (Offset = 30h) [reset = 0h]

The Exception Logging Data 1 Register contains the second word of the data.

Return to Summary Table

## Table 14-5829. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 9030h         |

## Figure 14-2892. CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA1 Name Register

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

## Table 14-5830. CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                           |
|-------|----------|--------|---------|-------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                              |
| 15:0  | ADDR_H   | R      | 0h      | Address upper 16 bits. Reset Source: main_mod_g_rst_n |

## 14.2.2.2.2.28 CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register

## 14.2.2.2.2.28.1 CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register (Offset = 34h) [reset = 0h]

The Exception Logging Data 2 Register contains the third word of the data.

Return to Summary Table

Table 14-5831. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 9034h         |

Figure 14-2893. CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA2 Name Register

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

## Table 14-5832. CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                               |
|-------|-----------|--------|---------|-------------------------------------------|
| 31:28 | RESERVED  | NONE   | 0h      | Reserved                                  |
| 27:16 | ROUTEID   | R      | 0h      | Route ID. Reset Source: main_mod_g_rst_n  |
| 15:14 | RESERVED  | NONE   | 0h      | Reserved                                  |
| 13    | WRITE     | R      | 0h      | Write. Reset Source: main_mod_g_rst_n     |
| 12    | READ      | R      | 0h      | Read. Reset Source: main_mod_g_rst_n      |
| 11    | DEBUG     | R      | 0h      | Debug. Reset Source: main_mod_g_rst_n     |
| 10    | CACHEABLE | R      | 0h      | Cacheable. Reset Source: main_mod_g_rst_n |
| 9     | PRIV      | R      | 0h      | Priv. Reset Source: main_mod_g_rst_n      |
| 8     | SECURE    | R      | 0h      | Secure. Reset Source: main_mod_g_rst_n    |

<!-- image -->

<!-- image -->

## Table 14-5832. CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                             |
|-------|---------|--------|---------|-----------------------------------------|
| 7:0   | PRIV_ID | R      | 0h      | Priv ID. Reset Source: main_mod_g_rst_n |

## 14.2.2.2.2.29 CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA3 Register

## 14.2.2.2.2.29.1 CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA3 Register (Offset = 38h) [reset = 0h]

The Exception Logging Data 3 Register contains the fourth word of the data.

Return to Summary Table

## Table 14-5833. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 9038h         |

## Figure 14-2894. CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA3 Name Register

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

## Table 14-5834. CBASS\_GLB\_EXCEPTION\_LOGGING\_DATA3 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                |
|-------|----------|--------|---------|--------------------------------------------|
| 31:10 | RESERVED | NONE   | 0h      | Reserved                                   |
| 9:0   | BYTECNT  | R      | 0h      | Byte count. Reset Source: main_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.2.2.30 CBASS\_GLB\_EXCEPTION\_PEND\_SET Register

## 14.2.2.2.2.30.1 CBASS\_GLB\_EXCEPTION\_PEND\_SET Register (Offset = 40h) [reset = 0h]

The Exception Logging Pending Set Register allows to set the pend signal.

Return to Summary Table

## Table 14-5835. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 9040h         |

## Figure 14-2895. CBASS\_GLB\_EXCEPTION\_PEND\_SET Name Register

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

## Table 14-5836. CBASS\_GLB\_EXCEPTION\_PEND\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                |
|-------|----------|--------|---------|----------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                   |
| 0     | PEND_SET | R/W1TS | 0h      | Write a 1 to set the exception pend signal. Reset Source: main_mod_g_rst_n |

## 14.2.2.2.2.31 CBASS\_GLB\_EXCEPTION\_PEND\_CLEAR Register

## 14.2.2.2.2.31.1 CBASS\_GLB\_EXCEPTION\_PEND\_CLEAR Register (Offset = 44h) [reset = 0h]

The Exception Logging Pending Clear Register allows to clear the pend signal.

Return to Summary Table

## Table 14-5837. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSC0_FW_0       | 45B0 9044h         |

## Figure 14-2896. CBASS\_GLB\_EXCEPTION\_PEND\_CLEAR Name Register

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

## Table 14-5838. CBASS\_GLB\_EXCEPTION\_PEND\_CLEAR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                      |
| 0     | PEND_CLR | R/W1TC | 0h      | Write a 1 to clear the exception pend signal. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.3 MCU\_PSC

MCU\_PSC 14.2.2.3.1 MCU\_PSC Summaries

## MCU\_PSC Summaries

Table 14-5839. PSC Registers, Base Address=0400 0000h, Length=4096

| Offset   |   Length | Register Name   | WKUP_PSC0 Physical Address   |
|----------|----------|-----------------|------------------------------|
| 0h       |       32 | PSC_PID         | 0400 0000h                   |
| 10h      |       32 | PSC_GBLCTL      | 0400 0010h                   |
| 14h      |       32 | PSC_GBLSTAT     | 0400 0014h                   |
| 18h      |       32 | PSC_INTEVAL     | 0400 0018h                   |
| 40h      |       32 | PSC_MERRPR      | 0400 0040h                   |
| 50h      |       32 | PSC_MERRCR      | 0400 0050h                   |
| 60h      |       32 | PSC_PERRPR      | 0400 0060h                   |
| 68h      |       32 | PSC_PERRCR      | 0400 0068h                   |
| 70h      |       32 | PSC_EPCPR       | 0400 0070h                   |
| 78h      |       32 | PSC_EPCCR       | 0400 0078h                   |
| 100h     |       32 | PSC_RAILSTAT    | 0400 0100h                   |
| 104h     |       32 | PSC_RAILCTL     | 0400 0104h                   |
| 108h     |       32 | PSC_RAILSEL     | 0400 0108h                   |
| 120h     |       32 | PSC_PTCMD       | 0400 0120h                   |
| 128h     |       32 | PSC_PTSTAT      | 0400 0128h                   |
| 200h     |       32 | PSC_PDSTAT_J    | 0400 0200h + formula         |
| 300h     |       32 | PSC_PDCTL_J     | 0400 0300h + formula         |
| 400h     |       32 | PSC_PDCFG_J     | 0400 0400h + formula         |
| 600h     |       32 | PSC_MDCFG_J     | 0400 0600h + formula         |
| 800h     |       32 | PSC_MDSTAT_J    | 0400 0800h + formula         |
| A00h     |       32 | PSC_MDCTL_J     | 0400 0A00h + formula         |

14.2.2.3.2 MCU\_PSC Registers

MCU\_PSC Registers

## 14.2.2.3.2.1 PSC\_PID Register

## 14.2.2.3.2.1.1 PSC\_PID Register (Offset = 0h) [reset = 44820200h]

The peripheral identification register is a constant register that contains the ID and ID revision number for that module. The PID stores version information used to identify the module. All bits within this register are read-only (writes have no effect) meaning that the values within this register should be hard-coded with the appropriate values and must not change from their hard-coded values.

## Return to Summary Table

Table 14-5840. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0000h         |

## Figure 14-2897. PSC\_PID Name Register

| 31     | 30     | 29    | 28    | 27    | 26    | 25    | 24    |
|--------|--------|-------|-------|-------|-------|-------|-------|
| SCHEME | SCHEME | BU    | BU    | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 1h     | 1h     | 0h    | 0h    | 482h  | 482h  | 482h  | 482h  |
| 23     | 22     | 21    | 20    | 19    | 18    | 17    | 16    |
| FUNC   | FUNC   | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 482h   | 482h   | 482h  | 482h  | 482h  | 482h  | 482h  | 482h  |
| 15     | 14     | 13    | 12    | 11    | 10    | 9     | 8     |
|        |        | RTL   |       |       |       | MAJOR |       |
|        |        | R     |       |       |       | R     |       |
|        |        | 0h    |       |       |       | 2h    |       |
| 7      | 6      | 5     | 4     | 3     | 2     | 1     | 0     |
| CUSTOM | CUSTOM | MINOR | MINOR | MINOR | MINOR | MINOR | MINOR |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 0h     | 0h     | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-5841. PSC\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                      |
|-------|---------|--------|---------|----------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: chip_rst.chip_1_rst_n                          |
| 29:28 | BU      | R      | 0h      | Business Unit Reset Source: chip_rst.chip_1_rst_n                                |
| 27:16 | FUNC    | R      | 482h    | Module ID Reset Source: chip_rst.chip_1_rst_n                                    |
| 15:11 | RTL     | R      | 0h      | RTL revision. Will vary depending on release Reset Source: chip_rst.chip_1_rst_n |
| 10:8  | MAJOR   | R      | 2h      | Major revision Reset Source: chip_rst.chip_1_rst_n                               |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: chip_rst.chip_1_rst_n                                       |
| 5:0   | MINOR   | R      | 0h      | Minor revision Reset Source: chip_rst.chip_1_rst_n                               |

<!-- image -->

<!-- image -->

## 14.2.2.3.2.2 PSC\_GBLCTL Register

## 14.2.2.3.2.2.1 PSC\_GBLCTL Register (Offset = 10h) [reset = 0h]

This register contains global control to PSC.

Return to Summary Table

## Table 14-5842. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0010h         |

## Figure 14-2898. PSC\_GBLCTL Name Register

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
| IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL | IO_ANA_CTL |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-5843. PSC\_GBLCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                    |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                       |
| 15:8  | IO_ANA_CTL | R      | 0h      | General purpose IO/Analog PowerDown control. Directly drives io_ana_pdctl_po[7:0] outputs. Reset Source: chip_rst.chip_1_rst_n |
| 7:0   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                       |

## 14.2.2.3.2.3 PSC\_GBLSTAT Register

## 14.2.2.3.2.3.1 PSC\_GBLSTAT Register (Offset = 14h) [reset = 0h]

This register shows the PSC global status.

Return to Summary Table

## Table 14-5844. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0014h         |

## Figure 14-2899. PSC\_GBLSTAT Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED   | RESERVED   | RESERVED   | RESERVED   |            | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX |
| NONE       | NONE       | NONE       | NONE       |            | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         |            | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX | EF_SMRFLEX |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | OVRIDE     |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-5845. PSC\_GBLSTAT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                  |
|-------|------------|--------|---------|--------------------------------------------------------------|
| 31:28 | RESERVED   | NONE   | 0h      | Reserved                                                     |
| 27:16 | EF_SMRFLEX | R      | 0h      | Smart reflex class0 bits Reset Source: chip_rst.chip_1_rst_n |
| 15:1  | RESERVED   | NONE   | 0h      | Reserved                                                     |
| 0     | OVRIDE     | R      | 0h      | PSC Override Status Reset Source: chip_rst.chip_1_rst_n      |

<!-- image -->

<!-- image -->

## 14.2.2.3.2.4 PSC\_INTEVAL Register

## 14.2.2.3.2.4.1 PSC\_INTEVAL Register (Offset = 18h) [reset = 0h]

This register has no storage. Read from this register returns 0.

Return to Summary Table

## Table 14-5846. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0018h         |

## Figure 14-2900. PSC\_INTEVAL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|          | RESERVED |          |          | GOSET    | EPCSET   | ERRSET   | RESERVED |
|          | NONE     |          |          | W        | W        | W        | NONE     |
|          | 0h       |          |          | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
|          |          | RESERVED |          |          | EPCEV    | ERREV    | ALLEV    |
|          |          | NONE     |          |          | W        | W        | W        |
|          |          | 0h       |          |          | 0h       | 0h       | 0h       |

## Table 14-5847. PSC\_INTEVAL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                   |
| 19    | GOSET    | W      | 0h      | GOSTAT Interrupt Set Reset Source: chip_rst.chip_1_rst_n                                                                   |
| 18    | EPCSET   | W      | 0h      | External Power Control Interrupt Set Reset Source: chip_rst.chip_1_rst_n                                                   |
| 17    | ERRSET   | W      | 0h      | Combined Interrupt Set Reset Source: chip_rst.chip_1_rst_n                                                                 |
| 16:3  | RESERVED | NONE   | 0h      | Reserved                                                                                                                   |
| 2     | EPCEV    | W      | 0h      | External Power Control Interrupt Set Reset Source: chip_rst.chip_1_rst_n                                                   |
| 1     | ERREV    | W      | 0h      | Re_evaluate Error Interrupt Reset Source: chip_rst.chip_1_rst_n                                                            |
| 0     | ALLEV    | W      | 0h      | Re_evaluate combined PSC interrupt Reset Source: chip_rst.chip_1_rst_n 1 Re-evaluate the combined PSC interrupt PSC_ALLINT |

## 14.2.2.3.2.5 PSC\_MERRPR Register

## 14.2.2.3.2.5.1 PSC\_MERRPR Register (Offset = 40h) [reset = 0h]

This register records pending error conditions for all modules. Each bit represents one module (index 0 for modules 0-31, index 1 for modules 32-63, etc.).

Return to Summary Table

Table 14-5848. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0040h         |

## Figure 14-2901. PSC\_MERRPR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| M    | M    | M    | M    | M    | M    | M    | M    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| M    | M    | M    | M    | M    | M    | M    | M    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| M    | M    | M    | M    | M    | M    | M    | M    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| M    | M    | M    | M    | M    | M    | M    | M    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5849. PSC\_MERRPR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                           |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------|
| 31:0  | M       | R      | 0h      | Records pending error conditions. Each bit n represents a module. Reset Source: chip_rst.chip_1_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.3.2.6 PSC\_MERRCR Register

## 14.2.2.3.2.6.1 PSC\_MERRCR Register (Offset = 50h) [reset = 0h]

This register has no storage. Read from this register returns 0. Each bit represents one module (index 0 for modules 0-31, index 1 for modules 32-63, etc.).

Return to Summary Table

Table 14-5850. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0050h         |

## Figure 14-2902. PSC\_MERRCR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| M    | M    | M    | M    | M    | M    | M    | M    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| M    | M    | M    | M    | M    | M    | M    | M    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| M    | M    | M    | M    | M    | M    | M    | M    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| M    | M    | M    | M    | M    | M    | M    | M    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5851. PSC\_MERRCR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------|
| 31:0  | M       | W1TC   | 0h      | Write of 1 clears the corresponding MERRPR bit. Reset Source: chip_rst.chip_1_rst_n |

## 14.2.2.3.2.7 PSC\_PERRPR Register

## 14.2.2.3.2.7.1 PSC\_PERRPR Register (Offset = 60h) [reset = 0h]

This register records pending error conditions for each power domain. Each bit represents one domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5852. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0060h         |

## Figure 14-2903. PSC\_PERRPR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| P    | P    | P    | P    | P    | P    | P    | P    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5853. PSC\_PERRPR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                               |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------|
| 31:0  | P       | R      | 0h      | Power Domain n Error Condition. Each bit n represents a power domain. Reset Source: chip_rst.chip_1_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.3.2.8 PSC\_PERRCR Register

## 14.2.2.3.2.8.1 PSC\_PERRCR Register (Offset = 68h) [reset = 0h]

This register has no storage. Read from this register returns 0. Each bit represents one domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5854. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0068h         |

## Figure 14-2904. PSC\_PERRCR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| P    | P    | P    | P    | P    | P    | P    | P    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| P    | P    | P    | P    | P    | P    | P    | P    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5855. PSC\_PERRCR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                         |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------|
| 31:0  | P       | W1TC   | 0h      | Write of 1 clears the corresponding PERRPR bit. Reset Source: chip_rst.chip_1_rst_n |

## 14.2.2.3.2.9 PSC\_EPCPR Register

## 14.2.2.3.2.9.1 PSC\_EPCPR Register (Offset = 70h) [reset = 0h]

This register records pending external power control conditions. Each bit represents one domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5856. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0070h         |

## Figure 14-2905. PSC\_EPCPR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5857. PSC\_EPCPR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                        |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------|
| 31:0  | EPC     | R      | 0h      | External Power Control Intervention Request for Power Domain n Reset Source: chip_rst.chip_1_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.3.2.10 PSC\_EPCCR Register

## 14.2.2.3.2.10.1 PSC\_EPCCR Register (Offset = 78h) [reset = 0h]

This register has no storage. Read from this register returns 0. Each bit represents one domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5858. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0078h         |

## Figure 14-2906. PSC\_EPCCR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  | EPC  |
| W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC | W1TC |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5859. PSC\_EPCCR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                       |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------|
| 31:0  | EPC     | W1TC   | 0h      | Write of 1 clears the corresponding EPCPR bit Reset Source: chip_rst.chip_1_rst_n |

## 14.2.2.3.2.11 PSC\_RAILSTAT Register

## 14.2.2.3.2.11.1 PSC\_RAILSTAT Register (Offset = 100h) [reset = 0h]

This register is a read-only and shows the current rail requestor whose request is being granted and the current value of the counter associated with this requestor.

Return to Summary Table

Table 14-5860. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0100h         |

## Figure 14-2907. PSC\_RAILSTAT Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
|          | RESERVED |          |          |          | RAILNUM  |          |          |
|          | NONE     |          |          |          | R        |          |          |
|          | 0h       |          |          |          | 0h       |          |          |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RAILCNT  | RAILCNT  | RAILCNT  | RAILCNT  | RAILCNT  | RAILCNT  | RAILCNT  | RAILCNT  |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5861. PSC\_RAILSTAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                  |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------|
| 31:29 | RESERVED | NONE   | 0h      | Reserved                                                                                     |
| 28:24 | RAILNUM  | R      | 0h      | Indicates Current Rail Requestor being processed by GPSC Reset Source: chip_rst.chip_1_rst_n |
| 23:8  | RESERVED | NONE   | 0h      | Reserved                                                                                     |
| 7:0   | RAILCNT  | R      | 0h      | Indicates the current rail counter value Reset Source: chip_rst.chip_1_rst_n                 |

<!-- image -->

<!-- image -->

## 14.2.2.3.2.12 PSC\_RAILCTL Register

## 14.2.2.3.2.12.1 PSC\_RAILCTL Register (Offset = 104h) [reset = 0h]

This register is user programmable. It holds the counter values for rail counter. User can select one of the two counter values to be used for each power domain (see RAILSEL register).

Return to Summary Table

Table 14-5862. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0104h         |

## Figure 14-2908. PSC\_RAILCTL Name Register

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
| RAILCTR1 | RAILCTR1 | RAILCTR1 | RAILCTR1 | RAILCTR1 | RAILCTR1 | RAILCTR1 | RAILCTR1 |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RAILCTR0 | RAILCTR0 | RAILCTR0 | RAILCTR0 | RAILCTR0 | RAILCTR0 | RAILCTR0 | RAILCTR0 |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |

## Table 14-5863. PSC\_RAILCTL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                              |
|-------|----------|--------|---------|----------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                 |
| 15:8  | RAILCTR1 | R/W    | X       | Rail Counter Value 1 Reset Source: chip_rst.chip_1_rst_n |
| 7:0   | RAILCTR0 | R/W    | X       | Rail Counter Value 0 Reset Source: chip_rst.chip_1_rst_n |

## 14.2.2.3.2.13 PSC\_RAILSEL Register

## 14.2.2.3.2.13.1 PSC\_RAILSEL Register (Offset = 108h) [reset = 0h]

User can use this register to select the counter value (RAILCTL) for each power domain.

Return to Summary Table

## Table 14-5864. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0108h         |

## Figure 14-2909. PSC\_RAILSEL Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| P    | P    | P    | P    | P    | P    | P    | P    |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| X    | X    | X    | X    | X    | X    | X    | X    |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| X    | X    | X    | X    | X    | X    | X    | X    |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| X    | X    | X    | X    | X    | X    | X    | X    |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| P    | P    | P    | P    | P    | P    | P    | P    |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| X    | X    | X    | X    | X    | X    | X    | X    |

## Table 14-5865. PSC\_RAILSEL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                              |
|-------|---------|--------|---------|--------------------------------------------------------------------------|
| 31:0  | P       | R/W    | X       | Rail Counter Select for Power Domain Reset Source: chip_rst.chip_1_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.3.2.14 PSC\_PTCMD Register

## 14.2.2.3.2.14.1 PSC\_PTCMD Register (Offset = 120h) [reset = 0h]

This is a pseudo-command register with no actual storage. Reads return 0. One bit for each power domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5866. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0120h         |

## Figure 14-2910. PSC\_PTCMD Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| GO   | GO   | GO   | GO   | GO   | GO   | GO   | GO   |
| W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| GO   | GO   | GO   | GO   | GO   | GO   | GO   | GO   |
| W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| GO   | GO   | GO   | GO   | GO   | GO   | GO   | GO   |
| W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| GO   | GO   | GO   | GO   | GO   | GO   | GO   | GO   |
| W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS | W1TS |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-5867. PSC\_PTCMD Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | GO      | W1TS   | 0h      | Power Domain n GO Transition Reset Source: chip_rst.chip_1_rst_n 1 Sets corresponding PTSTAT.GOSTAT field which causes PSC hardware to evaluate PDCTL.NEXT and MDCTL.NEXT for this domain. |

## 14.2.2.3.2.15 PSC\_PTSTAT Register

## 14.2.2.3.2.15.1 PSC\_PTSTAT Register (Offset = 128h) [reset = 0h]

This is a status register. One bit for each power domain (index 0 for domains 0-31, index 1 for domains 32-63, etc.).

Return to Summary Table

Table 14-5868. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_PSC0       | 0400 0128h         |

## Figure 14-2911. PSC\_PTSTAT Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT | GOSTAT |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-5869. PSC\_PTSTAT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | GOSTAT  | R      | 0h      | Power Domain n Transition Command Status Reset Source: chip_rst.chip_1_rst_n 1 Power Domain Transition in progress. Either the power domain is transitioning, or modules on this domain are transitioning. |

<!-- image -->

<!-- image -->

## 14.2.2.3.2.16 PSC\_PDSTAT\_j Register

## 14.2.2.3.2.16.1 PSC\_PDSTAT\_j Register (Offset = 200h) [reset = 0h]

This is a status register. One register per power domain. Each register contains the status for the given power domain.

Return to Summary Table

Table 14-5870. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_PSC0       | 0400 0200h + formula |

## Figure 14-2912. PSC\_PDSTAT\_j Name Register

| 31            | 30       | 29         | 28       | 27       | 26       | 25       | 24       |
|---------------|----------|------------|----------|----------|----------|----------|----------|
| RESERVED      | RESERVED | RESERVED   | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22            | 22       | 22         | 22       | 22       | 22       | 22       | 22       |
| 21            | 21       | 21         | 21       | 21       | 21       | 21       | 21       |
| 23 20         | 19       | 18 NONE 0h | 17       | 16       | RESERVED | 14       | 13       |
| 12            | 12       | 12         | 12       | 12       | 12       | 12       | 12       |
| 11            | 11       | 11         | 11       | 11       | 11       | 11       | 11       |
| 10            | 10       | 10         | 10       | 10       | 10       | 10       | 10       |
| 15 9          | 8        | RESERVED   | EMUIHB   | PWRBAD   | PORDONE  | PORZ     | NONE     |
| R             | R        | R          |          | R        | R        | R        | 0h       |
|               | 0h       |            |          |          | 0h       | 0h       | 0h       |
| 5             |          |            | 7        | 6        | 2        | 4        | 3 0      |
| RESERVED NONE | 1        | R          | 0h       | 0h       | STATE    |          |          |

## Table 14-5871. PSC\_PDSTAT\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------|
| 31:12 | RESERVED | NONE   | 0h      | Reserved                                                                            |
| 11    | EMUIHB   | R      | 0h      | Emulation Alters Domain State Reset Source: chip_rst.chip_1_rst_n                   |
| 10    | PWRBAD   | R      | 0h      | Power Bad error Reset Source: chip_rst.chip_1_rst_n                                 |
| 9     | PORDONE  | R      | 0h      | POR Done Input Status Reset Source: chip_rst.chip_1_rst_n                           |
| 8     | PORZ     | R      | 0h      | PORz output actual status Reset Source: chip_rst.chip_1_rst_n                       |
| 7:5   | RESERVED | NONE   | 0h      | Reserved                                                                            |
| 4:0   | STATE    | R      | 0h      | Current Power Domain State Reset Source: chip_rst.chip_1_rst_n 1 Power domain is on |

## 14.2.2.3.2.17 PSC\_PDCTL\_j Register

## 14.2.2.3.2.17.1 PSC\_PDCTL\_j Register (Offset = 300h) [reset = 0h]

This is a control register. One register per power domain.

Return to Summary Table

## Table 14-5872. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_PSC0       | 0400 0300h + formula |

## Figure 14-2913. PSC\_PDCTL\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| FORCE    | RESERVED | PWRSW    | ISO      | RESERVED | RESERVED | RESERVED | RESERVED |
| R/W      | NONE     | R/W      | R/W      | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| WAKECNT  | WAKECNT  | WAKECNT  | WAKECNT  | WAKECNT  | WAKECNT  | WAKECNT  | WAKECNT  |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | PDMODE   | PDMODE   | PDMODE   | RESERVED | RESERVED | EMUIHBIE | EPCGOOD  |
| NONE     | R/W      | R/W      | R/W      | NONE     | NONE     | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | NEXT     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5873. PSC\_PDCTL\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------|
| 31    | FORCE    | R/W    | 0h      | Force Bit Reset Source: chip_rst.chip_1_rst_n                     |
| 30    | RESERVED | NONE   | 0h      | Reserved                                                          |
| 29    | PWRSW    | R/W    | 0h      | Power shorting Switch Control Reset Source: chip_rst.chip_1_rst_n |
| 28    | ISO      | R/W    | 0h      | Isolation Cell control Reset Source: chip_rst.chip_1_rst_n        |
| 27:24 | RESERVED | NONE   | 0h      | Reserved                                                          |
| 23:16 | WAKECNT  | R/W    | 0h      | RAM wake count delay value Reset Source: chip_rst.chip_1_rst_n    |
| 15    | RESERVED | NONE   | 0h      | Reserved                                                          |

<!-- image -->

<!-- image -->

## Table 14-5873. PSC\_PDCTL\_j Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                     |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 14:12 | PDMODE   | R/W    | 0h      | Power Down mode Reset Source: chip_rst.chip_1_rst_n 8 Core Retention, RAM Array Off, RAM Periphery Off 9 Core Retention, RAM Array Retention, RAM Periphery Off 10 Core On, RAM Array Retention, RAM Periphery Off 11 Core On, RAM Array Retention, RAM Periphery On 15 Core On, RAM Array On, RAM Periphery On |
| 11:10 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                        |
| 9     | EMUIHBIE | R/W    | 0h      | Emulation alters domain state Reset Source: chip_rst.chip_1_rst_n 1 Interrupt enabled                                                                                                                                                                                                                           |
| 8     | EPCGOOD  | R/W    | 0h      | External Power Control Power Good Indication Reset Source: chip_rst.chip_1_rst_n                                                                                                                                                                                                                                |
| 7:1   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                        |
| 0     | NEXT     | R/W    | 0h      | User_Desired Next Power Domain State Reset Source: chip_rst.chip_1_rst_n 1 On                                                                                                                                                                                                                                   |

## 14.2.2.3.2.18 PSC\_PDCFG\_j Register

## 14.2.2.3.2.18.1 PSC\_PDCFG\_j Register (Offset = 400h) [reset = 0h]

This is a status register. It shows PSC settings for easy debug.

Return to Summary Table

## Table 14-5874. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_PSC0       | 0400 0400h + formula |

## Figure 14-2914. PSC\_PDCFG\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25        | 24       |
|----------|----------|----------|----------|----------|----------|-----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17        | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9         | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1         | 0        |
|          | RESERVED |          |          | ICEPICK  | RESERVED | MEMSLPKWK | ALWAYSON |
|          | NONE     |          |          | R        | NONE     | R         | R        |
|          | 0h       |          |          | 0h       | 0h       | 0h        | 0h       |

## Table 14-5875. PSC\_PDCFG\_j Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                 |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                    |
| 3     | ICEPICK   | R      | 0h      | Icepick support Reset Source: chip_rst.chip_1_rst_n 1 This domain has IcePick support because one or more of its LPSCs have IcePick support |
| 2     | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                    |
| 1     | MEMSLPKWK | R      | 0h      | Memory sleep-wake domain Reset Source: chip_rst.chip_1_rst_n                                                                                |
| 0     | ALWAYSON  | R      | 0h      | Always on power domain Reset Source: chip_rst.chip_1_rst_n 1 This domain is an AlwaysON power domain                                        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.3.2.19 PSC\_MDCFG\_j Register

## 14.2.2.3.2.19.1 PSC\_MDCFG\_j Register (Offset = 600h) [reset = 0h]

This is a constant register showing some PSC settings for easy debug. This register is read only.

Return to Summary Table

## Table 14-5876. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_PSC0       | 0400 0600h + formula |

## Figure 14-2915. PSC\_MDCFG\_j Name Register

| 31             | 30                    | 29       | 28       | 27             | 26       | 25         | 24            |
|----------------|-----------------------|----------|----------|----------------|----------|------------|---------------|
| RESERVED       | RESERVED              | RESERVED | RESERVED | RESERVED       | RESERVED | RESERVED   | RESERVED      |
| 22             | 22                    | 22       | 22       | 22             | 22       | 22         | 22            |
| 21             | 21                    | 21       | 21       | 21             | 21       | 21         | 21            |
| 20             | 23 19 NONE 0h         | 18       | 17       | 16 PWRDOM R 0h | RESERVED | 15 12      | 14            |
| 13             | 13                    | 13       |          |                |          |            |               |
|                |                       |          | 11       | 11             | 11       | 11         | 11            |
| 10             | 10                    | 10       | 9        | 9              | 9        | 9          | 9             |
| 8              | AUTOONLY              | RESETISO | NEXTLOCK | ASYNC          | ICEPICK  | PERMDIS    | PLLHANDSHA KE |
| NUMSCRDISB ALE | R                     | R        | R        | R              | R        | R          | R             |
| R              | 0h                    | 0h       | 0h       | 0h             | 0h       | 0h         | 0h            |
| 0h             | 7                     | 6        | 5        | 4              | 3        | 2          | 1             |
| 0              | NUMSCRDISBALE R 0h 0h | 0h       |          | NUMCLK R       |          | NUMCLKEN R |               |

## Table 14-5877. PSC\_MDCFG\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                   |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------|
| 31:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                      |
| 20:16 | PWRDOM   | R      | 0h      | Indicates which power domain this module belongs to Reset Source: chip_rst.chip_1_rst_n                                       |
| 15    | AUTOONLY | R      | 0h      | 0: This LPSC supports all modes, 1: This LPSC supports Enable, AutoSleep or AutoWake only Reset Source: chip_rst.chip_1_rst_n |
| 14    | RESETISO | R      | 0h      | 0: This LPSC does not support Reset Isolation, 1: This LPSC supports Reset Isolation Reset Source: chip_rst.chip_1_rst_n      |
| 13    | NEXTLOCK | R      | 0h      | 0: MDCTL.NEXT field is writable, 1: MDCTL.NEXT field is locked Reset Source: chip_rst.chip_1_rst_n                            |
| 12    | ASYNC    | R      | 0h      | Async Lpsc Reset Source: chip_rst.chip_1_rst_n                                                                                |
| 11    | ICEPICK  | R      | 0h      | IcePick support Reset Source: chip_rst.chip_1_rst_n                                                                           |
| 10    | PERMDIS  | R      | 0h      | Permanently disable Reset Source: chip_rst.chip_1_rst_n                                                                       |

<!-- image -->

## Table 14-5877. PSC\_MDCFG\_j Register Field Descriptions (continued)

| Bit   | Field         | Type   | Reset   | Description                                                                               |
|-------|---------------|--------|---------|-------------------------------------------------------------------------------------------|
| 9     | PLLHANDSHAKE  | R      | 0h      | RTL parameter PLL_HANDSHAKE Reset Source: chip_rst.chip_1_rst_n                           |
| 8:6   | NUMSCRDISBALE | R      | 0h      | Number of PWR_SCR_DISABLE interfaces required on LPSC Reset Source: chip_rst.chip_1_rst_n |
| 5:3   | NUMCLKEN      | R      | 0h      | Number of PWR_CLK_EN interfaces required on LPSC Reset Source: chip_rst.chip_1_rst_n      |
| 2:0   | NUMCLK        | R      | 0h      | Number of PWR_CLKSTOP interfaces required on LPSC Reset Source: chip_rst.chip_1_rst_n     |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.3.2.20 PSC\_MDSTAT\_j Register

## 14.2.2.3.2.20.1 PSC\_MDSTAT\_j Register (Offset = 800h) [reset = 0h]

This register shows the status of each module. Requires one register per module on the device.

Return to Summary Table

## Table 14-5878. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_PSC0       | 0400 0800h + formula |

## Figure 14-2916. PSC\_MDSTAT\_j Name Register

| 31       | 30          | 29       | 28       | 27       | 26       | 25            | 24       |
|----------|-------------|----------|----------|----------|----------|---------------|----------|
| RESERVED | RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED |
| 22       | 22          | 22       | 22       | 22       | 22       | 22            | 22       |
| 21       | 21          | 21       | 21       | 21       | 21       | 21            | 21       |
| 23 20    | 19          | 18       | 17       | 16       | RESERVED | EMUIHB EMURST | NONE     |
| R        | 0h          | R        | R        | R        | R        | R             | 0h       |
|          |             |          |          |          |          | 0h            | 15       |
| 14       | 13          | 14       | 14       | 14       | 14       |               | 12       |
| 11       | 10 RESERVED | 9        | 8        | MCKOUT   | MRSTDONE | MRSTZ         | LRSTDONE |
| LRSTZ    | NONE        | LRSTZ    | R        | R        | R        | R             | R        |
| 0h       | 0h          | 0h       | X        | X        | X        | X             | 7        |
| 6        | 6           | 6        | 5        | 4        | 3        | 2             | 1        |
| 0        |             |          |          |          |          |               |          |

## Table 14-5879. PSC\_MDSTAT\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                      |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:18 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                         |
| 17    | EMUIHB   | R      | 0h      | Emulation Alters Module State. Inhibits Module Inactive or Force Module Active. Reset Source: chip_rst.chip_1_rst_n 1 Emulation alters user-desired module state |
| 16    | EMURST   | R      | 0h      | Emulation Alters Reset Reset Source: chip_rst.chip_1_rst_n 1 Emulation has altered module reset to be different from what user desires                           |
| 15:13 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                         |
| 12    | MCKOUT   | R      | 0h      | Actual modclk output to module Reset Source: chip_rst.chip_1_rst_n 1 modclk on                                                                                   |
| 11    | MRSTDONE | R      | X       | Module reset initialization done status Reset Source: chip_rst.chip_1_rst_n 1 module reset initialization done                                                   |

<!-- image -->

## Table 14-5879. PSC\_MDSTAT\_j Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 10    | MRSTZ    | R      | X       | Module reset actual status Reset Source: chip_rst.chip_1_rst_n 1 module reset modrst_po* de-asserted                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 9     | LRSTDONE | R      | X       | Module local reset initialization done status Reset Source: chip_rst.chip_1_rst_n 1 local reset initialization done                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 8     | LRSTZ    | R      | X       | Module local reset actual status Reset Source: chip_rst.chip_1_rst_n 1 local reset mod_lrst_po* de-asserted                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 7:6   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 5:0   | STATE    | R      | X       | These bits indicate the current module state Values 0x0 - 0x5 = Key States Values 0x21 - 0x2B = Transitional States Other Values = Reserved Reset Source: chip_rst.chip_1_rst_n 0 SwRstDisable 1 SyncRst 2 Disable 3 Enable 4 AutoSleep 5 AutoWake 33 Disable Clk On 34 Disable In-Prog (waiting for clkstop_ack = 1) 35 Retry Disable (new vbus_req, retry--give clkstop_req = 1 again) 36 Enable In-Prog 37 Sleep In-Prog 38 ClockOn (from SwRstDisable to SyncRst) 39 ClockOff (from SyncRst to SwRstDisable) 40 ClockOn (from Disable to DisableClkOn) 41 ClockOff (from DisableClkOn to Disable) 42 ClockOn (from AutoSleep/Wake to Sleep In- Prog) 43 ClockOff (from DisableClkOn or Sleep In- Prog to AutoSleep/Wake) OTHER Reserved |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.3.2.21 PSC\_MDCTL\_j Register

## 14.2.2.3.2.21.1 PSC\_MDCTL\_j Register (Offset = A00h) [reset = 0h]

This register provides specific control for the individual module. One register per module on the device.

Return to Summary Table

## Table 14-5880. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_PSC0       | 0400 0A00h + formula |

## Figure 14-2917. PSC\_MDCTL\_j Name Register

| 31       | 30       | 29       | 28       | 27          | 26       | 25       | 24       |
|----------|----------|----------|----------|-------------|----------|----------|----------|
| FORCE    | RESERVED | RESERVED | RESERVED | RESERVED    | RESERVED | RESERVED | RESERVED |
| R/W      | NONE     | NONE     | NONE     | NONE        | NONE     | NONE     | NONE     |
| X        | 0h       | 0h       | 0h       | 0h          | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19          | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED    | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE        | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h          | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11          | 10       | 9        | 8        |
|          | RESERVED |          | RESETISO | BLKCHIP1RST | EMUIHBIE | EMURSTIE | LRSTZ    |
|          | NONE     |          | R/W      | R/W         | R/W      | R/W      | R/W      |
|          | 0h       |          | 0h       | 0h          | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3           | 2        | 1        | 0        |
|          | RESERVED |          |          |             | NEXT     |          |          |
|          | NONE     |          |          |             | R/W      |          |          |
|          | 0h       |          |          |             | 0h       |          |          |

## Table 14-5881. PSC\_MDCTL\_j Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                                                                                             |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------|
| 31    | FORCE       | R/W    | X       | Force Bit Reset Source: chip_rst.chip_1_rst_n 1 Force                                                                                   |
| 30:13 | RESERVED    | NONE   | 0h      | Reserved                                                                                                                                |
| 12    | RESETISO    | R/W    | 0h      | Reset Isolation Reset Source: chip_rst.chip_1_rst_n 1 Enable reset isolation                                                            |
| 11    | BLKCHIP1RST | R/W    | 0h      | Block Chip_1_Reset Reset Source: chip_rst.chip_1_rst_n                                                                                  |
| 10    | EMUIHBIE    | R/W    | 0h      | Emulation Alters Module State. Inhibits Module Inactive or Force Module Active. Reset Source: chip_rst.chip_1_rst_n 1 Interrupt enabled |
| 9     | EMURSTIE    | R/W    | 0h      | Emulation Alter Reset Interrupt Enable Reset Source: chip_rst.chip_1_rst_n 1 Interrupt enabled                                          |

<!-- image -->

## Table 14-5881. PSC\_MDCTL\_j Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | LRSTZ    | R/W    | 0h      | Module local reset control Reset Source: chip_rst.chip_1_rst_n 1 de-assert local reset                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 7:5   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 4:0   | NEXT     | R/W    | 0h      | Module Next State Only key states can be selected in this field. If a Reserved value is programmed into MDCTL.NEXT, hardware will internally force the state to SwRstDisable. If MDCFG.PERMDIS = 1, the module must remain in SwRstDisable after hardware places it in SwRstDisable state. The user is allowed to write this field but hardware ignores this field and always passes along MDCTL.NEXT = SwRstDisable. Reset Source: chip_rst.chip_1_rst_n 0 SwRstDisable 1 SyncRst 2 Disable 3 Enable 4 AutoSleep 5 AutoWake OTHER Reserved |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.4 VTM

## VTM

14.2.2.4.1 VTM Summaries

## VTM Summaries

Table 14-5882. VTM\_CFG1 Registers, Base Address=00B0 0000h, Length=1024

| Offset   |   Length | Register Name                    | WKUP_VTM0 Physical Address   |
|----------|----------|----------------------------------|------------------------------|
| 0h       |       32 | VTM_CFG1_PID                     | 00B0 0000h                   |
| 4h       |       32 | VTM_CFG1_DEVINFO_PWR0            | 00B0 0004h                   |
| 204h     |       32 | VTM_CFG1_GT_TH1_INT_RAW_STAT_SET | 00B0 0204h                   |
| 208h     |       32 | VTM_CFG1_GT_TH1_INT_EN_STAT_CLR  | 00B0 0208h                   |
| 214h     |       32 | VTM_CFG1_GT_TH1_INT_EN_SET       | 00B0 0214h                   |
| 218h     |       32 | VTM_CFG1_GT_TH1_INT_EN_CLR       | 00B0 0218h                   |
| 224h     |       32 | VTM_CFG1_GT_TH2_INT_RAW_STAT_SET | 00B0 0224h                   |
| 228h     |       32 | VTM_CFG1_GT_TH2_INT_EN_STAT_CLR  | 00B0 0228h                   |
| 234h     |       32 | VTM_CFG1_GT_TH2_INT_EN_SET       | 00B0 0234h                   |
| 238h     |       32 | VTM_CFG1_GT_TH2_INT_EN_CLR       | 00B0 0238h                   |
| 244h     |       32 | VTM_CFG1_LT_TH0_INT_RAW_STAT_SET | 00B0 0244h                   |
| 248h     |       32 | VTM_CFG1_LT_TH0_INT_EN_STAT_CLR  | 00B0 0248h                   |
| 254h     |       32 | VTM_CFG1_LT_TH0_INT_EN_SET       | 00B0 0254h                   |
| 258h     |       32 | VTM_CFG1_LT_TH0_INT_EN_CLR       | 00B0 0258h                   |
| 0h       |       32 | VTM_CFG1_VD_DEVINFO_J            | 00B0 0000h + formula         |
| 4h       |       32 | VTM_CFG1_VD_OPPVID_J             | 00B0 0004h + formula         |
| 8h       |       32 | VTM_CFG1_VD_EVT_STAT_J           | 00B0 0008h + formula         |
| Ch       |       32 | VTM_CFG1_VD_EVT_SET_J            | 00B0 000Ch + formula         |
| 10h      |       32 | VTM_CFG1_VD_EVT_CLR_J            | 00B0 0010h + formula         |
| 0h       |       32 | VTM_CFG1_TMPSENS_CTRL_J          | 00B0 0000h + formula         |
| 8h       |       32 | VTM_CFG1_TMPSENS_STAT_J          | 00B0 0008h + formula         |
| Ch       |       32 | VTM_CFG1_TMPSENS_TH_J            | 00B0 000Ch + formula         |
| 10h      |       32 | VTM_CFG1_TMPSENS_TH2_J           | 00B0 0010h + formula         |

## Table 14-5883. VTM\_CFG2 Registers, Base Address=00B0 1000h, Length=1024

| Offset   |   Length | Register Name           | WKUP_VTM0 Physical Address   |
|----------|----------|-------------------------|------------------------------|
| 8h       |       32 | VTM_CFG2_CLK_CTRL       | 00B0 1008h                   |
| Ch       |       32 | VTM_CFG2_MISC_CTRL      | 00B0 100Ch                   |
| 10h      |       32 | VTM_CFG2_MISC_CTRL2     | 00B0 1010h                   |
| 20h      |       32 | VTM_CFG2_SAMPLE_CTRL    | 00B0 1020h                   |
| 0h       |       32 | VTM_CFG2_TMPSENS_CTRL_J | 00B0 1000h + formula         |
| 4h       |       32 | VTM_CFG2_TMPSENS_TRIM_J | 00B0 1004h + formula         |

## Table 14-5884. ECC\_AGGR Registers, Base Address=00B0 2000h, Length=1024

| Offset   |   Length | Register Name   | WKUP_VTM0 Physical Address   |
|----------|----------|-----------------|------------------------------|
| 0h       |       32 | ECC_AGGR_REV    | 00B0 2000h                   |
| 8h       |       32 | ECC_AGGR_VECTOR | 00B0 2008h                   |

<!-- image -->

## Table 14-5884. ECC\_AGGR Registers, Base Address=00B0 2000h, Length=1024 (continued)

| Offset   |   Length | Register Name                | WKUP_VTM0 Physical Address   |
|----------|----------|------------------------------|------------------------------|
| Ch       |       32 | ECC_AGGR_STAT                | 00B0 200Ch                   |
| 10h      |       32 | ECC_AGGR_RESERVED_SVBUS_J    | 00B0 2010h + formula         |
| 3Ch      |       32 | ECC_AGGR_SEC_EOI_REG         | 00B0 203Ch                   |
| 40h      |       32 | ECC_AGGR_SEC_STATUS_REG0     | 00B0 2040h                   |
| 80h      |       32 | ECC_AGGR_SEC_ENABLE_SET_REG0 | 00B0 2080h                   |
| C0h      |       32 | ECC_AGGR_SEC_ENABLE_CLR_REG0 | 00B0 20C0h                   |
| 13Ch     |       32 | ECC_AGGR_DED_EOI_REG         | 00B0 213Ch                   |
| 140h     |       32 | ECC_AGGR_DED_STATUS_REG0     | 00B0 2140h                   |
| 180h     |       32 | ECC_AGGR_DED_ENABLE_SET_REG0 | 00B0 2180h                   |
| 1C0h     |       32 | ECC_AGGR_DED_ENABLE_CLR_REG0 | 00B0 21C0h                   |
| 200h     |       32 | ECC_AGGR_AGGR_ENABLE_SET     | 00B0 2200h                   |
| 204h     |       32 | ECC_AGGR_AGGR_ENABLE_CLR     | 00B0 2204h                   |
| 208h     |       32 | ECC_AGGR_AGGR_STATUS_SET     | 00B0 2208h                   |
| 20Ch     |       32 | ECC_AGGR_AGGR_STATUS_CLR     | 00B0 220Ch                   |

## 14.2.2.4.2 VTM Registers

VTM Registers www.ti.com

<!-- image -->

## 14.2.2.4.2.1 VTM\_CFG1\_PID Register

## 14.2.2.4.2.1.1 VTM\_CFG1\_PID Register (Offset = 0h) [reset = 661B8901h]

VTM Peripheral Identification Register

Return to Summary Table

Table 14-5885. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0000h         |

## Figure 14-2918. VTM\_CFG1\_PID Name Register

| 31     | 30     | 29      | 28      | 27      | 26      | 25      | 24      |
|--------|--------|---------|---------|---------|---------|---------|---------|
| SCHEME | SCHEME | BU      | BU      | FUNC    | FUNC    | FUNC    | FUNC    |
| R      | R      | R       | R       | R       | R       | R       | R       |
| 1h     | 1h     | 2h      | 2h      | 61Bh    | 61Bh    | 61Bh    | 61Bh    |
| 23     | 22     | 21      | 20      | 19      | 18      | 17      | 16      |
| FUNC   | FUNC   | FUNC    | FUNC    | FUNC    | FUNC    | FUNC    | FUNC    |
| R      | R      | R       | R       | R       | R       | R       | R       |
| 61Bh   | 61Bh   | 61Bh    | 61Bh    | 61Bh    | 61Bh    | 61Bh    | 61Bh    |
| 15     | 14     | 13      | 12      | 11      | 10      | 9       | 8       |
| R_RTL  | R_RTL  | R_RTL   | R_RTL   | R_RTL   | X_MAJOR | X_MAJOR | X_MAJOR |
| R      | R      | R       | R       | R       | R       | R       | R       |
| 11h    | 11h    | 11h     | 11h     | 11h     | 1h      | 1h      | 1h      |
| 7      | 6      | 5       | 4       | 3       | 2       | 1       | 0       |
| CUSTOM | CUSTOM | Y_MINOR | Y_MINOR | Y_MINOR | Y_MINOR | Y_MINOR | Y_MINOR |
| R      | R      | R       | R       | R       | R       | R       | R       |
| 0h     | 0h     | 1h      | 1h      | 1h      | 1h      | 1h      | 1h      |

## Table 14-5886. VTM\_CFG1\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                       |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID follows new scheme Reset Source: mod_g_rst_n                                  |
| 29:28 | BU      | R      | 2h      | Business unit - Processors Reset Source: mod_g_rst_n                              |
| 27:16 | FUNC    | R      | 61Bh    | Module functional identifier - CTRL MMR Reset Source: mod_g_rst_n                 |
| 15:11 | R_RTL   | R      | 11h     | RTL revision number - actual value determined by RTL Reset Source: mod_g_rst_n    |
| 10:8  | X_MAJOR | R      | 1h      | Major revision number - actual value determined by RTL Reset Source: mod_g_rst_n  |
| 7:6   | CUSTOM  | R      | 0h      | Custom revision number - actual value determined by RTL Reset Source: mod_g_rst_n |
| 5:0   | Y_MINOR | R      | 1h      | Minor revision number - actual value determined by RTL Reset Source: mod_g_rst_n  |

## 14.2.2.4.2.2 VTM\_CFG1\_DEVINFO\_PWR0 Register

## 14.2.2.4.2.2.1 VTM\_CFG1\_DEVINFO\_PWR0 Register (Offset = 4h) [reset = 0h]

Device specific voltage domain and temp sensor information register.

Return to Summary Table

Table 14-5887. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0004h         |

Figure 14-2919. VTM\_CFG1\_DEVINFO\_PWR0 Name Register

| 31            | 30       | 29       | 28       | 27              | 26        | 25       | 24       |
|---------------|----------|----------|----------|-----------------|-----------|----------|----------|
| RESERVED      | RESERVED | RESERVED | RESERVED | RESERVED        | RESERVED  | RESERVED | RESERVED |
| 22            | 22       | 22       | 22       | 22              | 22        | 22       | 22       |
| 21            | 21       | 21       | 21       | 21              | 21        | 21       | 21       |
| 23 20 NONE 0h | 19       | 18       | 17       | 16 VTM_VD_MAP R | RESERVED  | X        | 15       |
| 14            | 14       | 14       | 14       | 13              | 13        | 13       | 13       |
|               |          |          |          | 12              | 12        | 12       | 12       |
|               |          |          |          | 11              | 11        | 11       | 11       |
| 10 NONE       | 9        | RESERVED | RESERVED | 8 R NONE        | VD_RTC 0h | X        | 0h       |
| 7             | 7        | 7        | 6        | 5 2 1 0         | 5 2 1 0   | 5 2 1 0  | 5 2 1 0  |
|               |          |          | 4        | 3               | 3         | 3        | 3        |
| TMPSENS_CT    |          |          | CVD_CT   | R               | R         | R        | R        |
| R             | X        | X        |          |                 |           |          |          |

## Table 14-5888. VTM\_CFG1\_DEVINFO\_PWR0 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 19:16 | VTM_VD_MAP | R      | X       | Core voltage domain, cVD, global mapping 4-bit code, in the context of this SOC. It shows in which cVD this VTM is instantiated/placed. This field indicates in which core voltage domain, cVD, has been physically placed this VTM. Valid values: 0x0 to 0xE where: 0x0 = VD_RTC, not present is some SOCs, 0x1 = VD_WKUP, 0x2 = VD_MCU, 0x3 = VD_CORE, not present is some SOCs, 0x4-0xE = Mapping varies between SOCs, 0xF = not implemented. Reset value is a VTM tieoff, d_vtm_vd_map. Reset Source: mod_g_rst_n |
| 15:13 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 12    | VD_RTC     | R      | X       | RTC voltage domain presence. 0: There is NO VD_RTC in this SOC. 1: There is a VD_RTC in this SOC. Reset value is a VTM tieoff, d_vd_rtc. Reset Source: mod_g_rst_n                                                                                                                                                                                                                                                                                                                                                    |
| 11:8  | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 7:4   | TMPSENS_CT | R      | X       | Number of temperature sensors associated with this VTM. Valid values are 4'h0 - 4'h8. 0x0: NO temp-sensor associated to this VTM. 0x8: 8 temp-sensors associated to this VTM. 0x9 to 0xF: invalid values. Reset value is a VTM tieoff, d_vtm_tmpsens_ct. Reset Source: mod_g_rst_n                                                                                                                                                                                                                                    |

<!-- image -->

<!-- image -->

## Table 14-5888. VTM\_CFG1\_DEVINFO\_PWR0 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3:0   | CVD_CT  | R      | X       | Number of core voltage domains in device. VD0 is always allocated to VD_RTC, if it exists, and VD1 always to VD_WKUP. The maximum number of cVDs in an SOC is 15, 0xF. Reset value is a VTM tieoff, d_device_cvd_ct. Reset Source: mod_g_rst_n |

## 14.2.2.4.2.3 VTM\_CFG1\_GT\_TH1\_INT\_RAW\_STAT\_SET Register

## 14.2.2.4.2.3.1 VTM\_CFG1\_GT\_TH1\_INT\_RAW\_STAT\_SET Register (Offset = 204h) [reset = 0h]

Interrupt RAW event status and set MMR for interrupt GT\_TH1 for each voltage domain. NOTE: This MMR and the companion MMR, VTM\_GT\_TH1\_INT\_EN\_STAT\_CLR are fully linked for write operation, but partially linked for reads, which means that they are in fact a single common MMR, with 2 different write addresses/ mechanisms, and thus the single common MMR updates with the writes to either MMR. However the reads to these 2 MMRs don't yield the same read data. Reads to *\_INT\_RAW\_STAT\_SET return the full "raw" events contents of the common linked MMR, whereas reads to MMR *\_INT\_EN\_STAT\_CLR will yield the masked-content of the linked MMR. The mask for the read is defined by the contents of the related MMR *\_INT\_EN\_SET/CLR.

Return to Summary Table

Table 14-5889. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0204h         |

## Figure 14-2920. VTM\_CFG1\_GT\_TH1\_INT\_RAW\_STAT\_SET Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5890. VTM\_CFG1\_GT\_TH1\_INT\_RAW\_STAT\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                              |
| 7:0   | INT_VD   | R/W1TS | 0h      | Interrupt pending bit set for gt_th1_int from VD[7:0]. Write-operation: 0: Nothing happens. 1: Causes the interrupt flag to be set. Used to manually force/drive an interrupt pending event. Reads return the pending stats regardless of the corresponding enable setting. Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.4 VTM\_CFG1\_GT\_TH1\_INT\_EN\_STAT\_CLR Register

## 14.2.2.4.2.4.1 VTM\_CFG1\_GT\_TH1\_INT\_EN\_STAT\_CLR Register (Offset = 208h) [reset = 0h]

Enabled interrupt event status and clear MMR for interrupt GT\_TH1 per voltage domain. NOTE: This MMR and the companion MMR, VTM\_GT\_TH1\_INT\_RAW\_STAT\_SET are fully linked for write operation, but partially linked for reads, which means that they are in fact a single common MMR, with 2 different write addresses/ mechanisms, and thus the single common MMR updates with the writes to either MMR. However the reads to these 2 MMRs don't yield the same read data. Reads to *\_INT\_RAW\_STAT\_SET return the full "raw" events contents of the common linked MMR, whereas reads to MMR *\_INT\_EN\_STAT\_CLR will yield the masked-content of the linked MMR. The mask for the read is defined by the contents of the related MMR *\_INT\_EN\_SET/CLR.

Return to Summary Table

Table 14-5891. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0208h         |

## Figure 14-2921. VTM\_CFG1\_GT\_TH1\_INT\_EN\_STAT\_CLR Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5892. VTM\_CFG1\_GT\_TH1\_INT\_EN\_STAT\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                   |
| 7:0   | INT_VD   | R/W1TC | 0h      | Interrupt masked pending bit for gt_th1_int from VD[7:0]. Write- operation: 0: Nothing happens. 1: Causes the pending bit to be cleared. Reads return the enabled pending status that includes the corresponding enable setting. Reset Source: mod_g_rst_n |

## 14.2.2.4.2.5 VTM\_CFG1\_GT\_TH1\_INT\_EN\_SET Register

## 14.2.2.4.2.5.1 VTM\_CFG1\_GT\_TH1\_INT\_EN\_SET Register (Offset = 214h) [reset = 0h]

Enable set MMR for interrupt GT\_TH1 for each voltage domain. NOTE: This MMR and the companion MMR, VTM\_GT\_TH1\_INT\_EN\_CLR are linked, which means that they are in fact a single common MMR, with 2 different write addresses/mechanisms, and thus the single common MMR updates with the writes to either MMR and reads to either of these 2 MMRs read the same content.

## Return to Summary Table

Table 14-5893. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0214h         |

## Figure 14-2922. VTM\_CFG1\_GT\_TH1\_INT\_EN\_SET Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5894. VTM\_CFG1\_GT\_TH1\_INT\_EN\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                             |
| 7:0   | INT_VD   | R/W1TS | 0h      | Interrupt enable bit for gt_th1_int from VD[7:0]. Write-operation: 0: Nothing happens. 1: Causes the bit to be set to 1. Reads return the enable settings. Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.6 VTM\_CFG1\_GT\_TH1\_INT\_EN\_CLR Register

## 14.2.2.4.2.6.1 VTM\_CFG1\_GT\_TH1\_INT\_EN\_CLR Register (Offset = 218h) [reset = 0h]

Enable clear MMR for interrupt GT\_TH1 for each voltage domain. NOTE: This MMR and the companion MMR, VTM\_GT\_TH1\_INT\_EN\_SET are linked, which means that they are in fact a single common MMR, with 2 different write addresses/mechanisms, and thus the single common MMR updates with the writes to either MMR and reads to either of these 2 MMRs read the same content.

Return to Summary Table

Table 14-5895. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0218h         |

## Figure 14-2923. VTM\_CFG1\_GT\_TH1\_INT\_EN\_CLR Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5896. VTM\_CFG1\_GT\_TH1\_INT\_EN\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                            |
| 7:0   | INT_VD   | R/W1TC | 0h      | Interrupt enable bit for gt_th1_int from VD[7:0]. Write-operation: 0: Nothing happens. 1: Causes the bit to be cleared. Reads return the enable settings. Reset Source: mod_g_rst_n |

## 14.2.2.4.2.7 VTM\_CFG1\_GT\_TH2\_INT\_RAW\_STAT\_SET Register

## 14.2.2.4.2.7.1 VTM\_CFG1\_GT\_TH2\_INT\_RAW\_STAT\_SET Register (Offset = 224h) [reset = 0h]

Interrupt RAW event status and set MMR for interrupt GT\_TH2 for each voltage domain. NOTE: This MMR and the companion MMR, VTM\_GT\_TH2\_INT\_EN\_STAT\_CLR are fully linked for write operation, but partially linked for reads, which means that they are in fact a single common MMR, with 2 different write addresses/ mechanisms, and thus the single common MMR updates with the writes to either MMR. However the reads to these 2 MMRs don't yield the same read data. Reads to *\_INT\_RAW\_STAT\_SET return the full "raw" events contents of the common linked MMR, whereas reads to MMR *\_INT\_EN\_STAT\_CLR will yield the masked-content of the linked MMR. The mask for the read is defined by the contents of the related MMR *\_INT\_EN\_SET/CLR.

Return to Summary Table

Table 14-5897. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0224h         |

## Figure 14-2924. VTM\_CFG1\_GT\_TH2\_INT\_RAW\_STAT\_SET Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5898. VTM\_CFG1\_GT\_TH2\_INT\_RAW\_STAT\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                 |
| 7:0   | INT_VD   | R/W1TS | 0h      | Interrupt pending bit set for gt_th2_int from VD[7:0]. Write-operation: 0: Nothing happens. 1: Causes the interrupt flag to be set. Used to manually force/drive an interrupt pending event. Reads return the pending status regardless of the enable setting. Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.8 VTM\_CFG1\_GT\_TH2\_INT\_EN\_STAT\_CLR Register

## 14.2.2.4.2.8.1 VTM\_CFG1\_GT\_TH2\_INT\_EN\_STAT\_CLR Register (Offset = 228h) [reset = 0h]

Enabled interrupt event status and clear MMR for interrupt GT\_TH2 per voltage domain. NOTE: This MMR and the companion MMR, VTM\_GT\_TH2\_INT\_RAW\_STAT\_SET are fully linked for write operation, but partially linked for reads, which means that they are in fact a single common MMR, with 2 different write addresses/ mechanisms, and thus the single common MMR updates with the writes to either MMR. However the reads to these 2 MMRs don't yield the same read data. Reads to *\_INT\_RAW\_STAT\_SET return the full "raw" events contents of the common linked MMR, whereas reads to MMR *\_INT\_EN\_STAT\_CLR will yield the masked-content of the linked MMR. The mask for the read is defined by the contents of the related MMR *\_INT\_EN\_SET/CLR.

Return to Summary Table

Table 14-5899. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0228h         |

## Figure 14-2925. VTM\_CFG1\_GT\_TH2\_INT\_EN\_STAT\_CLR Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5900. VTM\_CFG1\_GT\_TH2\_INT\_EN\_STAT\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                             |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                |
| 7:0   | INT_VD   | R/W1TC | 0h      | Interrupt enabled pending bit for gt_th2_int from VD[7:0]. Write- operation: 0: Nothing happens. 1: Causes the pending bit to be cleared. Reads return the enabled pending status including the corresponding enable setting. Reset Source: mod_g_rst_n |

## 14.2.2.4.2.9 VTM\_CFG1\_GT\_TH2\_INT\_EN\_SET Register

## 14.2.2.4.2.9.1 VTM\_CFG1\_GT\_TH2\_INT\_EN\_SET Register (Offset = 234h) [reset = 0h]

Enable set MMR for interrupt GT\_TH2 for each voltage domain. NOTE: This MMR and the companion MMR, VTM\_GT\_TH2\_INT\_EN\_CLR are linked, which means that they are in fact a single common MMR, with 2 different write addresses/mechanisms, and thus the single common MMR updates with the writes to either MMR and reads to either of these 2 MMRs read the same content.

## Return to Summary Table

Table 14-5901. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0234h         |

## Figure 14-2926. VTM\_CFG1\_GT\_TH2\_INT\_EN\_SET Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5902. VTM\_CFG1\_GT\_TH2\_INT\_EN\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                             |
| 7:0   | INT_VD   | R/W1TS | 0h      | Interrupt enable bit for gt_th2_int from VD[7:0]. Write-operation: 0: Nothing happens. 1: Causes the bit to be set to 1. Reads return the enable settings. Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.10 VTM\_CFG1\_GT\_TH2\_INT\_EN\_CLR Register

## 14.2.2.4.2.10.1 VTM\_CFG1\_GT\_TH2\_INT\_EN\_CLR Register (Offset = 238h) [reset = 0h]

Enable clear MMR for interrupt GT\_TH2 for each voltage domain. NOTE: This MMR and the companion MMR, VTM\_GT\_TH2\_INT\_EN\_SET are linked, which means that they are in fact a single common MMR, with 2 different write addresses/mechanisms, and thus the single common MMR updates with the writes to either MMR and reads to either of these 2 MMRs read the same content.

Return to Summary Table

Table 14-5903. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0238h         |

## Figure 14-2927. VTM\_CFG1\_GT\_TH2\_INT\_EN\_CLR Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5904. VTM\_CFG1\_GT\_TH2\_INT\_EN\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                            |
| 7:0   | INT_VD   | R/W1TC | 0h      | Interrupt enable bit for gt_th2_int from VD[7:0]. Write-operation: 0: Nothing happens. 1: Causes the bit to be cleared. Reads return the enable settings. Reset Source: mod_g_rst_n |

## 14.2.2.4.2.11 VTM\_CFG1\_LT\_TH0\_INT\_RAW\_STAT\_SET Register

## 14.2.2.4.2.11.1 VTM\_CFG1\_LT\_TH0\_INT\_RAW\_STAT\_SET Register (Offset = 244h) [reset = 0h]

Interrupt RAW event status and set MMR for interrupt LT\_TH0 for each voltage domain. NOTE: This MMR and the companion MMR, VTM\_LT\_TH0\_INT\_EN\_STAT\_CLR are fully linked for write operation, but partially linked for reads, which means that they are in fact a single common MMR, with 2 different write addresses/ mechanisms, and thus the single common MMR updates with the writes to either MMR. However the reads to these 2 MMRs don't yield the same read data. Reads to *\_INT\_RAW\_STAT\_SET return the full "raw" events contents of the common linked MMR, whereas reads to MMR *\_INT\_EN\_STAT\_CLR will yield the masked-content of the linked MMR. The mask for the read is defined by the contents of the related MMR *\_INT\_EN\_SET/CLR.

Return to Summary Table

Table 14-5905. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0244h         |

## Figure 14-2928. VTM\_CFG1\_LT\_TH0\_INT\_RAW\_STAT\_SET Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5906. VTM\_CFG1\_LT\_TH0\_INT\_RAW\_STAT\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                   |
| 7:0   | INT_VD   | R/W1TS | 0h      | Interrupt pending bit set for lt_th0_int from VD[7:0]. Write-operation: 0: Nothing happens. 1: Causes the interrupt flag to be set. Used to manually force/drive an interrupt pending event. Reads return the raw pending status regardless of the corresponding enable setting. Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.12 VTM\_CFG1\_LT\_TH0\_INT\_EN\_STAT\_CLR Register

## 14.2.2.4.2.12.1 VTM\_CFG1\_LT\_TH0\_INT\_EN\_STAT\_CLR Register (Offset = 248h) [reset = 0h]

Enabled interrupt event status and clear MMR for interrupt LT\_TH0 per voltage domain. NOTE: This MMR and the companion MMR, VTM\_LT\_TH0\_INT\_RAW\_STAT\_SET are fully linked for write operation, but partially linked for reads, which means that they are in fact a single common MMR, with 2 different write addresses/ mechanisms, and thus the single common MMR updates with the writes to either MMR. However the reads to these 2 MMRs don't yield the same read data. Reads to *\_INT\_RAW\_STAT\_SET return the full "raw" events contents of the common linked MMR, whereas reads to MMR *\_INT\_EN\_STAT\_CLR will yield the masked-content of the linked MMR. The mask for the read is defined by the contents of the related MMR *\_INT\_EN\_SET/CLR.

Return to Summary Table

Table 14-5907. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0248h         |

## Figure 14-2929. VTM\_CFG1\_LT\_TH0\_INT\_EN\_STAT\_CLR Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5908. VTM\_CFG1\_LT\_TH0\_INT\_EN\_STAT\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                   |
| 7:0   | INT_VD   | R/W1TC | 0h      | Interrupt enabled pending status bit for lt_th0_int from VD[7:0]. Write- operation: 0: Nothing happens. 1: Causes the pending bit to be cleared. Reads return the enabled pending status that factors in the corresponding enable along with the pending status. Reset Source: mod_g_rst_n |

## 14.2.2.4.2.13 VTM\_CFG1\_LT\_TH0\_INT\_EN\_SET Register

## 14.2.2.4.2.13.1 VTM\_CFG1\_LT\_TH0\_INT\_EN\_SET Register (Offset = 254h) [reset = 0h]

Enable set MMR for interrupt LT\_TH0 for each voltage domain. NOTE: This MMR and the companion MMR, VTM\_LT\_TH0\_INT\_EN\_CLR are linked, which means that they are in fact a single common MMR, with 2 different write addresses/mechanisms, and thus the single common MMR updates with the writes to either MMR and reads to either of these 2 MMRs read the same content.

Return to Summary Table

Table 14-5909. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0254h         |

## Figure 14-2930. VTM\_CFG1\_LT\_TH0\_INT\_EN\_SET Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5910. VTM\_CFG1\_LT\_TH0\_INT\_EN\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                          |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                             |
| 7:0   | INT_VD   | R/W1TS | 0h      | Interrupt enable bit for lt_th0_int from VD[7:0]. Write-operation: 0: Nothing happens. 1: Causes the bit to be set to 1. Reads return the enable settings. Reset Source: mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.14 VTM\_CFG1\_LT\_TH0\_INT\_EN\_CLR Register

## 14.2.2.4.2.14.1 VTM\_CFG1\_LT\_TH0\_INT\_EN\_CLR Register (Offset = 258h) [reset = 0h]

Enable clear MMR for interrupt LT\_TH0 for each voltage domain. NOTE: This MMR and the companion MMR, VTM\_LT\_TH0\_INT\_EN\_SET are linked, which means that they are in fact a single common MMR, with 2 different write addresses/mechanisms, and thus the single common MMR updates with the writes to either MMR and reads to either of these 2 MMRs read the same content.

Return to Summary Table

Table 14-5911. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 0258h         |

## Figure 14-2931. VTM\_CFG1\_LT\_TH0\_INT\_EN\_CLR Name Register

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
| INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   | INT_VD   |
| R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5912. VTM\_CFG1\_LT\_TH0\_INT\_EN\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                            |
| 7:0   | INT_VD   | R/W1TC | 0h      | Interrupt enable bit for lt_th0_int from VD[7:0]. Write-operation: 0: Nothing happens. 1: Causes the bit to be cleared. Reads return the enable settings. Reset Source: mod_g_rst_n |

## 14.2.2.4.2.15 VTM\_CFG1\_VD\_DEVINFO\_j Register

## 14.2.2.4.2.15.1 VTM\_CFG1\_VD\_DEVINFO\_j Register (Offset = 0h) [reset = 0h]

Voltage domain a information register. The default reset values will not be necessarily overwritten. The write capability in the MMR is for having the option to debug and have software driven adjustments if necessary.

Return to Summary Table

Table 14-5913. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 0000h + formula |

## Figure 14-2932. VTM\_CFG1\_VD\_DEVINFO\_j Name Register

| 31            | 30       | 29            | 28       | 27       | 26       | 25         | 24       |
|---------------|----------|---------------|----------|----------|----------|------------|----------|
| RESERVED      | RESERVED | RESERVED      | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22            | 22       | 22            | 22       | 22       | 22       | 22         | 22       |
| 21            | 21       | 21            | 21       | 21       | 21       | 21         | 21       |
| 23 20         | 19       | 18            | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12            | 12       | 12            | 12       | 12       | 12       | 12         | 12       |
| 11            | 11       | 11            | 11       | 11       | 11       | 11         | 11       |
| 10            | 10       | 10            | 10       | 10       | 10       | 10         | 10       |
| 15 9 AVS0_SUP | 8        | RESERVED NONE |          | VD_MAP R | R/W      |            |          |
| X             | X        | X             | X        |          | 6        | 6          | 6        |
| 7             | 3        |               | 5        | 4 0      |          |            |          |
|               |          |               | 2        | 1        | 0h       | 0h         | 0h       |

## Table 14-5914. VTM\_CFG1\_VD\_DEVINFO\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:13 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 12    | AVS0_SUP | R/W    | X       | Indicates VD0 AVS class0 support. Indicates if the cVD associated with this VTM's VD MMR supports AVS-Class0: 0: No AVS-Class0. 1: Supports-AVS-Class0. Reset value is from e-fuse at module (POR) reset, efuse_vd[j]_avs_sup. Reset Source: mod_g_rst_n                                                                                                                                                                                                                                                    |
| 11:8  | VD_MAP   | R      | X       | Indicates the core voltage domain mapping of VTM VD. Device specific field. This field indicates to which SOC cVD is this VD of this VTM map to. Valid values: 0x0 to 0xE where: 0x0 = VD_RTC, not present is some SOCs, 0x1 = VD_WKUP, 0x2 = VD_MCU, 0x3 = VD_CORE, not present is some SOCs, 0x4-0xE = Mapping varies between SOCs, 0xF = not implemented. Reset value is a VTM tieoff, d_vd[j]_vd_map_ipcfg (technically a direct connection, not latched, so reset agnostic). Reset Source: mod_g_rst_n |
| 7:0   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.16 VTM\_CFG1\_VD\_OPPVID\_j Register

## 14.2.2.4.2.16.1 VTM\_CFG1\_VD\_OPPVID\_j Register (Offset = 4h) [reset = 0h]

Voltage domain a VID actual code used as reference by Firmware to set the various voltage domain supply voltages. Reset defaults are sourced from efuse for each OPP. The default reset values will not be necessarily overwritten. The write capability in the MMR is for having the option to debug and have software driven adjustments if necessary.

Return to Summary Table

Table 14-5915. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 0004h + formula |

## Figure 14-2933. VTM\_CFG1\_VD\_OPPVID\_j Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| OPP_3 | OPP_3 | OPP_3 | OPP_3 | OPP_3 | OPP_3 | OPP_3 | OPP_3 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| X     | X     | X     | X     | X     | X     | X     | X     |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| OPP_2 | OPP_2 | OPP_2 | OPP_2 | OPP_2 | OPP_2 | OPP_2 | OPP_2 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| X     | X     | X     | X     | X     | X     | X     | X     |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| OPP_1 | OPP_1 | OPP_1 | OPP_1 | OPP_1 | OPP_1 | OPP_1 | OPP_1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| X     | X     | X     | X     | X     | X     | X     | X     |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| OPP_0 | OPP_0 | OPP_0 | OPP_0 | OPP_0 | OPP_0 | OPP_0 | OPP_0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| X     | X     | X     | X     | X     | X     | X     | X     |

## Table 14-5916. VTM\_CFG1\_VD\_OPPVID\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                               |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | OPP_3   | R/W    | X       | OPP 3 default VID. VID code that represents the required VD value in this Voltage domain to operate at. Valid values are from 0x1e to 0x91. Any value outside that range indicates not implemented including 0x0. This is SOC and device/chip specific. Reset value is from e-fuse at POR, efuse_vd[j]_opp_3. Reset Source: mod_por_rst_n |
| 23:16 | OPP_2   | R/W    | X       | OPP 2 default VID. VID code that represents the required VD value in this Voltage domain to operate at. Valid values are from 0x1e to 0x91. Any value outside that range indicates not implemented including 0x0. This is SOC and device/chip specific. Reset value is from e-fuse at POR, efuse_vd[j]_opp_2. Reset Source: mod_por_rst_n |
| 15:8  | OPP_1   | R/W    | X       | OPP 1 default VID. VID code that represents the required VD value in this Voltage domain to operate at. Valid values are from 0x1e to 0x91. Any value outside that range indicates not implemented including 0x0. This is SOC and device/chip specific. Reset value is from e-fuse at POR, efuse_vd[j]_opp_1. Reset Source: mod_por_rst_n |

<!-- image -->

## Table 14-5916. VTM\_CFG1\_VD\_OPPVID\_j Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                               |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:0   | OPP_0   | R/W    | X       | OPP 0 default VID. VID code that represents the required VD value in this Voltage domain to operate at. Valid values are from 0x1e to 0x91. Any value outside that range indicates not implemented including 0x0. This is SOC and device/chip specific. Reset value is from e-fuse at POR, efuse_vd[j]_opp_0. Reset Source: mod_por_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.4.2.17 VTM\_CFG1\_VD\_EVT\_STAT\_j Register

## 14.2.2.4.2.17.1 VTM\_CFG1\_VD\_EVT\_STAT\_j Register (Offset = 8h) [reset = 0h]

Voltage domain a event and control status register.

Return to Summary Table

Table 14-5917. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 0008h + formula |

## Figure 14-2934. VTM\_CFG1\_VD\_EVT\_STAT\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26            | 25            | 24            |
|----------|----------|----------|----------|----------|---------------|---------------|---------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h            | 0h            |
| 23       | 22       | 21       | 20       | 19       | 18            | 17            | 16            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h            | 0h            |
| 15       | 14       | 13       | 12       | 11       | 10            | 9             | 8             |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h            | 0h            |
| 7        | 6        | 5        | 4        | 3        | 2             | 1             | 0             |
|          |          | RESERVED |          |          | LT_TH0_ALER T | GT_TH2_ALER T | GT_TH1_ALER T |
|          |          | NONE     |          |          | R             | R             | R             |
|          |          | 0h       |          |          | X             | X             | X             |

## Table 14-5918. VTM\_CFG1\_VD\_EVT\_STAT\_j Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                             |
|-------|--------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:3  | RESERVED     | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                |
| 2     | LT_TH0_ALERT | R      | X       | This bit reflects the status of the TH0 undertemp alert resulting from the OR of all the similar alerts produced by the temp sensors selected by VTM_VD[j]_EVT_SEL_SET.tsens_evt_sel. Reset Source: mod_g_rst_n                                                                                                                                         |
| 1     | GT_TH2_ALERT | R      | X       | This bit reflects the status of the merged temperature alert resulting from the combination of all the similar alerts produced by the temp-monitors selected as showed in field VTM_VD[j]_EVT_SEL_SET.tsens_evt_sel. This field shows the actual present level of the resulting OR function of the combined selected signals. Reset Source: mod_g_rst_n |
| 0     | GT_TH1_ALERT | R      | X       | This bit reflects the status of the merged temperature alert resulting from the OR of all the similar alerts produced by the temp-monitors selected as showed in field VTM_VD[j]_EVT_SEL_SET.tsens_evt_sel. This field shows the actual present value of the resulting OR function of the combined selected signals. Reset Source: mod_g_rst_n          |

## 14.2.2.4.2.18 VTM\_CFG1\_VD\_EVT\_SET\_j Register

## 14.2.2.4.2.18.1 VTM\_CFG1\_VD\_EVT\_SET\_j Register (Offset = Ch) [reset = 0h]

Voltage domain a event select and control set register. NOTE: This MMR and the companion MMR VTM\_VD[a]\_EVT\_SEL\_CLR are linked, which means that they are in fact a single common MMR, with 2 different write addresses/mechanisms, and thus the single common MMR updates with the writes to either MMR and reads to either of these 2 MMRs read the same content.

## Return to Summary Table

Table 14-5919. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 000Ch + formula |

## Figure 14-2935. VTM\_CFG1\_VD\_EVT\_SET\_j Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL |
| R/W1TS        | R/W1TS        | R/W1TS        | R/W1TS        | R/W1TS        | R/W1TS        | R/W1TS        | R/W1TS        |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |

## Table 14-5920. VTM\_CFG1\_VD\_EVT\_SET\_j Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-------|---------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 23:16 | TSENS_EVT_SEL | R/W1TS | 0h      | In this field we select which of the event contributions of the 8-maximum possible temp-monitors controlled by this VTM will contribute to generate the merged event/alerts of this VD. Any combination of them could be selected and varies between SOCs and VDs. Eg: 0x00 : No temp-monitor event contributes to generate the temperature events of this VD. 0x06: Temp-monitors[2,1] contribute to generate the temperature events of this VD. ... 0xFF: All 8 temp-monitors contribute to generate the temperature events of this VD. 0: Writing 0 to this field produces no effect. 1: Writing 1 to any of the bits in this field sets to 1 the corresponding bit in that field. Reset Source: mod_g_rst_n |
| 15:0  | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.19 VTM\_CFG1\_VD\_EVT\_CLR\_j Register

## 14.2.2.4.2.19.1 VTM\_CFG1\_VD\_EVT\_CLR\_j Register (Offset = 10h) [reset = 0h]

Voltage domain a event select and control clear register. NOTE: This MMR and the companion MMR VTM\_VD[a]\_EVT\_SEL\_SET are linked, which means that they are in fact a single common MMR, with 2 different write addresses/mechanisms, and thus the single common MMR updates with the writes to either MMR and reads to either of these 2 MMRs read the same content.

Return to Summary Table

Table 14-5921. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 0010h + formula |

## Figure 14-2936. VTM\_CFG1\_VD\_EVT\_CLR\_j Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL | TSENS_EVT_SEL |
| R/W1TC        | R/W1TC        | R/W1TC        | R/W1TC        | R/W1TC        | R/W1TC        | R/W1TC        | R/W1TC        |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |

## Table 14-5922. VTM\_CFG1\_VD\_EVT\_CLR\_j Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|-------|---------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| 23:16 | TSENS_EVT_SEL | R/W1TC | 0h      | In this field we select which of the event contributions of the 8-maximum possible temp-monitors controlled by this VTM will contribute to generate the merged event/alerts of this VD. Any combination of them could be selected and varies between SOCs and VDs. Eg: 0x00 : No temp-monitor event contributes to generate the temperature events of this VD. 0x06: Temp-monitors[2,1] contribute to generate the temperature events of this VD. ... 0xFF: All 8 temp-monitors contribute to generate the temperature events of this VD. 0: Writing 0 to this field produces no effect. 1: Writing 1 to any of the bits in this field clears, = 0, the corresponding bit in that field. Reset Source: mod_g_rst_n |
| 15:0  | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

## 14.2.2.4.2.20 VTM\_CFG1\_TMPSENS\_CTRL\_j Register

## 14.2.2.4.2.20.1 VTM\_CFG1\_TMPSENS\_CTRL\_j Register (Offset = 0h) [reset = 0h]

Temperature Sensor Band-gap control register for sensor j.

Return to Summary Table

## Table 14-5923. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 0000h + formula |

## Figure 14-2937. VTM\_CFG1\_TMPSENS\_CTRL\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26        | 25        | 24        |
|----------|----------|----------|----------|----------|-----------|-----------|-----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED  | RESERVED  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE      | NONE      | NONE      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h        | 0h        | 0h        |
| 23       | 22       | 21       | 20       | 19       | 18        | 17        | 16        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED  | RESERVED  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE      | NONE      | NONE      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h        | 0h        | 0h        |
| 15       | 14       | 13       | 12       | 11       | 10        | 9         | 8         |
|          |          | RESERVED |          |          | LT_TH0_EN | GT_TH2_EN | GT_TH1_EN |
|          |          | NONE     |          |          | R/W       | R/W       | R/W       |
|          |          | 0h       |          |          | 0h        | 0h        | 0h        |
| 7        | 6        | 5        | 4        | 3        | 2         | 1         | 0         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED  | RESERVED  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE      | NONE      | NONE      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h        | 0h        | 0h        |

## Table 14-5924. VTM\_CFG1\_TMPSENS\_CTRL\_j Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                             |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:11 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                |
| 10    | LT_TH0_EN | R/W    | 0h      | Enable under-threshold0 event. Temp event/level control: 0 = Don't generate output level. 1 = Enable generation of event/level high when temperature reading is < value set for threshold point 0. Reset value is POR only. Reset Source: mod_por_rst_n |
| 9     | GT_TH2_EN | R/W    | 0h      | Enable over-threshold2 event. Temp event/level control: 0 = Don't generate output level. 1 = Enable generation of event/level high when temperature reading is > value set for threshold point 2. Reset value is POR only. Reset Source: mod_por_rst_n  |
| 8     | GT_TH1_EN | R/W    | 0h      | Enable over-threshold1 event. Temp event/level control: 0 = Don't generate output level. 1 = Enable generation of event/level high when temperature reading is > value set for threshold point 1. Reset value is POR only. Reset Source: mod_por_rst_n  |
| 7:0   | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.4.2.21 VTM\_CFG1\_TMPSENS\_STAT\_j Register

## 14.2.2.4.2.21.1 VTM\_CFG1\_TMPSENS\_STAT\_j Register (Offset = 8h) [reset = 0h]

Temperature Sensor Band-gap Status register for sensor j.

Return to Summary Table

Table 14-5925. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 0008h + formula |

Figure 14-2938. VTM\_CFG1\_TMPSENS\_STAT\_j Name Register

| 31                | 30            | 29            | 28            | 27             | 26         | 25       | 24       |
|-------------------|---------------|---------------|---------------|----------------|------------|----------|----------|
| RESERVED          | RESERVED      | RESERVED      | RESERVED      | RESERVED       | RESERVED   | RESERVED | RESERVED |
| NONE              | NONE          | NONE          | NONE          | NONE           | NONE       | NONE     | NONE     |
| 0h                | 0h            | 0h            | 0h            | 0h             | 0h         | 0h       | 0h       |
| 23                | 22            | 21            | 20            | 19             | 18         | 17       | 16       |
| RESERVED          | RESERVED      | RESERVED      | RESERVED      | VD_MAP         | VD_MAP     | VD_MAP   | VD_MAP   |
| NONE              | NONE          | NONE          | NONE          |                |            |          |          |
| 0h                | 0h            | 0h            | 0h            |                |            |          |          |
| 15                | 14            | 13            | 12            | 11             | 10         | 9        | 8        |
| MAXT_OUTRG _ALERT | LT_TH0_ALER T | GT_TH2_ALER T | GT_TH1_ALER T | EOC_FC_UPD ATE | DATA_VALID | DATA_OUT | DATA_OUT |
| R                 | R             | R             | R             | R              | R          | R        | R        |
| X                 | 0h            | 0h            | 0h            | 0h             | X          | X        | X        |
| 7                 | 6             | 5             | 4             | 3              | 2          | 1        | 0        |
| DATA_OUT          | DATA_OUT      | DATA_OUT      | DATA_OUT      | DATA_OUT       | DATA_OUT   | DATA_OUT | DATA_OUT |
| R                 | R             | R             | R             | R              | R          | R        | R        |
| X                 | X             | X             | X             | X              | X          | X        | X        |

## Table 14-5926. VTM\_CFG1\_TMPSENS\_STAT\_j Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED         | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 19:16 | VD_MAP           | R      | X       | Indicates the core voltage domain placement of the temp sensor. Device specific field. This field indicates in which core voltage domain, cVD, has been physically placed the temp-monitor. Valid values: 0x0 to 0xE where: 0x0 = VD_RTC, not present is some SOCs, 0x1 = VD_WKUP, 0x2 = VD_MCU, 0x3 = VD_CORE, not present is some SOCs, 0x4-0xE = Mapping varies between SOCs, 0xF = not implemented. Reset value is a VTM tieoff at POR, d_VTM_TMPSENS[j]_STAT_vd_map_ipcfg. Reset Source: mod_por_rst_n |
| 15    | MAXT_OUTRG_ALERT | R      | X       | This bit will be driven to a level 1 for a given temperature monitor if it has its corresponding bit maxt_outrg_en = 1, and the temperature reading is reporting to be outside the max temperature supported, temp > programmed value. The level of this signal is a reflection, with some clock delays, of the temperature code reading. This is NOT an sticky bit. Reset value is POR only. Reset Source: mod_por_rst_n                                                                                   |
| 14    | LT_TH0_ALERT     | R      | 0h      | This field reflects the status of the lt_th0_alert comparator result during continuous mode. The control MMR field lt_th0_en = 1 is required for this field to become 1. Reset value is at POR or clrz. Reset Source: mod_por_rst_n                                                                                                                                                                                                                                                                         |

<!-- image -->

## Table 14-5926. VTM\_CFG1\_TMPSENS\_STAT\_j Register Field Descriptions (continued)

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 13    | GT_TH2_ALERT  | R      | 0h      | This field reflects the status of the gt_th2_alert comparator result during continuous mode. The control MMR field gt_th2_en = 1 is required for this field to become 1. Reset value is at POR or clrz. Reset Source: mod_por_rst_n                                                                                                                                                                                                                                                                                                                            |
| 12    | GT_TH1_ALERT  | R      | 0h      | This field reflects the status of the gt_th1_alert comparator result during continuous mode. The control MMR field gt_th1_en = 1 is required for this field to become 1. Reset value is at POR or clrz. Reset Source: mod_por_rst_n                                                                                                                                                                                                                                                                                                                            |
| 11    | EOC_FC_UPDATE | R      | 0h      | First time end of conversion. This field is reset to 0 every time VTM.por_rst_n or VTM_TMPSENS[j]_CTRL.clrz are active, or when continuous mode is deasserted. This bit will be set to 1 after the first time after reset release that data_valid transitions from 0 to 1, and remain at 1 until next time either of por_rst_n or VTM_TMPSENS[j]_CTRL.clrz are active, or when continuous mode is deasserted. Reset value is at POR or VTM_TMPSENS[j]_CTRL.clrz, or continuous mode deassertion. Reset Source: mod_por_rst_n                                   |
| 10    | DATA_VALID    | R      | X       | Data_valid signal value from sensor: ADC End of Conversion. End of conversion indicated by 0 to 1 transition. When high data_out(9:0) out of the temp-monitor is valid. This field doesn't reflect the instantaneous output from the temp-monitor. This field gets latched/ updated in this VTM register when the data_valid value from temp- monitor toggles. Note the data_valid sensor output is asserted for only a short time window (on the order of a few clock cycles). Reset value is at POR or VTM_TMPSENS[j]_CTRL.clrz. Reset Source: mod_por_rst_n |
| 9:0   | DATA_OUT      | R      | X       | Data_out signal value from sensor: Temperature data from the ADC in monitor. Valid after VTM_TMPSENS[j]_STAT.eoc_fc_update = 1. This value will be latched in this VTM register every time monitor output data_valid transitions from 0 to 1 (specifically one vbus cycle after data_valid asserts). Reset value is POR only. Reset Source: mod_por_rst_n                                                                                                                                                                                                      |

<!-- image -->

## 14.2.2.4.2.22 VTM\_CFG1\_TMPSENS\_TH\_j Register

## 14.2.2.4.2.22.1 VTM\_CFG1\_TMPSENS\_TH\_j Register (Offset = Ch) [reset = 0h]

Temperature Sensor Band-gap Threshold register for sensor j.

Return to Summary Table

## Table 14-5927. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 000Ch + formula |

## Figure 14-2939. VTM\_CFG1\_TMPSENS\_TH\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25      | 24      |
|----------|----------|----------|----------|----------|----------|---------|---------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | TH1_VAL | TH1_VAL |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h      | 0h      |
| 23       | 22       | 21       | 20       | 19       | 18       | 17      | 16      |
| TH1_VAL  | TH1_VAL  | TH1_VAL  | TH1_VAL  | TH1_VAL  | TH1_VAL  | TH1_VAL | TH1_VAL |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h      | 0h      |
| 15       | 14       | 13       | 12       | 11       | 10       | 9       | 8       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | TH0_VAL | TH0_VAL |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h      | 0h      |
| 7        | 6        | 5        | 4        | 3        | 2        | 1       | 0       |
| TH0_VAL  | TH0_VAL  | TH0_VAL  | TH0_VAL  | TH0_VAL  | TH0_VAL  | TH0_VAL | TH0_VAL |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h      | 0h      |

## Table 14-5928. VTM\_CFG1\_TMPSENS\_TH\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:26 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 25:16 | TH1_VAL  | R/W    | 0h      | Threshold point-1, thpt1, temp-value. Is a 10-bit temperature reference value. This is the 10-bit value that represents a high temperature point, as per sensor spec, with which to compare the present temperature reading, same 10-bit format. If the current temperature reading is > th1_val[9:0] and gt_th1_en=1, that will cause the VTM to set the gt_th1_alert output. Once the current temp reading =< th1_val[9:0] then gt_th1_alert output will go to 0. Reset value is at POR only. Reset Source: mod_por_rst_n |
| 15:10 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 9:0   | TH0_VAL  | R/W    | 0h      | Threshold point-0, thpt0, temp-value. Is a 10-bit temperature reference value. This is the 10-bit value that represents a high temperature point, as per sensor spec, with which to compare the present temperature reading, same 10-bit format. If the current temperature reading is < th0_val[9:0] and lt_th0_en=1, that will cause the VTM to set the lt_th0_alert output. Once the current temp reading => th0_val[9:0] then lt_th0_alert output will go to 0. Reset value is at POR only. Reset Source: mod_por_rst_n |

## 14.2.2.4.2.23 VTM\_CFG1\_TMPSENS\_TH2\_j Register

## 14.2.2.4.2.23.1 VTM\_CFG1\_TMPSENS\_TH2\_j Register (Offset = 10h) [reset = 0h]

Temperature Sensor Band-gap Threshold register 2 for sensor j.

Return to Summary Table

## Table 14-5929. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 0010h + formula |

## Figure 14-2940. VTM\_CFG1\_TMPSENS\_TH2\_j Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | TH2_VAL  | TH2_VAL  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      | R/W      |
|          |          |          |          |          |          | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| TH2_VAL  | TH2_VAL  | TH2_VAL  | TH2_VAL  | TH2_VAL  | TH2_VAL  | TH2_VAL  | TH2_VAL  |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5930. VTM\_CFG1\_TMPSENS\_TH2\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 9:0   | TH2_VAL  | R/W    | 0h      | Threshold point-2, thpt2, temp-value. Is a 10-bit temperature reference value. This is the 10-bit value that represents a high temperature point, as per sensor spec, with which to compare the present temperature reading, same 10-bit format. If the current temperature reading is > th2_val[9:0] and gt_th2_en=1, that will cause the VTM to set the gt_th2_alert output. Once the current temp reading =< th2_val[9:0] then gt_th2_alert output will go to 0. Reset value is at POR only. Reset Source: mod_por_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.24 VTM\_CFG2\_CLK\_CTRL Register

## 14.2.2.4.2.24.1 VTM\_CFG2\_CLK\_CTRL Register (Offset = 8h) [reset = 0h]

VTM clock related control MMR. The default reset values will not be necessarily overwritten. The write capability in the MMR is for having the option to debug and have software driven adjustments if necessary. The e-fuse value is sampled from input port efuse\_tsens\_clk\_src\_div. The tsens\_clks\_src\_div field is Device specific.

Return to Summary Table

Table 14-5931. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 1008h         |

## Figure 14-2941. VTM\_CFG2\_CLK\_CTRL Name Register

| 31             | 30       | 29       | 28            | 27            | 26            | 25            | 24            |
|----------------|----------|----------|---------------|---------------|---------------|---------------|---------------|
| TSENS_CLK_S EL | RESERVED | RESERVED | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| R/W            | NONE     | NONE     | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h             | 0h       | 0h       | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23             | 22       | 21       | 20            | 19            | 18            | 17            | 16            |
| RESERVED       | RESERVED | RESERVED | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE           | NONE     | NONE     | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h             | 0h       | 0h       | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15             | 14       | 13       | 12            | 11            | 10            | 9             | 8             |
| RESERVED       | RESERVED | RESERVED | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE           | NONE     | NONE     | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h             | 0h       | 0h       | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7              | 6        | 5        | 4             | 3             | 2             | 1             | 0             |
| RESERVED       | RESERVED | RESERVED | TSENS_CLK_DIV | TSENS_CLK_DIV | TSENS_CLK_DIV | TSENS_CLK_DIV | TSENS_CLK_DIV |
| NONE           | NONE     | NONE     | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h             | 0h       | 0h       | 0h            | 0h            | 0h            | 0h            | 0h            |

## Table 14-5932. VTM\_CFG2\_CLK\_CTRL Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                               |
|-------|---------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | TSENS_CLK_SEL | R/W    | 0h      | Temperature sensor clock source selector. Device specific. 0 = fix_ref_clk as source. 1 = fix_ref2_clk as source. Reset value is at POR only. Reset Source: mod_por_rst_n                                                                                                                                                                                                                                                 |
| 30:5  | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 4:0   | TSENS_CLK_DIV | R/W    | 0h      | Temperature sensor clock source divider selector. Device specific. Default set by e-fuse or tie-off. Divider uses select reference clock as source. 1 = 2x divide. ... 15 = 16x divide. ... 63 = 64x divide. Setting the value to 0 (1x divide) prevents any further clock divider programming unless the clock divider is reset. Reset value is from e-fuse at POR, efuse_tsens_clk_src_div. Reset Source: mod_por_rst_n |

## 14.2.2.4.2.25 VTM\_CFG2\_MISC\_CTRL Register

## 14.2.2.4.2.25.1 VTM\_CFG2\_MISC\_CTRL Register (Offset = Ch) [reset = 0h]

VTM miscellaneous control bits.

Return to Summary Table

## Table 14-5933. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 100Ch         |

## Figure 14-2942. VTM\_CFG2\_MISC\_CTRL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24                        |
|----------|----------|----------|----------|----------|----------|----------|---------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                        |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16                        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                        |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                        |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | ANY_MAXT_O UTRG_ALERT_ EN |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W                       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                        |

## Table 14-5934. VTM\_CFG2\_MISC\_CTRL Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                         |
|-------|--------------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED                 | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                            |
| 0     | ANY_MAXT_OUTRG_AL ERT_EN | R/W    | 0h      | This bit when enabled will cause the VTM's output therm_maxtemp_outrange_alert to be driven high, if any of the sources for the maxt_outrg_alert, is set high. Whenever all the maxt_outrg_alert enabled sensor alerts, out of the 8 possible are back to 0 then the output, therm_maxtemp_outrange_alert, will also return to 0. Reset is at POR only. Reset Source: mod_por_rst_n |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.26 VTM\_CFG2\_MISC\_CTRL2 Register

## 14.2.2.4.2.26.1 VTM\_CFG2\_MISC\_CTRL2 Register (Offset = 10h) [reset = 0h]

VTM miscellaneous control bits.

Return to Summary Table

## Table 14-5935. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 1010h         |

## Figure 14-2943. VTM\_CFG2\_MISC\_CTRL2 Name Register

| 31                    | 30                    | 29                    | 28                    | 27                    | 26                    | 25                    | 24                    |
|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|-----------------------|
| RESERVED              | RESERVED              | RESERVED              | RESERVED              | RESERVED              | RESERVED              | MAXT_OUTRG_ALERT_THR0 | MAXT_OUTRG_ALERT_THR0 |
| NONE                  | NONE                  | NONE                  | NONE                  | NONE                  | NONE                  | R/W                   | R/W                   |
| 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    |
| 23                    | 22                    | 21                    | 20                    | 19                    | 18                    | 17                    | 16                    |
| MAXT_OUTRG_ALERT_THR0 | MAXT_OUTRG_ALERT_THR0 | MAXT_OUTRG_ALERT_THR0 | MAXT_OUTRG_ALERT_THR0 | MAXT_OUTRG_ALERT_THR0 | MAXT_OUTRG_ALERT_THR0 | MAXT_OUTRG_ALERT_THR0 | MAXT_OUTRG_ALERT_THR0 |
| R/W                   | R/W                   | R/W                   | R/W                   | R/W                   | R/W                   | R/W                   | R/W                   |
| 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    |
| 15                    | 14                    | 13                    | 12                    | 11                    | 10                    | 9                     | 8                     |
| RESERVED              | RESERVED              | RESERVED              | RESERVED              | RESERVED              | RESERVED              | MAXT_OUTRG_ALERT_THR  | MAXT_OUTRG_ALERT_THR  |
| NONE                  | NONE                  | NONE                  | NONE                  | NONE                  | NONE                  | R/W                   | R/W                   |
| 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    |
| 7                     | 6                     | 5                     | 4                     | 3                     | 2                     | 1                     | 0                     |
| MAXT_OUTRG_ALERT_THR  | MAXT_OUTRG_ALERT_THR  | MAXT_OUTRG_ALERT_THR  | MAXT_OUTRG_ALERT_THR  | MAXT_OUTRG_ALERT_THR  | MAXT_OUTRG_ALERT_THR  | MAXT_OUTRG_ALERT_THR  | MAXT_OUTRG_ALERT_THR  |
| R/W                   | R/W                   | R/W                   | R/W                   | R/W                   | R/W                   | R/W                   | R/W                   |
| 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    | 0h                    |

## Table 14-5936. VTM\_CFG2\_MISC\_CTRL2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                  |
|-------|------------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:26 | RESERVED               | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                     |
| 25:16 | MAXT_OUTRG_ALERT_T HR0 | R/W    | 0h      | This defines the global max temperature out of range safe sample value. If the alert is enabled globally and for the sensor and the sensor reads a value <= this value then the alert is cleared after being triggered. This safe threshold defines at what temp the alert can be cleared. Reset is at POR only. Reset Source: mod_por_rst_n |
| 15:10 | RESERVED               | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                     |
| 9:0   | MAXT_OUTRG_ALERT_T HR  | R/W    | 0h      | This defines the global max temperature out of range sample value. If the alert is enabled globally and for the sensor and the sensor reads a value >= this value then the alert is triggered. Reset is at POR only. Reset Source: mod_por_rst_n                                                                                             |

## 14.2.2.4.2.27 VTM\_CFG2\_SAMPLE\_CTRL Register

## 14.2.2.4.2.27.1 VTM\_CFG2\_SAMPLE\_CTRL Register (Offset = 20h) [reset = 0h]

VTM sample related control MMR. The default reset values will not be necessarily overwritten. The write capability in the MMR is for having the option to debug and have software driven adjustments if necessary. The e-fuse value is sampled from input port efuse\_sample\_clk\_cnt. The sample\_clk\_cnt field is Device specific.

Return to Summary Table

Table 14-5937. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 1020h         |

## Figure 14-2944. VTM\_CFG2\_SAMPLE\_CTRL Name Register

| 31             | 30             | 29             | 28             | 27             | 26             | 25             | 24             |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|
| RESERVED       | RESERVED       | RESERVED       | RESERVED       | RESERVED       | RESERVED       | RESERVED       | RESERVED       |
| NONE           | NONE           | NONE           | NONE           | NONE           | NONE           | NONE           | NONE           |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
| 23             | 22             | 21             | 20             | 19             | 18             | 17             | 16             |
| RESERVED       | RESERVED       | RESERVED       | RESERVED       | RESERVED       | RESERVED       | RESERVED       | RESERVED       |
| NONE           | NONE           | NONE           | NONE           | NONE           | NONE           | NONE           | NONE           |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
| 15             | 14             | 13             | 12             | 11             | 10             | 9              | 8              |
| SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT |
| R/W            | R/W            | R/W            | R/W            | R/W            | R/W            | R/W            | R/W            |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
| 7              | 6              | 5              | 4              | 3              | 2              | 1              | 0              |
| SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT | SAMPLE_PER_CNT |
| R/W            | R/W            | R/W            | R/W            | R/W            | R/W            | R/W            | R/W            |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |

## Table 14-5938. VTM\_CFG2\_SAMPLE\_CTRL Register Field Descriptions

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-------|----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 15:0  | SAMPLE_PER_CNT | R/W    | 0h      | Temperature sensor sample period count selector. Device specific. Default set by e-fuse or tie-off. This defines the sample period or number of sensor clocks between consecutive samples of the sensor allowed, from the start of the previous sample request to the start of the next sample request. After the sample is received the sensor status MMR fields will not be updated and the sensor will remain disabled. Reset value is from e-fuse at POR, efuse_sample_per_cnt. Reset Source: mod_por_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.4.2.28 VTM\_CFG2\_TMPSENS\_CTRL\_j Register

## 14.2.2.4.2.28.1 VTM\_CFG2\_TMPSENS\_CTRL\_j Register (Offset = 0h) [reset = 40h]

Temperature Sensor Band-gap control register for sensor j.

Return to Summary Table

Table 14-5939. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 1000h + formula |

Figure 14-2945. VTM\_CFG2\_TMPSENS\_CTRL\_j Name Register

| 31       | 30       | 29       | 28       | 27             | 26       | 25       | 24       |
|----------|----------|----------|----------|----------------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED       | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE           | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h             | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19             | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED       | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE           | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h             | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11             | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | MAXT_OUTRG _EN | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | R/W            | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h             | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3              | 2        | 1        | 0        |
| RESERVED | CLRZ     | SOC      | CONT     | RESERVED       | RESERVED | RESERVED | RESERVED |
| NONE     | R/W      | R/W      | R/W      | NONE           | NONE     | NONE     | NONE     |
| 0h       | 1h       | 0h       | 0h       | 0h             | 0h       | 0h       | 0h       |

## Table 14-5940. VTM\_CFG2\_TMPSENS\_CTRL\_j Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                                                 |
|-------|---------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                    |
| 11    | MAXT_OUTRG_EN | R/W    | 0h      | Enable out-of-range event. This bit enables generation of the alert in case the given temperature sensors generates a temp code above a programmed max. 0 = Don't generate alert. 1 = Generate alert. Reset value is POR only. Reset Source: mod_por_rst_n                                  |
| 10:7  | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                    |
| 6     | CLRZ          | R/W    | 1h      | Temp-Monitor control: 0 = Reset all Temp-monitor digital outputs. 1 = Allow operation of sensor. Reset value is POR only. Reset Source: mod_por_rst_n                                                                                                                                       |
| 5     | SOC           | R/W    | 0h      | Temp-Monitor control: ADC Start of Conversion. A transition from 0 to 1 starts a new ADC conversion cycle. The bit with automatically clear when the conversion has completed. This mode is not valid when already in continuous mode. Reset value is POR only. Reset Source: mod_por_rst_n |
| 4     | CONT          | R/W    | 0h      | Temp-Monitor control: ADC Continuous mode. Setting this mode enables the VTM to continuously monitor the sensor automatically. Each sample period the sensor will be accessed and the results captured. Reset value is POR only. Reset Source: mod_por_rst_n                                |

<!-- image -->

## Table 14-5940. VTM\_CFG2\_TMPSENS\_CTRL\_j Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 3:0   | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

## 14.2.2.4.2.29 VTM\_CFG2\_TMPSENS\_TRIM\_j Register

## 14.2.2.4.2.29.1 VTM\_CFG2\_TMPSENS\_TRIM\_j Register (Offset = 4h) [reset = 0h]

Temperature Sensor Band-gap trim values register for sensor j. The default reset values will not be necessarily overwritten. The write capability in the MMR is for having the option to debug and have software driven adjustments if necessary.

Return to Summary Table

Table 14-5941. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 1004h + formula |

Figure 14-2946. VTM\_CFG2\_TMPSENS\_TRIM\_j Name Register

| 31       | 30       | 29               | 28       | 27       | 26       | 25         | 24            |
|----------|----------|------------------|----------|----------|----------|------------|---------------|
| RESERVED | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED      |
| 22       | 22       | 22               | 22       | 22       | 22       | 22         | 22            |
| 21       | 21       | 21               | 21       | 21       | 21       | 21         | 21            |
| 23 20 15 | 19       | 18               | 17       | 16       | RESERVED | NONE 0h 14 | 13            |
| 12       | 12       | 12               | 12       | 12       | 12       | 12         | 12            |
| 11       | 11       | 11               | 11       | 11       | 11       | 11         | 11            |
| 10       | 10       | 10               | 10       | 10       | 10       | 10         | 10            |
| 9 7      | 8        | RESERVED NONE 0h | 6        | 5 0      | 4        | 3          | TRIMO R/W X 2 |
| 1        | 1        |                  |          |          |          |            |               |
| RESERVED | RESERVED |                  |          |          |          |            |               |
| X        |          | 0h               |          |          |          |            |               |

## Table 14-5942. VTM\_CFG2\_TMPSENS\_TRIM\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                 |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------|
| 31:14 | RESERVED | NONE   | 0h      | Reserved                                                                                                                    |
| 13:8  | TRIMO    | R/W    | X       | Trim offset bits in the temp sensor. Reset value is from e-fuse at POR, efuse_tmpsens[j]_trimo. Reset Source: mod_por_rst_n |
| 7:5   | RESERVED | NONE   | 0h      | Reserved                                                                                                                    |
| 4:0   | TRIMG    | R/W    | X       | Trim gain bits in the temp sensor. Reset value is from e-fuse at POR, efuse_tmpsens[j]_trimg. Reset Source: mod_por_rst_n   |

## 14.2.2.4.2.30 ECC\_AGGR\_REV Register

## 14.2.2.4.2.30.1 ECC\_AGGR\_REV Register (Offset = 0h) [reset = 66A02A01h]

Revision parameters

Return to Summary Table

## Table 14-5943. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 2000h         |

## Figure 14-2947. ECC\_AGGR\_REV Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| SCHEME    | SCHEME    | BU        | BU        | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 1h        | 1h        | 2h        | 2h        | 6A0h      | 6A0h      | 6A0h      | 6A0h      |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 6A0h      | 6A0h      | 6A0h      | 6A0h      | 6A0h      | 6A0h      | 6A0h      | 6A0h      |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| REVRTL    | REVRTL    | REVRTL    | REVRTL    | REVRTL    | REVMAJ    | REVMAJ    | REVMAJ    |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 5h        | 5h        | 5h        | 5h        | 5h        | 2h        | 2h        | 2h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| CUSTOM    | CUSTOM    | REVMIN    | REVMIN    | REVMIN    | REVMIN    | REVMIN    | REVMIN    |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 1h        | 1h        | 1h        | 1h        | 1h        | 1h        |

## Table 14-5944. ECC\_AGGR\_REV Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description    |
|-------|-----------|--------|---------|----------------|
| 31:30 | SCHEME    | R      | 1h      | Scheme         |
| 29:28 | BU        | R      | 2h      | bu             |
| 27:16 | MODULE_ID | R      | 6A0h    | Module ID      |
| 15:11 | REVRTL    | R      | 5h      | RTL version    |
| 10:8  | REVMAJ    | R      | 2h      | Major version  |
| 7:6   | CUSTOM    | R      | 0h      | Custom version |
| 5:0   | REVMIN    | R      | 1h      | Minor version  |

<!-- image -->

<!-- image -->

## 14.2.2.4.2.31 ECC\_AGGR\_VECTOR Register

## 14.2.2.4.2.31.1 ECC\_AGGR\_VECTOR Register (Offset = 8h) [reset = 0h]

ECC Vector Register

Return to Summary Table

## Table 14-5945. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 2008h         |

## Figure 14-2948. ECC\_AGGR\_VECTOR Name Register

| 31               | 30               | 29               | 28               | 27               | 26               | 25               | 24               |
|------------------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|
| RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RD_SVBUS_D ONE   |
| NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | R/W1TC           |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 23               | 22               | 21               | 20               | 19               | 18               | 17               | 16               |
| RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 15               | 14               | 13               | 12               | 11               | 10               | 9                | 8                |
| RD_SVBUS         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       |
| R/W1TS           | NONE             | NONE             | NONE             | NONE             | R/W              | R/W              | R/W              |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 7                | 6                | 5                | 4                | 3                | 2                | 1                | 0                |
| ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |

## Table 14-5946. ECC\_AGGR\_VECTOR Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                    |
|-------|------------------|--------|---------|------------------------------------------------------------------------------------------------|
| 31:25 | RESERVED         | NONE   | 0h      | Reserved                                                                                       |
| 24    | RD_SVBUS_DONE    | R/W1TC | 0h      | Status to indicate if read on serial VBUS is complete, write of any value will clear this bit. |
| 23:16 | RD_SVBUS_ADDRESS | R/W    | 0h      | Read address                                                                                   |
| 15    | RD_SVBUS         | R/W1TS | 0h      | Write 1 to trigger a read on the serial VBUS                                                   |
| 14:11 | RESERVED         | NONE   | 0h      | Reserved                                                                                       |
| 10:0  | ECC_VECTOR       | R/W    | 0h      | Value written to select the corresponding ECC RAM for control or status                        |

## 14.2.2.4.2.32 ECC\_AGGR\_STAT Register

## 14.2.2.4.2.32.1 ECC\_AGGR\_STAT Register (Offset = Ch) [reset = 4h]

Misc Status

Return to Summary Table

## Table 14-5947. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 200Ch         |

## Figure 14-2949. ECC\_AGGR\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | NUM_RAMS | NUM_RAMS | NUM_RAMS |
| NONE     | NONE     | NONE     | NONE     | NONE     | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 4h       | 4h       | 4h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 4h       | 4h       | 4h       | 4h       | 4h       | 4h       | 4h       | 4h       |

## Table 14-5948. ECC\_AGGR\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------|
| 31:11 | RESERVED | NONE   | 0h      | Reserved                                                    |
| 10:0  | NUM_RAMS | R      | 4h      | Indicates the number of RAMS serviced by the ECC aggregator |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.4.2.33 ECC\_AGGR\_RESERVED\_SVBUS\_j Register

## 14.2.2.4.2.33.1 ECC\_AGGR\_RESERVED\_SVBUS\_j Register (Offset = 10h) [reset = 0h]

Reference other documents that contain the ECC RAM wrapper and EDC controller serial vbus register sets.

Return to Summary Table

## Table 14-5949. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_VTM0       | 00B0 2010h + formula |

## Figure 14-2950. ECC\_AGGR\_RESERVED\_SVBUS\_j Name Register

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

## Table 14-5950. ECC\_AGGR\_RESERVED\_SVBUS\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description               |
|-------|---------|--------|---------|---------------------------|
| 31:0  | DATA    | R/W    | 0h      | Serial VBUS register data |

## 14.2.2.4.2.34 ECC\_AGGR\_SEC\_EOI\_REG Register

## 14.2.2.4.2.34.1 ECC\_AGGR\_SEC\_EOI\_REG Register (Offset = 3Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-5951. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 203Ch         |

## Figure 14-2951. ECC\_AGGR\_SEC\_EOI\_REG Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EOI_WR   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5952. ECC\_AGGR\_SEC\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.4.2.35 ECC\_AGGR\_SEC\_STATUS\_REG0 Register

## 14.2.2.4.2.35.1 ECC\_AGGR\_SEC\_STATUS\_REG0 Register (Offset = 40h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

Table 14-5953. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 2040h         |

Figure 14-2952. ECC\_AGGR\_SEC\_STATUS\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                                                                                                 | 26                                                                    | 25                                       | 24           |
|----------|----------|----------|----------|----------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|------------------------------------------|--------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                           | RESERVED                                                              | RESERVED                                 | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                               | NONE                                                                  | NONE                                     | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                 | 0h                                                                    | 0h                                       | 0h           |
| 23       | 22       | 21       | 20       | 19                                                                                                 | 18                                                                    | 17                                       | 16           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                           | RESERVED                                                              | RESERVED                                 | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                               | NONE                                                                  | NONE                                     | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                 | 0h                                                                    | 0h                                       | 0h           |
| 15       | 14       | 13       | 12       | 11                                                                                                 | 10                                                                    | 9                                        | 8            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                           | RESERVED                                                              | RESERVED                                 | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                               | NONE                                                                  | NONE                                     | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                 | 0h                                                                    | 0h                                       | 0h           |
| 7        | 6        | 5        | 4        | 3                                                                                                  | 2                                                                     | 1                                        | 0            |
|          |          | RESERVED |          | K3VTM_N16FF C_CFG_CBAS S_CFG_SCR_S CR_K3VTM_N1 6FFC_CFG_CB ASS_CFG_SC R_SCR_EDC_ CTRL_BUSEC C_PEND | K3VTM_N16FF C_CFG_CBAS S_VBUSP_P2P _BRIDGE_VBU SP_BRIDGE_B USECC_PEND | K3VTM_N16FF C_MMR_EDC_ CTRL_BUSEC C_PEND | ECCAGG_PEN D |
|          |          |          |          | R/W1TS                                                                                             | R/W1TS                                                                | R/W1TS                                   | R/W1TS       |
|          |          |          |          | 0h                                                                                                 | 0h                                                                    | 0h                                       | 0h           |

Table 14-5954. ECC\_AGGR\_SEC\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field                                                                                           | Type   | Reset   | Description                                                                                                              |
|-------|-------------------------------------------------------------------------------------------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED                                                                                        | NONE   | 0h      | Reserved                                                                                                                 |
| 3     | K3VTM_N16FFC_CFG_C BASS_CFG_SCR_SCR_K 3VTM_N16FFC_CFG_CB ASS_CFG_SCR_SCR_E DC_CTRL_BUSECC_PE ND | R/W1TS | 0h      | Interrupt Pending Status for k3vtm_n16ffc_cfg_cbass_cfg_scr_scr_k3vtm_n16ffc_cfg_cbass_cfg _scr_scr_edc_ctrl_busecc_pend |
| 2     | K3VTM_N16FFC_CFG_C BASS_VBUSP_P2P_BRI DGE_VBUSP_BRIDGE_B USECC_PEND                             | R/W1TS | 0h      | Interrupt Pending Status for k3vtm_n16ffc_cfg_cbass_vbusp_p2p_bridge_vbusp_bridge_busecc_ pend                           |
| 1     | K3VTM_N16FFC_MMR_E DC_CTRL_BUSECC_PE ND                                                         | R/W1TS | 0h      | Interrupt Pending Status for k3vtm_n16ffc_mmr_edc_ctrl_busecc_pend                                                       |
| 0     | ECCAGG_PEND                                                                                     | R/W1TS | 0h      | Interrupt Pending Status for eccagg_pend                                                                                 |

## 14.2.2.4.2.36 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register

## 14.2.2.4.2.36.1 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register (Offset = 80h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

## Table 14-5955. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 2080h         |

## Figure 14-2953. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                                                                                                        | 26                                                                           | 25                                              | 24                 |
|----------|----------|----------|----------|-----------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|-------------------------------------------------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 23       | 22       | 21       | 20       | 19                                                                                                        | 18                                                                           | 17                                              | 16                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 15       | 14       | 13       | 12       | 11                                                                                                        | 10                                                                           | 9                                               | 8                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 7        | 6        | 5        | 4        | 3                                                                                                         | 2                                                                            | 1                                               | 0                  |
|          | RESERVED |          |          | K3VTM_N16FF C_CFG_CBAS S_CFG_SCR_S CR_K3VTM_N1 6FFC_CFG_CB ASS_CFG_SC R_SCR_EDC_ CTRL_BUSEC C_ENABLE_SE T | K3VTM_N16FF C_CFG_CBAS S_VBUSP_P2P _BRIDGE_VBU SP_BRIDGE_B USECC_ENAB LE_SET | K3VTM_N16FF C_MMR_EDC_ CTRL_BUSEC C_ENABLE_SE T | ECCAGG_ENA BLE_SET |
| NONE     | NONE     | NONE     | NONE     | R/W1TS                                                                                                    | R/W1TS                                                                       | R/W1TS                                          | R/W1TS             |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |

## Table 14-5956. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field                                                                                                 | Type   | Reset   | Description                                                                                                                   |
|-------|-------------------------------------------------------------------------------------------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED                                                                                              | NONE   | 0h      | Reserved                                                                                                                      |
| 3     | K3VTM_N16FFC_CFG_C BASS_CFG_SCR_SCR_K 3VTM_N16FFC_CFG_CB ASS_CFG_SCR_SCR_E DC_CTRL_BUSECC_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for k3vtm_n16ffc_cfg_cbass_cfg_scr_scr_k3vtm_n16ffc_cfg_cbass_cfg _scr_scr_edc_ctrl_busecc_pend |
| 2     | K3VTM_N16FFC_CFG_C BASS_VBUSP_P2P_BRI DGE_VBUSP_BRIDGE_B USECC_ENABLE_SET                             | R/W1TS | 0h      | Interrupt Enable Set Register for k3vtm_n16ffc_cfg_cbass_vbusp_p2p_bridge_vbusp_bridge_busecc_ pend                           |
| 1     | K3VTM_N16FFC_MMR_E DC_CTRL_BUSECC_EN ABLE_SET                                                         | R/W1TS | 0h      | Interrupt Enable Set Register for k3vtm_n16ffc_mmr_edc_ctrl_busecc_pend                                                       |

<!-- image -->

<!-- image -->

## Table 14-5956. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register Field Descriptions (continued)

|   Bit | Field             | Type   | Reset   | Description                                   |
|-------|-------------------|--------|---------|-----------------------------------------------|
|     0 | ECCAGG_ENABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for eccagg_pend |

## 14.2.2.4.2.37 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register

## 14.2.2.4.2.37.1 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register (Offset = C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

Table 14-5957. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 20C0h         |

## Figure 14-2954. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                                                                                                        | 26                                                                           | 25                                              | 24                 |
|----------|----------|----------|----------|-----------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|-------------------------------------------------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 23       | 22       | 21       | 20       | 19                                                                                                        | 18                                                                           | 17                                              | 16                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 15       | 14       | 13       | 12       | 11                                                                                                        | 10                                                                           | 9                                               | 8                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 7        | 6        | 5        | 4        | 3                                                                                                         | 2                                                                            | 1                                               | 0                  |
|          | RESERVED |          |          | K3VTM_N16FF C_CFG_CBAS S_CFG_SCR_S CR_K3VTM_N1 6FFC_CFG_CB ASS_CFG_SC R_SCR_EDC_ CTRL_BUSEC C_ENABLE_CL R | K3VTM_N16FF C_CFG_CBAS S_VBUSP_P2P _BRIDGE_VBU SP_BRIDGE_B USECC_ENAB LE_CLR | K3VTM_N16FF C_MMR_EDC_ CTRL_BUSEC C_ENABLE_CL R | ECCAGG_ENA BLE_CLR |
| NONE     | NONE     | NONE     | NONE     | R/W1TC                                                                                                    | R/W1TC                                                                       | R/W1TC                                          | R/W1TC             |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |

## Table 14-5958. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field                                                                                                 | Type   | Reset   | Description                                                                                                                     |
|-------|-------------------------------------------------------------------------------------------------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED                                                                                              | NONE   | 0h      | Reserved                                                                                                                        |
| 3     | K3VTM_N16FFC_CFG_C BASS_CFG_SCR_SCR_K 3VTM_N16FFC_CFG_CB ASS_CFG_SCR_SCR_E DC_CTRL_BUSECC_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for k3vtm_n16ffc_cfg_cbass_cfg_scr_scr_k3vtm_n16ffc_cfg_cbass_cfg _scr_scr_edc_ctrl_busecc_pend |
| 2     | K3VTM_N16FFC_CFG_C BASS_VBUSP_P2P_BRI DGE_VBUSP_BRIDGE_B USECC_ENABLE_CLR                             | R/W1TC | 0h      | Interrupt Enable Clear Register for k3vtm_n16ffc_cfg_cbass_vbusp_p2p_bridge_vbusp_bridge_busecc_ pend                           |
| 1     | K3VTM_N16FFC_MMR_E DC_CTRL_BUSECC_EN ABLE_CLR                                                         | R/W1TC | 0h      | Interrupt Enable Clear Register for k3vtm_n16ffc_mmr_edc_ctrl_busecc_pend                                                       |

<!-- image -->

<!-- image -->

## Table 14-5958. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register Field Descriptions (continued)

|   Bit | Field             | Type   | Reset   | Description                                     |
|-------|-------------------|--------|---------|-------------------------------------------------|
|     0 | ECCAGG_ENABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for eccagg_pend |

## 14.2.2.4.2.38 ECC\_AGGR\_DED\_EOI\_REG Register

## 14.2.2.4.2.38.1 ECC\_AGGR\_DED\_EOI\_REG Register (Offset = 13Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-5959. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 213Ch         |

## Figure 14-2955. ECC\_AGGR\_DED\_EOI\_REG Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EOI_WR   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-5960. ECC\_AGGR\_DED\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.4.2.39 ECC\_AGGR\_DED\_STATUS\_REG0 Register

## 14.2.2.4.2.39.1 ECC\_AGGR\_DED\_STATUS\_REG0 Register (Offset = 140h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

## Table 14-5961. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 2140h         |

Figure 14-2956. ECC\_AGGR\_DED\_STATUS\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                                                                                                 | 26                                                                    | 25                                       | 24           |
|----------|----------|----------|----------|----------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|------------------------------------------|--------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                           | RESERVED                                                              | RESERVED                                 | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                               | NONE                                                                  | NONE                                     | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                 | 0h                                                                    | 0h                                       | 0h           |
| 23       | 22       | 21       | 20       | 19                                                                                                 | 18                                                                    | 17                                       | 16           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                           | RESERVED                                                              | RESERVED                                 | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                               | NONE                                                                  | NONE                                     | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                 | 0h                                                                    | 0h                                       | 0h           |
| 15       | 14       | 13       | 12       | 11                                                                                                 | 10                                                                    | 9                                        | 8            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                           | RESERVED                                                              | RESERVED                                 | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                               | NONE                                                                  | NONE                                     | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                 | 0h                                                                    | 0h                                       | 0h           |
| 7        | 6        | 5        | 4        | 3                                                                                                  | 2                                                                     | 1                                        | 0            |
|          |          | RESERVED |          | K3VTM_N16FF C_CFG_CBAS S_CFG_SCR_S CR_K3VTM_N1 6FFC_CFG_CB ASS_CFG_SC R_SCR_EDC_ CTRL_BUSEC C_PEND | K3VTM_N16FF C_CFG_CBAS S_VBUSP_P2P _BRIDGE_VBU SP_BRIDGE_B USECC_PEND | K3VTM_N16FF C_MMR_EDC_ CTRL_BUSEC C_PEND | ECCAGG_PEN D |
|          |          |          |          | R/W1TS                                                                                             | R/W1TS                                                                | R/W1TS                                   | R/W1TS       |
|          |          |          |          | 0h                                                                                                 | 0h                                                                    | 0h                                       | 0h           |

Table 14-5962. ECC\_AGGR\_DED\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field                                                                                           | Type   | Reset   | Description                                                                                                              |
|-------|-------------------------------------------------------------------------------------------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED                                                                                        | NONE   | 0h      | Reserved                                                                                                                 |
| 3     | K3VTM_N16FFC_CFG_C BASS_CFG_SCR_SCR_K 3VTM_N16FFC_CFG_CB ASS_CFG_SCR_SCR_E DC_CTRL_BUSECC_PE ND | R/W1TS | 0h      | Interrupt Pending Status for k3vtm_n16ffc_cfg_cbass_cfg_scr_scr_k3vtm_n16ffc_cfg_cbass_cfg _scr_scr_edc_ctrl_busecc_pend |
| 2     | K3VTM_N16FFC_CFG_C BASS_VBUSP_P2P_BRI DGE_VBUSP_BRIDGE_B USECC_PEND                             | R/W1TS | 0h      | Interrupt Pending Status for k3vtm_n16ffc_cfg_cbass_vbusp_p2p_bridge_vbusp_bridge_busecc_ pend                           |
| 1     | K3VTM_N16FFC_MMR_E DC_CTRL_BUSECC_PE ND                                                         | R/W1TS | 0h      | Interrupt Pending Status for k3vtm_n16ffc_mmr_edc_ctrl_busecc_pend                                                       |
| 0     | ECCAGG_PEND                                                                                     | R/W1TS | 0h      | Interrupt Pending Status for eccagg_pend                                                                                 |

## 14.2.2.4.2.40 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register

## 14.2.2.4.2.40.1 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register (Offset = 180h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

## Table 14-5963. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 2180h         |

## Figure 14-2957. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                                                                                                        | 26                                                                           | 25                                              | 24                 |
|----------|----------|----------|----------|-----------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|-------------------------------------------------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 23       | 22       | 21       | 20       | 19                                                                                                        | 18                                                                           | 17                                              | 16                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 15       | 14       | 13       | 12       | 11                                                                                                        | 10                                                                           | 9                                               | 8                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 7        | 6        | 5        | 4        | 3                                                                                                         | 2                                                                            | 1                                               | 0                  |
|          | RESERVED |          |          | K3VTM_N16FF C_CFG_CBAS S_CFG_SCR_S CR_K3VTM_N1 6FFC_CFG_CB ASS_CFG_SC R_SCR_EDC_ CTRL_BUSEC C_ENABLE_SE T | K3VTM_N16FF C_CFG_CBAS S_VBUSP_P2P _BRIDGE_VBU SP_BRIDGE_B USECC_ENAB LE_SET | K3VTM_N16FF C_MMR_EDC_ CTRL_BUSEC C_ENABLE_SE T | ECCAGG_ENA BLE_SET |
| NONE     | NONE     | NONE     | NONE     | R/W1TS                                                                                                    | R/W1TS                                                                       | R/W1TS                                          | R/W1TS             |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |

## Table 14-5964. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field                                                                                                 | Type   | Reset   | Description                                                                                                                   |
|-------|-------------------------------------------------------------------------------------------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED                                                                                              | NONE   | 0h      | Reserved                                                                                                                      |
| 3     | K3VTM_N16FFC_CFG_C BASS_CFG_SCR_SCR_K 3VTM_N16FFC_CFG_CB ASS_CFG_SCR_SCR_E DC_CTRL_BUSECC_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for k3vtm_n16ffc_cfg_cbass_cfg_scr_scr_k3vtm_n16ffc_cfg_cbass_cfg _scr_scr_edc_ctrl_busecc_pend |
| 2     | K3VTM_N16FFC_CFG_C BASS_VBUSP_P2P_BRI DGE_VBUSP_BRIDGE_B USECC_ENABLE_SET                             | R/W1TS | 0h      | Interrupt Enable Set Register for k3vtm_n16ffc_cfg_cbass_vbusp_p2p_bridge_vbusp_bridge_busecc_ pend                           |
| 1     | K3VTM_N16FFC_MMR_E DC_CTRL_BUSECC_EN ABLE_SET                                                         | R/W1TS | 0h      | Interrupt Enable Set Register for k3vtm_n16ffc_mmr_edc_ctrl_busecc_pend                                                       |

<!-- image -->

<!-- image -->

## Table 14-5964. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register Field Descriptions (continued)

|   Bit | Field             | Type   | Reset   | Description                                   |
|-------|-------------------|--------|---------|-----------------------------------------------|
|     0 | ECCAGG_ENABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for eccagg_pend |

## 14.2.2.4.2.41 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register

## 14.2.2.4.2.41.1 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register (Offset = 1C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

Table 14-5965. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 21C0h         |

Figure 14-2958. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                                                                                                        | 26                                                                           | 25                                              | 24                 |
|----------|----------|----------|----------|-----------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|-------------------------------------------------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 23       | 22       | 21       | 20       | 19                                                                                                        | 18                                                                           | 17                                              | 16                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 15       | 14       | 13       | 12       | 11                                                                                                        | 10                                                                           | 9                                               | 8                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                                                                                                  | RESERVED                                                                     | RESERVED                                        | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE                                                                                                      | NONE                                                                         | NONE                                            | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |
| 7        | 6        | 5        | 4        | 3                                                                                                         | 2                                                                            | 1                                               | 0                  |
|          | RESERVED |          |          | K3VTM_N16FF C_CFG_CBAS S_CFG_SCR_S CR_K3VTM_N1 6FFC_CFG_CB ASS_CFG_SC R_SCR_EDC_ CTRL_BUSEC C_ENABLE_CL R | K3VTM_N16FF C_CFG_CBAS S_VBUSP_P2P _BRIDGE_VBU SP_BRIDGE_B USECC_ENAB LE_CLR | K3VTM_N16FF C_MMR_EDC_ CTRL_BUSEC C_ENABLE_CL R | ECCAGG_ENA BLE_CLR |
| NONE     | NONE     | NONE     | NONE     | R/W1TC                                                                                                    | R/W1TC                                                                       | R/W1TC                                          | R/W1TC             |
| 0h       | 0h       | 0h       | 0h       | 0h                                                                                                        | 0h                                                                           | 0h                                              | 0h                 |

## Table 14-5966. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field                                                                                                 | Type   | Reset   | Description                                                                                                                     |
|-------|-------------------------------------------------------------------------------------------------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------|
| 31:4  | RESERVED                                                                                              | NONE   | 0h      | Reserved                                                                                                                        |
| 3     | K3VTM_N16FFC_CFG_C BASS_CFG_SCR_SCR_K 3VTM_N16FFC_CFG_CB ASS_CFG_SCR_SCR_E DC_CTRL_BUSECC_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for k3vtm_n16ffc_cfg_cbass_cfg_scr_scr_k3vtm_n16ffc_cfg_cbass_cfg _scr_scr_edc_ctrl_busecc_pend |
| 2     | K3VTM_N16FFC_CFG_C BASS_VBUSP_P2P_BRI DGE_VBUSP_BRIDGE_B USECC_ENABLE_CLR                             | R/W1TC | 0h      | Interrupt Enable Clear Register for k3vtm_n16ffc_cfg_cbass_vbusp_p2p_bridge_vbusp_bridge_busecc_ pend                           |
| 1     | K3VTM_N16FFC_MMR_E DC_CTRL_BUSECC_EN ABLE_CLR                                                         | R/W1TC | 0h      | Interrupt Enable Clear Register for k3vtm_n16ffc_mmr_edc_ctrl_busecc_pend                                                       |

<!-- image -->

<!-- image -->

## Table 14-5966. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register Field Descriptions (continued)

|   Bit | Field             | Type   | Reset   | Description                                     |
|-------|-------------------|--------|---------|-------------------------------------------------|
|     0 | ECCAGG_ENABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for eccagg_pend |

## 14.2.2.4.2.42 ECC\_AGGR\_AGGR\_ENABLE\_SET Register

## 14.2.2.4.2.42.1 ECC\_AGGR\_AGGR\_ENABLE\_SET Register (Offset = 200h) [reset = 0h]

AGGR interrupt enable set Register

Return to Summary Table

## Table 14-5967. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 2200h         |

## Figure 14-2959. ECC\_AGGR\_AGGR\_ENABLE\_SET Name Register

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
|          |          | RESERVED |          |          |          | TIMEOUT  | PARITY   |
|          |          | NONE     |          |          |          | R/W1TS   | R/W1TS   |
|          |          | 0h       |          |          |          | 0h       | 0h       |

## Table 14-5968. ECC\_AGGR\_AGGR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                      |
| 1     | TIMEOUT  | R/W1TS | 0h      | interrupt enable set for svbus timeout errors |
| 0     | PARITY   | R/W1TS | 0h      | interrupt enable set for parity errors        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.2.2.4.2.43 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register

## 14.2.2.4.2.43.1 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register (Offset = 204h) [reset = 0h]

AGGR interrupt enable clear Register

Return to Summary Table

## Table 14-5969. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 2204h         |

## Figure 14-2960. ECC\_AGGR\_AGGR\_ENABLE\_CLR Name Register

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
|          |          | RESERVED |          |          |          | TIMEOUT  | PARITY   |
|          |          | NONE     |          |          |          | R/W1TC   | R/W1TC   |
|          |          | 0h       |          |          |          | 0h       | 0h       |

## Table 14-5970. ECC\_AGGR\_AGGR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                        |
| 1     | TIMEOUT  | R/W1TC | 0h      | interrupt enable clear for svbus timeout errors |
| 0     | PARITY   | R/W1TC | 0h      | interrupt enable clear for parity errors        |

## 14.2.2.4.2.44 ECC\_AGGR\_AGGR\_STATUS\_SET Register

## 14.2.2.4.2.44.1 ECC\_AGGR\_AGGR\_STATUS\_SET Register (Offset = 208h) [reset = 0h]

AGGR interrupt status set Register

Return to Summary Table

## Table 14-5971. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_VTM0       | 00B0 2208h         |

## Figure 14-2961. ECC\_AGGR\_AGGR\_STATUS\_SET Name Register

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

## Table 14-5972. ECC\_AGGR\_AGGR\_STATUS\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                      |
| 3:2   | TIMEOUT  | R/WI   | 0h      | interrupt status set for svbus timeout errors |
| 1:0   | PARITY   | R/WI   | 0h      | interrupt status set for parity errors        |

<!-- image -->