## 4.7 Data Movement Architecture

## 4.7.1 Data Movement Subsystem (DMSS)

This section contains the integration details for the DMSS module on this device. For Further information, see the Data Movement Subsystem (DMSS) section of the Data Movement Architecture chapter

## 4.7.1.1 DMSS Unsupported Features

The following features are not supported on this family of devices:

- Ring Accelerator QM and CREDENTIAL Modes

## 4.7.1.2 Global Event Map

The global event map for all DMSS events is shown in Table 4-115

## Table 4-115. Global Event Map

| Destination               | Destination         | Offset          | PSIL Routed Slots   | Actual Slots   |
|---------------------------|---------------------|-----------------|---------------------|----------------|
| DMSS Instance or External | Port                | Offset          | PSIL Routed Slots   | Actual Slots   |
| DMSS                      | DMSS INTAGGR SEVI   | 0 (0k)          | 8192 (8k)           | 1536           |
| DMSS                      | DMSS INTAGGR MEVI   | 8192 (8k)       | 2048 (2k)           | 128            |
| DMSS                      | DMSS INTAGGR GEVI   | 10240 (10k)     | 2048 (2k)           | 256            |
| External                  | DMSC IA SEVI        | 18432 (18k)     | 2048 (2k)           | -              |
| DMSS                      | DMSS INTAGGR LEVI   | 32768 (32k)     | 32 (0.03k)          | 32             |
| External                  | PDMA_MAIN0 LEVI     | 41984 (41.000k) | 128                 | -              |
| External                  | PDMA_MAIN1 LEVI     | 42112 (41.125k) | 128                 | -              |
| DMSS                      | DMSS BCDMA Triggers | 50176 (49k)     | 1024 (1k)           | 164            |

## 4.7.1.3 PSI-L System Thread Map

## Table 4-116. PSI-L System Thread Map

| Thread Number      | NAV Instance   | Endpoint        |
|--------------------|----------------|-----------------|
| 0x0000             | DMSS           | PSILCFG CFGSTRM |
| 0x0020             | DMSS           | PKTDMA CFGSTRM  |
| 0x0021             | DMSS           | BCDMA CFGSTRM   |
| 0x1000-0x1fff      | DMSS           | PKTDMA Threads  |
| 0x2000-0x2fff      | DMSS           | BCDMA Threads   |
| 0x3000-0x42ff      | DMSS           | Reserved        |
| 0x4300-0x43ff      | DMSS           | PDMA_MAIN0      |
| 0x4400-0x44ff      | DMSS           | PDMA_MAIN1      |
| 0x4500-0x45ff      | DMSS           | PDMA_MCASP      |
| tblr 0x4600-0x46ff | DMSS           | CPSW2           |
| 0x4700-0x47ff      | DMSS           | CSI             |
| 0x4800-0x74ff      | DMSS           | Reserved        |
| 0x7500-0x7506      | DMSS           | SAUL0           |

## 4.7.1.4 DMASS Integration

## Table 4-117. DMASS Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| DMASS0     | ✓      |       |        |

<!-- image -->

<!-- image -->

## 4.7.1.5 DMASS\_BCDMA\_0 Integration

## Table 4-118. DMASS\_BCDMA\_0 Module Allocations

| Instance       | MAIN   | MCU   | WKUP   |
|----------------|--------|-------|--------|
| DMASS0_BCDMA_0 | ✓      |       |        |

## 4.7.1.6 DMASS\_CBASS\_0 Integration

## Table 4-119. DMASS\_CBASS\_0 Module Allocations

| Instance       | MAIN   | MCU   | WKUP   |
|----------------|--------|-------|--------|
| DMASS0_CBASS_0 | ✓      |       |        |

## 4.7.1.7 DMASS\_COMMON\_0 Integration

## Table 4-120. DMASS\_COMMON\_0 Module Allocations

| Instance        | MAIN   | MCU   | WKUP   |
|-----------------|--------|-------|--------|
| DMASS0_COMMON_0 | ✓      |       |        |

## 4.7.1.8 DMASS\_ECC\_AGGR\_0 Integration

## Table 4-121. DMASS\_ECC\_AGGR\_0 Module Allocations

| Instance          | MAIN   | MCU   | WKUP   |
|-------------------|--------|-------|--------|
| DMASS0_ECC_AGGR_0 | ✓      |       |        |

