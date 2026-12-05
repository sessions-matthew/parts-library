<!-- image -->

## 4.10 High-speed Serial Interfaces

## 4.10.1 Gigabit Ethernet Switch (CPSW)

This section contains the integration details for the CPSW module on this device. For Further information, see the Gigabit Ethernet Switch (CPSW) section of the Peripherals chapter

## 4.10.1.1 CPSW Unsupported Features

The following features are not supported by the CPSW switch:

- Maximum frame size of 9600 bytes
- GMII Mode
- SGMII Mode
- MACSEC
- Synchronous Ethernet

## 4.10.1.2 cpsw Integration

Table 4-165. CPSW Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| CPSW0      | ✓      |       |        |

## Table 4-166. Integration Attributes for cpsw

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| CPSW0             | PSC0                     | PD_CPSW        | LPSC_CPSW3G     |      41 | OFF       | YES             | LPSC_main_IP   |

## Table 4-167. Clock Integration for cpsw

| Module Instance   | Module Clock Input   | Source Clock                | Source Control Register                 | Description                           |
|-------------------|----------------------|-----------------------------|-----------------------------------------|---------------------------------------|
| CPSW0             | CPPI_ICLK            | MAIN_SYSCLK0/2              |                                         | cppi streaming packet interface clock |
| CPSW0             | CPTS_RFT_CLK         | MAIN_PLL2_HSDIV5_ CLKOUT    | MAIN_CTRL_MMR_C FG0_CPSW_CLKSEL[ 2:0]=0 | cpts reference clock                  |
| CPSW0             | CPTS_RFT_CLK         | MAIN_PLL0_HSDIV6_ CLKOUT    | MAIN_CTRL_MMR_C FG0_CPSW_CLKSEL[ 2:0]=1 | cpts reference clock                  |
| CPSW0             | CPTS_RFT_CLK         | CP_GEMAC_CPTS_R EF_CLK      | MAIN_CTRL_MMR_C FG0_CPSW_CLKSEL[ 2:0]=2 | cpts reference clock                  |
| CPSW0             | CPTS_RFT_CLK         | MCU_EXT_REFCLK0             | MAIN_CTRL_MMR_C FG0_CPSW_CLKSEL[ 2:0]=4 | cpts reference clock                  |
| CPSW0             | CPTS_RFT_CLK         | EXT_REFCLK1                 | MAIN_CTRL_MMR_C FG0_CPSW_CLKSEL[ 2:0]=5 | cpts reference clock                  |
| CPSW0             | CPTS_RFT_CLK         | MCU_SYSCLK0                 | MAIN_CTRL_MMR_C FG0_CPSW_CLKSEL[ 2:0]=6 | cpts reference clock                  |
| CPSW0             | CPTS_RFT_CLK         | MAIN_SYSCLK0                | MAIN_CTRL_MMR_C FG0_CPSW_CLKSEL[ 2:0]=7 | cpts reference clock                  |
| CPSW0             | GMII1_MR_CLK         | MAIN_PLL2_HSDIV1_ CLKOUT/10 |                                         | gmii input receive reference clock    |
| CPSW0             | GMII1_MT_CLK         | MAIN_PLL2_HSDIV1_ CLKOUT/10 |                                         | gmii input transmit reference clock   |
| CPSW0             | GMII2_MR_CLK         | MAIN_PLL2_HSDIV1_ CLKOUT/10 |                                         | gmii input receive reference clock    |

## Table 4-167. Clock Integration for cpsw (continued)

| Module Instance   | Module Clock Input   | Source Clock                | Source Control Register   | Description                         |
|-------------------|----------------------|-----------------------------|---------------------------|-------------------------------------|
| CPSW0             | GMII2_MT_CLK         | MAIN_PLL2_HSDIV1_ CLKOUT/10 |                           | gmii input transmit reference clock |
| CPSW0             | GMII_RFT_CLK         | MAIN_PLL2_HSDIV1_ CLKOUT/2  |                           | gmii input 125-mhz reference clock  |
| CPSW0             | RGMII_MHZ_250_CLK    | MAIN_PLL2_HSDIV1_ CLKOUT    |                           | rgmii 250-mhz reference clock       |
| CPSW0             | RGMII_MHZ_50_CLK     | MAIN_PLL2_HSDIV1_ CLKOUT/5  |                           | rgmii 50-mhz reference clock        |
| CPSW0             | RGMII_MHZ_5_CLK      | MAIN_PLL2_HSDIV1_ CLKOUT/50 |                           | rgmii 5-mhz reference clock         |
| CPSW0             | RMII1_MHZ_50_CLK     | RMII1_REF_CLK (PIN)         |                           | rmii 50-mhz reference clock         |
| CPSW0             | RMII2_MHZ_50_CLK     | RMII2_REF_CLK (PIN)         |                           | rmii 50-mhz reference clock         |

