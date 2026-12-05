## 4.11 Memory Interfaces

## 4.11.1 Flash Subsystem (FSS)

This section contains the integration details for the Flash Subsystem on this device. For Further information, see the Flash Subsystem (FSS) section of the Peripherals chapter

## 4.11.1.1 FSS Unsupported Features

For more information, see Section 4.11.2.1, OSPI Not Supported Features .

## 4.11.1.2 FSS Integration

## Table 4-175. FSS Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| FSS0       | ✓      |       |        |

## 4.11.1.3 FSS\_FSAS\_0 Integration

## Table 4-176. FSS\_FSAS\_0 Module Allocations

| Instance    | MAIN   | MCU   | WKUP   |
|-------------|--------|-------|--------|
| FSS0_FSAS_0 | ✓      |       |        |

## Table 4-177. Clock Integration for FSS\_FSAS\_0

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description                    |
|-------------------|----------------------|----------------|---------------------------|--------------------------------|
| FSS0_FSAS_0       | FICLK                | MAIN_SYSCLK0   |                           | functional and interface clock |

## Table 4-178. Hardware Requests for FSS\_FSAS\_0

| Module Instance   | Module Interrupt Signal          | Destination Interrupt Input   | Destination   | Description                   | Type   |
|-------------------|----------------------------------|-------------------------------|---------------|-------------------------------|--------|
| FSS0_FSAS_0       | FSS0_FSAS_0_ecc_i ntr_err_pend_0 | ESM0_esm_lvl_event _141       | ESM0          | FSS0_FSAS_0 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.11.2 Octal Serial Peripheral Interface (OSPI)

This section contains the integration details for the OSPI module on this device. For Further information, see the Octal Serial Peripheral Interface (OSPI) section of the Peripherals chapter

## 4.11.2.1 OSPI Unsupported Features

The following features are not supported on this family of devices:

- OSPI PDMA. Use CPU-triggered block DMA
- OSPI Clock Phase/Polarity Modes 1,2,3
- Reset Pins OSPI0\_RESET\_OUT2, OSPI0\_RESET\_OUT3

## 4.11.2.2 FSS\_OSPI\_0 Integration

## Table 4-179. FSS\_OSPI\_0 Module Allocations

| Instance    | MAIN   | MCU   | WKUP   |
|-------------|--------|-------|--------|
| FSS0_OSPI_0 | ✓      |       |        |

## Table 4-180. Clock Integration for FSS\_OSPI\_0

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                  | Description                |
|-------------------|----------------------|--------------------------|------------------------------------------|----------------------------|
| FSS0_OSPI_0       | HCLK                 | MAIN_SYSCLK0             |                                          | data transfer clock        |
| FSS0_OSPI_0       | PCLK                 | MAIN_SYSCLK0             |                                          | configuration clock        |
| FSS0_OSPI_0       | RFCLK                | MAIN_PLL0_HSDIV1_ CLKOUT | MAIN_CTRL_MMR_C FG0_OSPI0_CLKSEL[ 0:0]=0 | functional reference clock |
| FSS0_OSPI_0       | RFCLK                | MAIN_PLL1_HSDIV5_ CLKOUT | MAIN_CTRL_MMR_C FG0_OSPI0_CLKSEL[ 0:0]=1 | functional reference clock |

## Table 4-181. Hardware Requests for FSS\_OSPI\_0

| Module Instance   | Module Interrupt Signal                 | Destination Interrupt Input   | Destination        | Description                   | Type   |
|-------------------|-----------------------------------------|-------------------------------|--------------------|-------------------------------|--------|
| FSS0_OSPI_0       | FSS0_OSPI_0_ospi_e cc_corr_lvl_intr_0   | ESM0_esm_lvl_event _11        | ESM0               | FSS0_OSPI_0 interrupt request | level  |
| FSS0_OSPI_0       | FSS0_OSPI_0_ospi_e cc_uncorr_lvl_intr_0 | ESM0_esm_lvl_event _74        | ESM0               | FSS0_OSPI_0 interrupt request | level  |
| FSS0_OSPI_0       | FSS0_OSPI_0_ospi_l vl_intr_0            | GICSS0_spi_171                | GICSS0             | FSS0_OSPI_0 interrupt request | level  |
| FSS0_OSPI_0       | FSS0_OSPI_0_ospi_l vl_intr_0            | ICSSM0_pr1_slv_intr_ 26       | ICSSM0             | FSS0_OSPI_0 interrupt request | level  |
| FSS0_OSPI_0       | FSS0_OSPI_0_ospi_l vl_intr_0            | WKUP_R5FSS0_COR E0_intr_171   | WKUP_R5FSS0_COR E0 | FSS0_OSPI_0 interrupt request | level  |