## Table 4-122. Clock Integration for DMASS\_ECC\_AGGR\_0

| Module Instance    | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|--------------------|----------------------|----------------|---------------------------|---------------|
| DMASS0_ECC_AGGR _0 | FICLK                | MAIN_SYSCLK0/4 |                           | None          |

## Table 4-123. Hardware Requests for DMASS\_ECC\_AGGR\_0

| Module Instance    | Module Interrupt Signal                         | Destination Interrupt Input   | Destination   | Description                         | Type   |
|--------------------|-------------------------------------------------|-------------------------------|---------------|-------------------------------------|--------|
| DMASS0_ECC_AGG R_0 | DMASS0_ECC_AGG R_0_ecc_corrected_er r_level_0   | ESM0_esm_lvl_event _9         | ESM0          | DMASS0_ECC_AGGR_0 interrupt request | level  |
| DMASS0_ECC_AGG R_0 | DMASS0_ECC_AGG R_0_ecc_uncorrected _err_level_0 | ESM0_esm_lvl_event _10        | ESM0          | DMASS0_ECC_AGGR_0 interrupt request | level  |

## 4.7.1.9 DMASS\_INTAGGR\_0 Integration

## Table 4-124. DMASS\_INTAGGR\_0 Module Allocations

| Instance         | MAIN   | MCU   | WKUP   |
|------------------|--------|-------|--------|
| DMASS0_INTAGGR_0 | ✓      |       |        |

## Table 4-125. Hardware Requests for DMASS\_INTAGGR\_0

| Module Instance   | Module Interrupt Signal                 | Destination Interrupt Input   | Destination   | Description                        | Type   |
|-------------------|-----------------------------------------|-------------------------------|---------------|------------------------------------|--------|
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 0 | GICSS0_spi_64                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 1 | GICSS0_spi_65                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 2 | GICSS0_spi_66                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |

<!-- image -->

## Table 4-125. Hardware Requests for DMASS\_INTAGGR\_0 (continued)

| Module Instance   | Module Interrupt Signal                  | Destination Interrupt Input   | Destination   | Description                        | Type   |
|-------------------|------------------------------------------|-------------------------------|---------------|------------------------------------|--------|
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 3  | GICSS0_spi_67                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 4  | GICSS0_spi_68                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 5  | GICSS0_spi_69                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 6  | GICSS0_spi_70                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 7  | GICSS0_spi_71                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 8  | GICSS0_spi_72                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 9  | GICSS0_spi_73                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 10 | GICSS0_spi_74                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 11 | GICSS0_spi_75                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 12 | GICSS0_spi_76                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 13 | GICSS0_spi_77                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 14 | GICSS0_spi_78                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 15 | GICSS0_spi_79                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 16 | GICSS0_spi_80                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 17 | GICSS0_spi_81                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 18 | GICSS0_spi_82                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 19 | GICSS0_spi_83                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 20 | GICSS0_spi_84                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Interrupt Signal                  | Destination Interrupt Input   | Destination   | Description                        | Type   |
|-------------------|------------------------------------------|-------------------------------|---------------|------------------------------------|--------|
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 21 | GICSS0_spi_85                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 22 | GICSS0_spi_86                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 23 | GICSS0_spi_87                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 24 | GICSS0_spi_88                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 25 | GICSS0_spi_89                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 26 | GICSS0_spi_90                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 27 | GICSS0_spi_91                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 28 | GICSS0_spi_92                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 29 | GICSS0_spi_93                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 30 | GICSS0_spi_94                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 31 | GICSS0_spi_95                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 32 | GICSS0_spi_96                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 33 | GICSS0_spi_97                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 34 | GICSS0_spi_98                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 35 | GICSS0_spi_99                 | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 36 | GICSS0_spi_100                | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 37 | GICSS0_spi_101                | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 38 | GICSS0_spi_102                | GICSS0        | DMASS0_INTAGGR_0 interrupt request | level  |

## Table 4-125. Hardware Requests for DMASS\_INTAGGR\_0 (continued)

<!-- image -->

## Table 4-125. Hardware Requests for DMASS\_INTAGGR\_0 (continued)