## Table 4-168. Reset Integration for cpsw

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| CPSW0             | PSC0     | CPSW0 reset   |

## Table 4-169. Hardware Requests for cpsw

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input                                        | Destination                             | Description             | Type   |
|-------------------|---------------------------|--------------------------------------------------------------------|-----------------------------------------|-------------------------|--------|
| CPSW0             | CPSW0_cpts_comp_0         | PINFUNCTION_CP_G EMAC_CPTS0_TS_C OMPout_CP_GEMAC _CPTS0_TS_COMP_ 0 | PINFUNCTION_CP_G EMAC_CPTS0_TS_C OMPout | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_cpts_comp_0         | CMP_EVENT_INTRO UTER0_in_24                                        | CMP_EVENT_INTRO UTER0                   | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_cpts_genf0_0        | TIMESYNC_EVENT_ ROUTER0_in_16                                      | TIMESYNC_EVENT_ ROUTER0                 | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_cpts_genf1_0        | TIMESYNC_EVENT_ ROUTER0_in_17                                      | TIMESYNC_EVENT_ ROUTER0                 | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_cpts_sync_0         | PINFUNCTION_CP_G EMAC_CPTS0_TS_S YNCout_CP_GEMAC _CPTS0_TS_SYNC_0  | PINFUNCTION_CP_G EMAC_CPTS0_TS_S YNCout | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_cpts_sync_0         | TIMESYNC_EVENT_ ROUTER0_in_18                                      | TIMESYNC_EVENT_ ROUTER0                 | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_ecc_ded_pen d_0     | ESM0_esm_lvl_event _67                                             | ESM0                                    | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_ecc_sec_pen d_0     | ESM0_esm_lvl_event _3                                              | ESM0                                    | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_evnt_pend_0         | GICSS0_spi_134                                                     | GICSS0                                  | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_evnt_pend_0         | WKUP_R5FSS0_COR E0_intr_134                                        | WKUP_R5FSS0_COR E0                      | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_mdio_pend_0         | GICSS0_spi_135                                                     | GICSS0                                  | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_mdio_pend_0         | WKUP_R5FSS0_COR E0_intr_135                                        | WKUP_R5FSS0_COR E0                      | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_stat_pend_0         | GICSS0_spi_136                                                     | GICSS0                                  | CPSW0 interrupt request | level  |
| CPSW0             | CPSW0_stat_pend_0         | WKUP_R5FSS0_COR E0_intr_136                                        | WKUP_R5FSS0_COR E0                      | CPSW0 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.10.2 Universal Serial Bus Subsystem (USB)

This section contains the integration details for the USB module on this device. For Further information, see the Universal Serial Bus Subsystem (USB) section of the Peripherals chapter

## 4.10.2.1 USB2SS Unsupported Features

The following features are not supported on this family of devices:

- Battery Charger Support
- Accessory Charger Adaptor Support
- On-The-Go (OTG)
- No Virtualization Support
- SuperSpeed (5Gb/s) operation
- USB 2.0 ECN: Link Power Management (LPM)
- Low Speed operation in device mode
- Charger Detection

## 4.10.2.2 USB Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| USB0       | ✓      |       |        |
| USB1       | ✓      |       |        |

## Table 4-170. USB Module Allocations

## Table 4-171. Integration Attributes for USB

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| USB0              | PSC0                     | GP_Core_CTL    | LPSC_USB_0      |      23 | OFF       | YES             | LPSC_main_IP   |
| USB1              | PSC0                     | GP_Core_CTL    | LPSC_USB_1      |      24 | OFF       | YES             | LPSC_main_IP   |

## Table 4-172. Clock Integration for USB

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                 | Description                          |
|-------------------|----------------------|--------------------------|-----------------------------------------|--------------------------------------|
| USB0              | BUS_CLK              | MAIN_SYSCLK0/2           |                                         | functional and vbusp interface clock |
| USB0              | USB2_APB_PCLK        | MAIN_SYSCLK0/4           |                                         | None                                 |
| USB0              | USB2_REFCLK          | CLK_12M_RC               | WKUP_CTRL_MMR_C FG0_USB0_CLKSEL[0 :0]=0 | usb reference clock                  |
| USB0              | USB2_REFCLK          | HFOSC0 (INSTANCE)        | WKUP_CTRL_MMR_C FG0_USB0_CLKSEL[0 :0]=0 | usb reference clock                  |
| USB0              | USB2_REFCLK          | MAIN_PLL0_HSDIV8_ CLKOUT | WKUP_CTRL_MMR_C FG0_USB0_CLKSEL[0 :0]=1 | usb reference clock                  |
| USB1              | BUS_CLK              | MAIN_SYSCLK0/2           |                                         | functional and vbusp interface clock |
| USB1              | USB2_APB_PCLK        | MAIN_SYSCLK0/4           |                                         | None                                 |
| USB1              | USB2_REFCLK          | CLK_12M_RC               | WKUP_CTRL_MMR_C FG0_USB1_CLKSEL[0 :0]=0 | usb reference clock                  |
| USB1              | USB2_REFCLK          | HFOSC0 (INSTANCE)        | WKUP_CTRL_MMR_C FG0_USB1_CLKSEL[0 :0]=0 | usb reference clock                  |
| USB1              | USB2_REFCLK          | MAIN_PLL0_HSDIV8_ CLKOUT | WKUP_CTRL_MMR_C FG0_USB1_CLKSEL[0 :0]=1 | usb reference clock                  |