## 4.11.3 General-Purpose Memory Controller (GPMC)

This section contains the integration details for the GPMC module on this device. For Further information, see the General-Purpose Memory Controller (GPMC) section of the Peripherals chapter

## 4.11.3.1 GPMC Unsupported Features

The following features are not supported on this family of devices:

- Pins GPMC\_CS[7:4]n are not pinned out
- Pins GPMC\_A[27:23] are not pinned out
- Pins GPMC\_AD[31:16] are not pinned out
- Pins GPMC\_WAIT[3:2] are not pinned out
- Pins GPMC\_BE[3:2]n are not pinned out

## 4.11.3.2 GPMC Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| GPMC0      | ✓      |       |        |

## Table 4-182. GPMC Module Allocations

## Table 4-183. Integration Attributes for GPMC

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| GPMC0             | PSC0                     | GP_Core_CTL    | LPSC_GPMC       |      15 | OFF       | YES             | LPSC_main_IP   |

## Table 4-184. Clock Integration for GPMC

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description                    |
|-------------------|----------------------|----------------|---------------------------|--------------------------------|
| GPMC0             | FICLK                | GPMC_FCLK      |                           | functional and interface clock |
| GPMC0             | ICLK                 | MAIN_SYSCLK0/2 |                           | None                           |

## Table 4-185. Reset Integration for GPMC

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| GPMC0             | PSC0     | GPMC0 reset   |

## Table 4-186. Hardware Requests for GPMC

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input             | Destination        | Description             | Type   |
|-------------------|---------------------------|-----------------------------------------|--------------------|-------------------------|--------|
| GPMC0             | GPMC0_gpmc_sdmar eq_0     | DMASS0_INTAGGR_ 0_intaggr_levi_pend_2 6 | DMASS0_INTAGGR_ 0  | GPMC0 interrupt request | level  |
| GPMC0             | GPMC0_gpmc_sinterr upt_0  | GICSS0_spi_138                          | GICSS0             | GPMC0 interrupt request | level  |
| GPMC0             | GPMC0_gpmc_sinterr upt_0  | WKUP_R5FSS0_COR E0_intr_103             | WKUP_R5FSS0_COR E0 | GPMC0 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.11.4 Error Location Module (ELM)

This section contains the integration details for the ELM module on this device. For Further information, see the Error Location Module (ELM) section of the Peripherals chapter

## 4.11.4.1 ELM Unsupported Features

The following features are not supported on this family of devices:

- There are no unsupported features

## 4.11.4.2 ELM Integration

## Table 4-187. ELM Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| ELM0       | ✓      |       |        |

## Table 4-188. Integration Attributes for ELM

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| ELM0              | PSC0                     | GP_Core_CTL    | LPSC_GPMC       |      15 | OFF       | YES             | LPSC_main_IP   |

## Table 4-189. Clock Integration for ELM

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description                    |
|-------------------|----------------------|----------------|---------------------------|--------------------------------|
| ELM0              | FICLK                | MAIN_SYSCLK0/4 |                           | functional and interface clock |

## Table 4-190. Reset Integration for ELM

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| ELM0              | PSC0     | ELM0 reset    |

## Table 4-191. Hardware Requests for ELM

| Module Instance   | Module Interrupt Signal          | Destination Interrupt Input   | Destination        | Description            | Type   |
|-------------------|----------------------------------|-------------------------------|--------------------|------------------------|--------|
| ELM0              | ELM0_elm_porocpsint errupt_lvl_0 | GICSS0_spi_164                | GICSS0             | ELM0 interrupt request | level  |
| ELM0              | ELM0_elm_porocpsint errupt_lvl_0 | WKUP_R5FSS0_COR E0_intr_164   | WKUP_R5FSS0_COR E0 | ELM0 interrupt request | level  |

## 4.11.5 Multimedia Card Secure Digital (MMCSD)