| Module Instance   | Module Interrupt Signal                  | Destination Interrupt Input   | Destination        | Description                        | Type   |
|-------------------|------------------------------------------|-------------------------------|--------------------|------------------------------------|--------|
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 39 | GICSS0_spi_103                | GICSS0             | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 40 | WKUP_R5FSS0_COR E0_intr_64    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 41 | WKUP_R5FSS0_COR E0_intr_65    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 42 | WKUP_R5FSS0_COR E0_intr_66    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 43 | WKUP_R5FSS0_COR E0_intr_67    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 44 | WKUP_R5FSS0_COR E0_intr_68    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 45 | WKUP_R5FSS0_COR E0_intr_69    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 46 | WKUP_R5FSS0_COR E0_intr_70    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 47 | WKUP_R5FSS0_COR E0_intr_71    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 48 | WKUP_R5FSS0_COR E0_intr_72    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 49 | WKUP_R5FSS0_COR E0_intr_73    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 50 | WKUP_R5FSS0_COR E0_intr_74    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 51 | WKUP_R5FSS0_COR E0_intr_75    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 52 | WKUP_R5FSS0_COR E0_intr_76    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 53 | WKUP_R5FSS0_COR E0_intr_77    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 54 | WKUP_R5FSS0_COR E0_intr_78    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 55 | WKUP_R5FSS0_COR E0_intr_79    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 56 | WKUP_R5FSS0_COR E0_intr_80    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Interrupt Signal                  | Destination Interrupt Input   | Destination        | Description                        | Type   |
|-------------------|------------------------------------------|-------------------------------|--------------------|------------------------------------|--------|
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 57 | WKUP_R5FSS0_COR E0_intr_81    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 58 | WKUP_R5FSS0_COR E0_intr_82    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 59 | WKUP_R5FSS0_COR E0_intr_83    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 60 | WKUP_R5FSS0_COR E0_intr_84    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 61 | WKUP_R5FSS0_COR E0_intr_85    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 62 | WKUP_R5FSS0_COR E0_intr_86    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 63 | WKUP_R5FSS0_COR E0_intr_87    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 64 | WKUP_R5FSS0_COR E0_intr_88    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 65 | WKUP_R5FSS0_COR E0_intr_89    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 66 | WKUP_R5FSS0_COR E0_intr_90    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 67 | WKUP_R5FSS0_COR E0_intr_91    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 68 | WKUP_R5FSS0_COR E0_intr_92    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 69 | WKUP_R5FSS0_COR E0_intr_93    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 70 | WKUP_R5FSS0_COR E0_intr_94    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 71 | WKUP_R5FSS0_COR E0_intr_95    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 72 | WKUP_R5FSS0_COR E0_intr_8     | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 73 | WKUP_R5FSS0_COR E0_intr_9     | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 74 | WKUP_R5FSS0_COR E0_intr_10    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |

## Table 4-125. Hardware Requests for DMASS\_INTAGGR\_0 (continued)

<!-- image -->

## Table 4-125. Hardware Requests for DMASS\_INTAGGR\_0 (continued)

| Module Instance   | Module Interrupt Signal                   | Destination Interrupt Input   | Destination        | Description                        | Type   |
|-------------------|-------------------------------------------|-------------------------------|--------------------|------------------------------------|--------|
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 75  | WKUP_R5FSS0_COR E0_intr_11    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 76  | WKUP_R5FSS0_COR E0_intr_12    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 77  | WKUP_R5FSS0_COR E0_intr_13    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 78  | WKUP_R5FSS0_COR E0_intr_14    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 79  | WKUP_R5FSS0_COR E0_intr_15    | WKUP_R5FSS0_COR E0 | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 80  | ICSSM0_pr1_slv_intr_ 21       | ICSSM0             | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 81  | ICSSM0_pr1_slv_intr_ 29       | ICSSM0             | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 82  | ICSSM0_pr1_slv_intr_ 30       | ICSSM0             | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 83  | ICSSM0_pr1_slv_intr_ 31       | ICSSM0             | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 168 | MCU_M4FSS0_CORE 0_nvic_32     | MCU_M4FSS0_CORE 0  | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 169 | MCU_M4FSS0_CORE 0_nvic_33     | MCU_M4FSS0_CORE 0  | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 170 | MCU_M4FSS0_CORE 0_nvic_34     | MCU_M4FSS0_CORE 0  | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 171 | MCU_M4FSS0_CORE 0_nvic_35     | MCU_M4FSS0_CORE 0  | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 172 | MCU_M4FSS0_CORE 0_nvic_54     | MCU_M4FSS0_CORE 0  | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 173 | MCU_M4FSS0_CORE 0_nvic_55     | MCU_M4FSS0_CORE 0  | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 174 | MCU_M4FSS0_CORE 0_nvic_56     | MCU_M4FSS0_CORE 0  | DMASS0_INTAGGR_0 interrupt request | level  |
| DMASS0_INTAGGR_ 0 | DMASS0_INTAGGR_ 0_intaggr_vintr_pend_ 175 | MCU_M4FSS0_CORE 0_nvic_57     | MCU_M4FSS0_CORE 0  | DMASS0_INTAGGR_0 interrupt request | level  |