## Table 4-173. Reset Integration for USB

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| USB0              | PSC0     | USB0 reset    |
| USB1              | PSC0     | USB1 reset    |

## Table 4-174. Hardware Requests for USB

| Module Instance   | Module Interrupt Signal                  | Destination Interrupt Input                                     | Destination              | Description            | Type   |
|-------------------|------------------------------------------|-----------------------------------------------------------------|--------------------------|------------------------|--------|
| USB0              | USB0_a_ecc_aggr_co rrected_err_level_0   | ESM0_esm_lvl_event _35                                          | ESM0                     | USB0 interrupt request | level  |
| USB0              | USB0_a_ecc_aggr_un corrected_err_level_0 | ESM0_esm_lvl_event _111                                         | ESM0                     | USB0 interrupt request | level  |
| USB0              | USB0_host_system_e rror_0                | ESM0_esm_lvl_event _32                                          | ESM0                     | USB0 interrupt request | level  |
| USB0              | USB0_irq_0                               | GICSS0_spi_220                                                  | GICSS0                   | USB0 interrupt request | level  |
| USB0              | USB0_irq_0                               | WKUP_R5FSS0_COR E0_intr_220                                     | WKUP_R5FSS0_COR E0       | USB0 interrupt request | level  |
| USB0              | USB0_irq_1                               | GICSS0_spi_221                                                  | GICSS0                   | USB0 interrupt request | level  |
| USB0              | USB0_irq_1                               | WKUP_R5FSS0_COR E0_intr_221                                     | WKUP_R5FSS0_COR E0       | USB0 interrupt request | level  |
| USB0              | USB0_irq_2                               | GICSS0_spi_222                                                  | GICSS0                   | USB0 interrupt request | level  |
| USB0              | USB0_irq_2                               | WKUP_R5FSS0_COR E0_intr_222                                     | WKUP_R5FSS0_COR E0       | USB0 interrupt request | level  |
| USB0              | USB0_irq_3                               | GICSS0_spi_223                                                  | GICSS0                   | USB0 interrupt request | level  |
| USB0              | USB0_irq_3                               | WKUP_R5FSS0_COR E0_intr_223                                     | WKUP_R5FSS0_COR E0       | USB0 interrupt request | level  |
| USB0              | USB0_irq_4                               | GICSS0_spi_224                                                  | GICSS0                   | USB0 interrupt request | level  |
| USB0              | USB0_irq_4                               | WKUP_R5FSS0_COR E0_intr_224                                     | WKUP_R5FSS0_COR E0       | USB0 interrupt request | level  |
| USB0              | USB0_irq_5                               | GICSS0_spi_225                                                  | GICSS0                   | USB0 interrupt request | level  |
| USB0              | USB0_irq_5                               | WKUP_R5FSS0_COR E0_intr_225                                     | WKUP_R5FSS0_COR E0       | USB0 interrupt request | level  |
| USB0              | USB0_irq_6                               | GICSS0_spi_226                                                  | GICSS0                   | USB0 interrupt request | level  |
| USB0              | USB0_irq_6                               | WKUP_R5FSS0_COR E0_intr_226                                     | WKUP_R5FSS0_COR E0       | USB0 interrupt request | level  |
| USB0              | USB0_irq_7                               | GICSS0_spi_227                                                  | GICSS0                   | USB0 interrupt request | level  |
| USB0              | USB0_irq_7                               | WKUP_R5FSS0_COR E0_intr_227                                     | WKUP_R5FSS0_COR E0       | USB0 interrupt request | level  |
| USB0              | USB0_misc_level_0                        | GICSS0_spi_228                                                  | GICSS0                   | USB0 interrupt request | pulse  |
| USB0              | USB0_misc_level_0                        | WKUP_R5FSS0_COR E0_intr_228                                     | WKUP_R5FSS0_COR E0       | USB0 interrupt request | pulse  |
| USB0              | USB0_usb_wakeup_cl kstop_wakeup_0        | WKUP_R5FSS0_COR E0_intr_61                                      | WKUP_R5FSS0_COR E0       | USB0 interrupt request | level  |
| USB0              | USB0_usb_wakeup_cl kstop_wakeup_0        | WKUP_DEEPSLEEP_ SOURCES0_Isam62_ dm_wakeup_deepslee p_sources_9 | WKUP_DEEPSLEEP_ SOURCES0 | USB0 interrupt request | level  |
| USB1              | USB1_a_ecc_aggr_co rrected_err_level_0   | ESM0_esm_lvl_event _146                                         | ESM0                     | USB1 interrupt request | level  |
| USB1              | USB1_a_ecc_aggr_un corrected_err_level_0 | ESM0_esm_lvl_event _147                                         | ESM0                     | USB1 interrupt request | level  |
| USB1              | USB1_host_system_e rror_0                | ESM0_esm_lvl_event _33                                          | ESM0                     | USB1 interrupt request | level  |
| USB1              | USB1_irq_0                               | GICSS0_spi_258                                                  | GICSS0                   | USB1 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-174. Hardware Requests for USB (continued)