This section contains the integration details for the MMCSD module on this device. For Further information, see the Multimedia Card Secure Digital (MMCSD) section of the Peripherals chapter

## 4.11.5.1 MMCSD Unsupported Features

The following features are not supported on this family of devices:

- The following apply to 4-bit MMCSD instances:
- -SD Card busy LED - Not pinned out
- -High Speed DDR
- The following apply to 8-bit MMCSD instances:
- -SD Card busy LED - Not pinned out
- -SD/SDIO/MMC Cards (Removable) - no support for 4-pin/8-pin muxing
- -SD Card Detect Pin - Not pinned out
- -SD Card Write Protect Pin - Not pinned out
- -High Speed DDR

## 4.11.5.2 MMCSD Integration

## Table 4-192. MMCSD Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| MMCSD0     | ✓      |       |        |

## Table 4-193. Integration Attributes for MMCSD

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| MMCSD0            | PSC0                     | GP_Core_CTL    | LPSC_emmc_8b    |      20 | OFF       | YES             | LPSC_main_IP   |

## Table 4-194. Clock Integration for MMCSD

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                  | Description      |
|-------------------|----------------------|--------------------------|------------------------------------------|------------------|
| MMCSD0            | ICLK                 | MAIN_SYSCLK0/2           |                                          | interface clock  |
| MMCSD0            | FCLK                 | MAIN_PLL0_HSDIV5_ CLKOUT | MAIN_CTRL_MMR_C FG0_EMMC0_CLKSE L[0:0]=0 | functional clock |
| MMCSD0            | FCLK                 | MAIN_PLL2_HSDIV2_ CLKOUT | MAIN_CTRL_MMR_C FG0_EMMC0_CLKSE L[0:0]=1 | functional clock |

## Table 4-195. Reset Integration for MMCSD

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| MMCSD0            | PSC0     | MMCSD0 reset  |

## Table 4-196. Hardware Requests for MMCSD

| Module Instance   | Module Interrupt Signal                  | Destination Interrupt Input   | Destination        | Description              | Type   |
|-------------------|------------------------------------------|-------------------------------|--------------------|--------------------------|--------|
| MMCSD0            | MMCSD0_emmcsdss _intr_0                  | GICSS0_spi_165                | GICSS0             | MMCSD0 interrupt request | level  |
| MMCSD0            | MMCSD0_emmcsdss _intr_0                  | WKUP_R5FSS0_COR E0_intr_161   | WKUP_R5FSS0_COR E0 | MMCSD0 interrupt request | level  |
| MMCSD0            | MMCSD0_emmcsdss _rxmem_corr_err_lvl_ 0   | ESM0_esm_lvl_event _54        | ESM0               | MMCSD0 interrupt request | level  |
| MMCSD0            | MMCSD0_emmcsdss _rxmem_uncorr_err_lv l_0 | ESM0_esm_lvl_event _55        | ESM0               | MMCSD0 interrupt request | level  |

<!-- image -->

<!-- image -->

## Table 4-196. Hardware Requests for MMCSD (continued)

| Module Instance   | Module Interrupt Signal                  | Destination Interrupt Input   | Destination   | Description              | Type   |
|-------------------|------------------------------------------|-------------------------------|---------------|--------------------------|--------|
| MMCSD0            | MMCSD0_emmcsdss _txmem_corr_err_lvl_ 0   | ESM0_esm_lvl_event _56        | ESM0          | MMCSD0 interrupt request | level  |
| MMCSD0            | MMCSD0_emmcsdss _txmem_uncorr_err_lv l_0 | ESM0_esm_lvl_event _57        | ESM0          | MMCSD0 interrupt request | level  |

## 4.11.5.3 MMCSD4 Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| MMCSD1     | ✓      |       |        |
| MMCSD2     | ✓      |       |        |

## Table 4-197. MMCSD4 Module Allocations

## Table 4-198. Integration Attributes for MMCSD4

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| MMCSD1            | PSC0                     | GP_Core_CTL    | LPSC_emmc_4b_0  |      21 | OFF       | YES             | LPSC_main_IP   |
| MMCSD2            | PSC0                     | GP_Core_CTL    | LPSC_emmc_4b_1  |      22 | OFF       | YES             | LPSC_main_IP   |