<!-- image -->

## 4.7.1.10 DMASS\_IPCSS\_0 Integration

## Table 4-126. DMASS\_IPCSS\_0 Module Allocations

| Instance       | MAIN   | MCU   | WKUP   |
|----------------|--------|-------|--------|
| DMASS0_IPCSS_0 | ✓      |       |        |

## 4.7.1.11 DMASS\_PKTDMA\_0 Integration

## Table 4-127. DMASS\_PKTDMA\_0 Module Allocations

Instance

DMASS0\_PKTDMA\_0

## 4.7.1.12 DMASS\_PSILCFG\_0 Integration

## Table 4-128. DMASS\_PSILCFG\_0 Module Allocations

Instance

DMASS0\_PSILCFG\_0

## 4.7.1.13 DMASS\_PSILSS\_0 Integration

## Table 4-129. DMASS\_PSILSS\_0 Module Allocations

Instance

DMASS0\_PSILSS\_0

## 4.7.1.14 DMASS\_RINGACC\_0 Integration

## Table 4-130. DMASS\_RINGACC\_0 Module Allocations

Instance

DMASS0\_RINGACC\_0

## 4.7.1.15 DMASS\_SEC\_PROXY\_0 Integration

## Table 4-131. DMASS\_SEC\_PROXY\_0 Module Allocations

Instance

DMASS0\_SEC\_PROXY\_0

MAIN

✓

MCU

MAIN

✓

MCU

MAIN

✓

MCU

MAIN

✓

MCU

MAIN

✓

MCU

WKUP

WKUP

WKUP

WKUP

WKUP

## 4.7.2 Peripheral DMA (PDMA)

This section contains the integration details for the PDMA module on this device. For Further information, see the Peripheral DMA (PDMA) section of the Data Movement Architecture chapter

## 4.7.2.1 PDMA Unsupported Features

The following features are not supported on this family of devices:

- Dynamic Transfer Requests
- Cross-Channel Triggering

## 4.7.2.2 PDMA Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| PDMA2      | ✓      |       |        |
| PDMA0      | ✓      |       |        |
| PDMA1      | ✓      |       |        |

## Table 4-132. PDMA Module Allocations

## Table 4-133. Integration Attributes for PDMA

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies            |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|-------------------------|
| PDMA2             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| PDMA0             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| PDMA1             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |

## Table 4-134. Clock Integration for PDMA

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| PDMA2             | FICLK                | MAIN_SYSCLK0/2 |                           | None          |
| PDMA0             | VCLK                 | MAIN_SYSCLK0/4 |                           | None          |
| PDMA1             | VCLK                 | MAIN_SYSCLK0/4 |                           | None          |

## Table 4-135. Reset Integration for PDMA

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| PDMA2             | PSC0     | PDMA2 reset   |
| PDMA0             | PSC0     | PDMA0 reset   |
| PDMA1             | PSC0     | PDMA1 reset   |

## Table 4-136. Hardware Requests for PDMA

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination   | Description             | Type   |
|-------------------|---------------------------|-------------------------------|---------------|-------------------------|--------|
| PDMA0             | PDMA0_ecc_ded_pen d_0     | ESM0_esm_lvl_event _88        | ESM0          | PDMA0 interrupt request | level  |
| PDMA0             | PDMA0_ecc_sec_pen d_0     | ESM0_esm_lvl_event _15        | ESM0          | PDMA0 interrupt request | level  |
| PDMA1             | PDMA1_ecc_ded_pen d_0     | ESM0_esm_lvl_event _89        | ESM0          | PDMA1 interrupt request | level  |
| PDMA1             | PDMA1_ecc_sec_pen d_0     | ESM0_esm_lvl_event _28        | ESM0          | PDMA1 interrupt request | level  |

<!-- image -->