| Module Instance   | Module Interrupt Signal           | Destination Interrupt Input                                      | Destination              | Description            | Type   |
|-------------------|-----------------------------------|------------------------------------------------------------------|--------------------------|------------------------|--------|
| USB1              | USB1_irq_0                        | WKUP_R5FSS0_COR E0_intr_230                                      | WKUP_R5FSS0_COR E0       | USB1 interrupt request | level  |
| USB1              | USB1_irq_1                        | GICSS0_spi_259                                                   | GICSS0                   | USB1 interrupt request | level  |
| USB1              | USB1_irq_1                        | WKUP_R5FSS0_COR E0_intr_231                                      | WKUP_R5FSS0_COR E0       | USB1 interrupt request | level  |
| USB1              | USB1_irq_2                        | GICSS0_spi_260                                                   | GICSS0                   | USB1 interrupt request | level  |
| USB1              | USB1_irq_2                        | WKUP_R5FSS0_COR E0_intr_232                                      | WKUP_R5FSS0_COR E0       | USB1 interrupt request | level  |
| USB1              | USB1_irq_3                        | GICSS0_spi_261                                                   | GICSS0                   | USB1 interrupt request | level  |
| USB1              | USB1_irq_3                        | WKUP_R5FSS0_COR E0_intr_233                                      | WKUP_R5FSS0_COR E0       | USB1 interrupt request | level  |
| USB1              | USB1_irq_4                        | GICSS0_spi_262                                                   | GICSS0                   | USB1 interrupt request | level  |
| USB1              | USB1_irq_4                        | WKUP_R5FSS0_COR E0_intr_234                                      | WKUP_R5FSS0_COR E0       | USB1 interrupt request | level  |
| USB1              | USB1_irq_5                        | GICSS0_spi_263                                                   | GICSS0                   | USB1 interrupt request | level  |
| USB1              | USB1_irq_5                        | WKUP_R5FSS0_COR E0_intr_235                                      | WKUP_R5FSS0_COR E0       | USB1 interrupt request | level  |
| USB1              | USB1_irq_6                        | GICSS0_spi_264                                                   | GICSS0                   | USB1 interrupt request | level  |
| USB1              | USB1_irq_6                        | WKUP_R5FSS0_COR E0_intr_236                                      | WKUP_R5FSS0_COR E0       | USB1 interrupt request | level  |
| USB1              | USB1_irq_7                        | GICSS0_spi_265                                                   | GICSS0                   | USB1 interrupt request | level  |
| USB1              | USB1_irq_7                        | WKUP_R5FSS0_COR E0_intr_237                                      | WKUP_R5FSS0_COR E0       | USB1 interrupt request | level  |
| USB1              | USB1_misc_level_0                 | GICSS0_spi_266                                                   | GICSS0                   | USB1 interrupt request | pulse  |
| USB1              | USB1_misc_level_0                 | WKUP_R5FSS0_COR E0_intr_238                                      | WKUP_R5FSS0_COR E0       | USB1 interrupt request | pulse  |
| USB1              | USB1_usb_wakeup_cl kstop_wakeup_0 | WKUP_R5FSS0_COR E0_intr_62                                       | WKUP_R5FSS0_COR E0       | USB1 interrupt request | level  |
| USB1              | USB1_usb_wakeup_cl kstop_wakeup_0 | WKUP_DEEPSLEEP_ SOURCES0_Isam62_ dm_wakeup_deepslee p_sources_10 | WKUP_DEEPSLEEP_ SOURCES0 | USB1 interrupt request | level  |