## Table 4-199. Clock Integration for MMCSD4

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                  | Description      |
|-------------------|----------------------|--------------------------|------------------------------------------|------------------|
| MMCSD1            | ICLK                 | MAIN_SYSCLK0/2           |                                          | interface clock  |
| MMCSD1            | FCLK                 | MAIN_PLL0_HSDIV5_ CLKOUT | MAIN_CTRL_MMR_C FG0_EMMC1_CLKSE L[0:0]=0 | functional clock |
| MMCSD1            | FCLK                 | MAIN_PLL2_HSDIV2_ CLKOUT | MAIN_CTRL_MMR_C FG0_EMMC1_CLKSE L[0:0]=1 | functional clock |
| MMCSD2            | ICLK                 | MAIN_SYSCLK0/2           |                                          | interface clock  |
| MMCSD2            | FCLK                 | MAIN_PLL0_HSDIV5_ CLKOUT | MAIN_CTRL_MMR_C FG0_EMMC2_CLKSE L[0:0]=0 | functional clock |
| MMCSD2            | FCLK                 | MAIN_PLL2_HSDIV2_ CLKOUT | MAIN_CTRL_MMR_C FG0_EMMC2_CLKSE L[0:0]=1 | functional clock |

## Table 4-200. Reset Integration for MMCSD4

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| MMCSD1            | PSC0     | MMCSD1 reset  |
| MMCSD2            | PSC0     | MMCSD2 reset  |

## Table 4-201. Hardware Requests for MMCSD4

| Module Instance   | Module Interrupt Signal                | Destination Interrupt Input   | Destination        | Description              | Type   |
|-------------------|----------------------------------------|-------------------------------|--------------------|--------------------------|--------|
| MMCSD1            | MMCSD1_emmcsdss _intr_0                | GICSS0_spi_115                | GICSS0             | MMCSD1 interrupt request | level  |
| MMCSD1            | MMCSD1_emmcsdss _intr_0                | WKUP_R5FSS0_COR E0_intr_162   | WKUP_R5FSS0_COR E0 | MMCSD1 interrupt request | level  |
| MMCSD1            | MMCSD1_emmcsdss _rxmem_corr_err_lvl_ 0 | ESM0_esm_lvl_event _58        | ESM0               | MMCSD1 interrupt request | level  |

## Table 4-201. Hardware Requests for MMCSD4 (continued)

| Module Instance   | Module Interrupt Signal                  | Destination Interrupt Input   | Destination        | Description              | Type   |
|-------------------|------------------------------------------|-------------------------------|--------------------|--------------------------|--------|
| MMCSD1            | MMCSD1_emmcsdss _rxmem_uncorr_err_lv l_0 | ESM0_esm_lvl_event _59        | ESM0               | MMCSD1 interrupt request | level  |
| MMCSD1            | MMCSD1_emmcsdss _txmem_corr_err_lvl_ 0   | ESM0_esm_lvl_event _60        | ESM0               | MMCSD1 interrupt request | level  |
| MMCSD1            | MMCSD1_emmcsdss _txmem_uncorr_err_lv l_0 | ESM0_esm_lvl_event _61        | ESM0               | MMCSD1 interrupt request | level  |
| MMCSD2            | MMCSD2_emmcsdss _intr_0                  | GICSS0_spi_114                | GICSS0             | MMCSD2 interrupt request | level  |
| MMCSD2            | MMCSD2_emmcsdss _intr_0                  | WKUP_R5FSS0_COR E0_intr_163   | WKUP_R5FSS0_COR E0 | MMCSD2 interrupt request | level  |
| MMCSD2            | MMCSD2_emmcsdss _rxmem_corr_err_lvl_ 0   | ESM0_esm_lvl_event _34        | ESM0               | MMCSD2 interrupt request | level  |
| MMCSD2            | MMCSD2_emmcsdss _rxmem_uncorr_err_lv l_0 | ESM0_esm_lvl_event _36        | ESM0               | MMCSD2 interrupt request | level  |
| MMCSD2            | MMCSD2_emmcsdss _txmem_corr_err_lvl_ 0   | ESM0_esm_lvl_event _49        | ESM0               | MMCSD2 interrupt request | level  |
| MMCSD2            | MMCSD2_emmcsdss _txmem_uncorr_err_lv l_0 | ESM0_esm_lvl_event _65        | ESM0               | MMCSD2 interrupt request | level  |

<!-- image -->