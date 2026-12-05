<!-- image -->

## 4.2 Device Configuration

## 4.2.1 Control Module (CTRL\_MMR)

This section contains the integration details for the CTRL\_MMR module on this device. For further information, see the Memory Mapped Control Register Modules (CTRL\_MMR) section of the Device Configuration chapter.

## 4.2.1.1 MAIN\_CTRL\_MMR Integration

## Table 4-27. MAIN\_CTRL\_MMR Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| CTRL_MMR0  | ✓      |       |        |

## Table 4-28. Clock Integration for MAIN\_CTRL\_MMR

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| CTRL_MMR0         | VBUSP_CLK            | MAIN_SYSCLK0/4 |                           | None          |

Table 4-29. Hardware Requests for MAIN\_CTRL\_MMR

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination        | Description                 | Type   |
|-------------------|---------------------------|-------------------------------|--------------------|-----------------------------|--------|
| CTRL_MMR0         | CTRL_MMR0_access _err_0   | MCU_M4FSS0_CORE 0_nvic_39     | MCU_M4FSS0_CORE 0  | CTRL_MMR0 interrupt request | level  |
| CTRL_MMR0         | CTRL_MMR0_access _err_0   | GICSS0_spi_129                | GICSS0             | CTRL_MMR0 interrupt request | level  |
| CTRL_MMR0         | CTRL_MMR0_access _err_0   | WKUP_R5FSS0_COR E0_intr_128   | WKUP_R5FSS0_COR E0 | CTRL_MMR0 interrupt request | level  |

## 4.2.1.2 MCU\_CTRL\_MMR Integration

## Table 4-30. MCU\_CTRL\_MMR Module Allocations

| Instance      | MAIN   | MCU   | WKUP   |
|---------------|--------|-------|--------|
| MCU_CTRL_MMR0 |        | ✓     |        |

## Table 4-31. Clock Integration for MCU\_CTRL\_MMR

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| MCU_CTRL_MMR0     | VBUSP_CLK            | MCU_SYSCLK0/4  |                           | None          |

## Table 4-32. Hardware Requests for MCU\_CTRL\_MMR

| Module Instance   | Module Interrupt Signal                  | Destination Interrupt Input   | Destination        | Description                     | Type   |
|-------------------|------------------------------------------|-------------------------------|--------------------|---------------------------------|--------|
| MCU_CTRL_MMR0     | MCU_CTRL_MMR0_I PC_SET0_ipc_set_ipc fg_0 | WKUP_R5FSS0_COR E0_intr_0     | WKUP_R5FSS0_COR E0 | MCU_CTRL_MMR0 interrupt request | level  |
| MCU_CTRL_MMR0     | MCU_CTRL_MMR0_a ccess_err_0              | MCU_M4FSS0_CORE 0_nvic_39     | MCU_M4FSS0_CORE 0  | MCU_CTRL_MMR0 interrupt request | level  |
| MCU_CTRL_MMR0     | MCU_CTRL_MMR0_a ccess_err_0              | GICSS0_spi_129                | GICSS0             | MCU_CTRL_MMR0 interrupt request | level  |
| MCU_CTRL_MMR0     | MCU_CTRL_MMR0_a ccess_err_0              | WKUP_R5FSS0_COR E0_intr_128   | WKUP_R5FSS0_COR E0 | MCU_CTRL_MMR0 interrupt request | level  |

## 4.2.1.3 WKUP\_CTRL\_MMR Integration

## Table 4-33. WKUP\_CTRL\_MMR Module Allocations

| Instance       | MAIN   | MCU   | WKUP   |
|----------------|--------|-------|--------|
| WKUP_CTRL_MMR0 |        |       | ✓      |

## Table 4-34. Clock Integration for WKUP\_CTRL\_MMR

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| WKUP_CTRL_MMR0    | VBUSP_CLK            | DM_CLK/4       |                           | None          |

## Table 4-35. Hardware Requests for WKUP\_CTRL\_MMR

| Module Instance   | Module Interrupt Signal      | Destination Interrupt Input   | Destination        | Description                      | Type   |
|-------------------|------------------------------|-------------------------------|--------------------|----------------------------------|--------|
| WKUP_CTRL_MMR0    | WKUP_CTRL_MMR0 _access_err_0 | MCU_M4FSS0_CORE 0_nvic_39     | MCU_M4FSS0_CORE 0  | WKUP_CTRL_MMR0 interrupt request | level  |
| WKUP_CTRL_MMR0    | WKUP_CTRL_MMR0 _access_err_0 | GICSS0_spi_129                | GICSS0             | WKUP_CTRL_MMR0 interrupt request | level  |
| WKUP_CTRL_MMR0    | WKUP_CTRL_MMR0 _access_err_0 | WKUP_R5FSS0_COR E0_intr_128   | WKUP_R5FSS0_COR E0 | WKUP_CTRL_MMR0 interrupt request | level  |

## 4.2.1.4 Warm Resets

Registers listed in Table 4-36 to Table 4-37 are not affected by a Warm Reset.

## Table 4-36. Registers not affected by a Warm Reset (Reset Source = mod\_por\_rst\_n)

| Register                                | Bitfields     |
|-----------------------------------------|---------------|
| GTC_CFG0_GTC_PID                        | All Bitfields |
| GTC_CFG0_PUSHEVT                        | All Bitfields |
| GTC_CFG1_CNTCR                          | All Bitfields |
| GTC_CFG1_CNTCV_HI                       | All Bitfields |
| GTC_CFG1_CNTCV_LO                       | All Bitfields |
| GTC_CFG1_CNTFID0                        | All Bitfields |
| GTC_CFG1_CNTFID1                        | All Bitfields |
| GTC_CFG1_CNTSR                          | All Bitfields |
| GTC_CFG2_CNTCVS_HI                      | All Bitfields |
| GTC_CFG2_CNTCVS_LO                      | All Bitfields |
| GTC_CFG3_CNTTIDR                        | All Bitfields |
| MAIN_CTRL_MMR_CFG0_CPSW_CLKSEL          | All Bitfields |
| MAIN_CTRL_MMR_CFG0_DPI0_CLK_CTRL        | All Bitfields |
| MAIN_CTRL_MMR_CFG0_DSS_DISPC0_CLKSEL1   | All Bitfields |
| MAIN_CTRL_MMR_CFG0_MAIN_PLL_TEST_CLKSEL | All Bitfields |
| MAIN_CTRL_MMR_CFG0_MMR_CFG1             | All Bitfields |
| MAIN_CTRL_MMR_CFG0_OBSCLK0_CTRL         | All Bitfields |
| MAIN_CTRL_MMR_CFG0_OLDI0_CLK_IO_CTRL    | All Bitfields |
| MAIN_CTRL_MMR_CFG0_OLDI0_DAT0_IO_CTRL   | All Bitfields |
| MAIN_CTRL_MMR_CFG0_OLDI0_DAT1_IO_CTRL   | All Bitfields |
| MAIN_CTRL_MMR_CFG0_OLDI0_DAT2_IO_CTRL   | All Bitfields |
| MAIN_CTRL_MMR_CFG0_OLDI0_DAT3_IO_CTRL   | All Bitfields |
| MAIN_CTRL_MMR_CFG0_OLDI1_CLK_IO_CTRL    | All Bitfields |
| MAIN_CTRL_MMR_CFG0_OLDI1_DAT0_IO_CTRL   | All Bitfields |
| MAIN_CTRL_MMR_CFG0_OLDI1_DAT1_IO_CTRL   | All Bitfields |

<!-- image -->

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

Table 4-36. Registers not affected by a Warm Reset (Reset Source = mod\_por\_rst\_n) (continued)

| Register                                                                              | Bitfields        |
|---------------------------------------------------------------------------------------|------------------|
| MAIN_CTRL_MMR_CFG0_OLDI1_DAT2_IO_CTRL                                                 | All Bitfields    |
| MAIN_CTRL_MMR_CFG0_OLDI1_DAT3_IO_CTRL                                                 | All Bitfields    |
| MAIN_CTRL_MMR_CFG0_OLDI_LB_CTRL                                                       | All Bitfields    |
| MAIN_CTRL_MMR_CFG0_OLDI_PD_CTRL                                                       | All Bitfields    |
| MAIN_PADCFG_CTRL_MMR_CFG0_MMR_CFG0                                                    | All Bitfields    |
| MAIN_PADCFG_CTRL_MMR_CFG0_MMR_CFG1                                                    | All Bitfields    |
| MAIN_PADCFG_CTRL_MMR_CFG0_PADCONFIG[170-0]                                            | All Bitfields    |
| MCU_CTRL_MMR_CFG0_ACCESS_ERR_STAT                                                     | All Bitfields    |
| MCU_CTRL_MMR_CFG0_CLKGATE_CTRL                                                        | All Bitfields    |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG1                                                        | All Bitfields    |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG2                                                        | All Bitfields    |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG3                                                        | All Bitfields    |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG4                                                        | All Bitfields    |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG5                                                        | All Bitfields    |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG6                                                        | All Bitfields    |
| MCU_CTRL_MMR_CFG0_HFOSC0_CTRL                                                         | All Bitfields    |
| MCU_CTRL_MMR_CFG0_HFOSC0_TRIM                                                         | All Bitfields    |
| MCU_CTRL_MMR_CFG0_IO_VOLTAGE_STAT                                                     | All Bitfields    |
| MCU_CTRL_MMR_CFG0_LFXOSC_CTRL                                                         | All Bitfields    |
| MCU_CTRL_MMR_CFG0_LFXOSC_TRIM                                                         | All Bitfields    |
| MCU_CTRL_MMR_CFG0_LVDS_BANDGAP_CTRL                                                   | All Bitfields    |
| MCU_CTRL_MMR_CFG0_MCU_GPIO_CLKSEL                                                     | All Bitfields    |
| MCU_CTRL_MMR_CFG0_MCU_GPIO_CTRL                                                       | All Bitfields    |
| MCU_CTRL_MMR_CFG0_MCU_M4FSS_CLKSEL                                                    | All Bitfields    |
| MCU_CTRL_MMR_CFG0_MCU_OBSCLK_CTRL                                                     | All Bitfields    |
| MCU_CTRL_MMR_CFG0_MCU_PLL_CLKSEL                                                      | CLKLOSS_SWTCH_EN |
| MCU_CTRL_MMR_CFG0_MMR_CFG1                                                            | All Bitfields    |
| MCU_CTRL_MMR_CFG0_OLDI_PD_CTRL_TEST_REG                                               | All Bitfields    |
| MCU_CTRL_MMR_CFG0_PBIST_EN_TEST_REG                                                   | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDA_MCU_OV_CTRL                                                | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDA_MCU_UV_CTRL                                                | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDA_PMIC_IN_CTRL                                               | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDR_CORE_OV_CTRL                                               | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDR_CORE_UV_CTRL                                               | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDSHV_MAIN_1P8_OV_CTRL                                         | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDSHV_MAIN_1P8_UV_CTRL                                         | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDSHV_MAIN_3P3_OV_CTRL                                         | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDSHV_MAIN_3P3_UV_CTRL                                         | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDS_DDRIO_OV_CTRL                                              | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDDS_DDRIO_UV_CTRL                                              | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDD_CORE_OV_CTRL                                                | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VDD_CORE_UV_CTRL                                                | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VMON_CAP_MCU_GENERAL_OV_CTRL                                    | All Bitfields    |
| MCU_CTRL_MMR_CFG0_POK_VMON_CAP_MCU_GENERAL_UV_CTRL MCU_CTRL_MMR_CFG0_POR_BANDGAP_CTRL | All Bitfields    |
|                                                                                       | All Bitfields    |

<!-- image -->

Table 4-36. Registers not affected by a Warm Reset (Reset Source = mod\_por\_rst\_n) (continued)

| Register                                                         | Bitfields                   |
|------------------------------------------------------------------|-----------------------------|
| MCU_CTRL_MMR_CFG0_POR_CTRL                                       | All Bitfields               |
| MCU_CTRL_MMR_CFG0_POR_STAT                                       | All Bitfields               |
| MCU_CTRL_MMR_CFG0_PRG_PP_0_CTRL                                  | All Bitfields               |
| MCU_CTRL_MMR_CFG0_PRG_PP_1_CTRL                                  | All Bitfields               |
| MCU_CTRL_MMR_CFG0_RC12M_OSC_TRIM                                 | All Bitfields               |
| MCU_CTRL_MMR_CFG0_RST_SRC                                        | All Bitfields               |
| MCU_CTRL_MMR_CFG0_SCRATCH_REG4                                   | All Bitfields               |
| MCU_CTRL_MMR_CFG0_SCRATCH_REG5                                   | All Bitfields               |
| MCU_CTRL_MMR_CFG0_TEMP_DIODE_TRIM                                | All Bitfields               |
| MCU_PADCFG_CTRL_MMR_CFG0_MMR_CFG0                                | All Bitfields               |
| MCU_PADCFG_CTRL_MMR_CFG0_MMR_CFG1                                | All Bitfields               |
| MCU_PADCFG_CTRL_MMR_CFG0_PADCONFIG[33-0]                         | All Bitfields               |
| VTM_CFG1_TMPSENS_CTRL_j                                          | All Bitfields               |
| VTM_CFG1_TMPSENS_STAT_j                                          | All Bitfields               |
| VTM_CFG1_TMPSENS_TH2_j                                           | All Bitfields               |
| VTM_CFG1_TMPSENS_TH_j                                            | All Bitfields               |
| VTM_CFG1_VD_OPPVID_j                                             | All Bitfields               |
| VTM_CFG2_CLK_CTRL                                                | All Bitfields               |
| VTM_CFG2_MISC_CTRL                                               | All Bitfields               |
| VTM_CFG2_MISC_CTRL2                                              | All Bitfields               |
| VTM_CFG2_SAMPLE_CTRL                                             | All Bitfields               |
| VTM_CFG2_TMPSENS_CTRL_j                                          | All Bitfields               |
| VTM_CFG2_TMPSENS_TRIM_j                                          | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_ACCESS_ERR_STAT                               | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_BACKUP_REG_j                                  | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_BOOT_PROGRESS                                 | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_CANUART_WAKE_STAT0                            | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_CANUART_WAKE_STAT1                            | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_CHAIN1_CRC_CALC                               | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_CHAIN1_CRC_CALC_RO                            | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_CHAIN2_CRC_CALC                               | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_CHAIN2_CRC_CALC_RO                            | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_CHNG_DDR4_FSP_ACK                             | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_CHNG_DDR4_FSP_REQ                             | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_CLKGATE_CTRL                                  | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_DDR4_FSP_CLKCHNG_ACK                          | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_DDR4_FSP_CLKCHNG_REQ                          | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_DEEPSLEEP_CTRL                                | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_DEVICE_FEATURE0                               | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_DEVICE_FEATURE1                               | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_DEVICE_FEATURE2                               | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_DEVICE_FEATURE3                               | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_DEVICE_FEATURE6                               | All Bitfields               |
| WKUP_CTRL_MMR_CFG0_DEVICE_TYPE WKUP_CTRL_MMR_CFG0_DM_CLKSTOP_ACK | All Bitfields All Bitfields |

<!-- image -->

Table 4-36. Registers not affected by a Warm Reset (Reset Source = mod\_por\_rst\_n) (continued)

| Register                              | Bitfields     |
|---------------------------------------|---------------|
| WKUP_CTRL_MMR_CFG0_DM_CLKSTOP_EN      | All Bitfields |
| WKUP_CTRL_MMR_CFG0_DM_GRP_CLKSTOP_ACK | All Bitfields |
| WKUP_CTRL_MMR_CFG0_DM_GRP_CLKSTOP_REQ | All Bitfields |
| WKUP_CTRL_MMR_CFG0_EFUSE_CLKSEL       | All Bitfields |
| WKUP_CTRL_MMR_CFG0_FUSE_CRC_STAT      | All Bitfields |
| WKUP_CTRL_MMR_CFG0_GP_SW0             | All Bitfields |
| WKUP_CTRL_MMR_CFG0_GP_SW1             | All Bitfields |
| WKUP_CTRL_MMR_CFG0_GP_SW2             | All Bitfields |
| WKUP_CTRL_MMR_CFG0_GP_SW3             | All Bitfields |
| WKUP_CTRL_MMR_CFG0_JTAGID             | All Bitfields |
| WKUP_CTRL_MMR_CFG0_JTAG_USER_ID       | All Bitfields |
| WKUP_CTRL_MMR_CFG0_MAIN_BOOTCFG       | All Bitfields |
| WKUP_CTRL_MMR_CFG0_MAIN_DEVSTAT       | All Bitfields |
| WKUP_CTRL_MMR_CFG0_MMR_CFG1           | All Bitfields |
| WKUP_CTRL_MMR_CFG0_SCRATCH_REG32      | All Bitfields |
| WKUP_CTRL_MMR_CFG0_SCRATCH_REG33      | All Bitfields |
| WKUP_CTRL_MMR_CFG0_SDIO0_CTRL         | All Bitfields |
| WKUP_CTRL_MMR_CFG0_SDIO1_CTRL         | All Bitfields |
| WKUP_CTRL_MMR_CFG0_SDIO2_CTRL         | All Bitfields |
| WKUP_CTRL_MMR_CFG0_WFI_STATUS         | All Bitfields |
| WKUP_CTRL_MMR_CFG0_WKUP_RTC_CLKSEL    | All Bitfields |

Table 4-37. Registers not affected by a Warm Reset (Reset Source = sys\_por\_rst\_n)

| Register                             | Bitfields      |
|--------------------------------------|----------------|
| MAIN_CTRL_MMR_CFG0_ENET1_CTRL        | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_ENET2_CTRL        | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_ICSSM0_CLKSEL     | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_ICSSM0_CTRL0      | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_MAIN_PLL0_CLKSEL  | BYPASS_SW_OVRD |
| MAIN_CTRL_MMR_CFG0_MAIN_PLL12_CLKSEL | BYPASS_SW_OVRD |
| MAIN_CTRL_MMR_CFG0_MAIN_PLL16_CLKSEL | BYPASS_SW_OVRD |
| MAIN_CTRL_MMR_CFG0_MAIN_PLL17_CLKSEL | BYPASS_SW_OVRD |
| MAIN_CTRL_MMR_CFG0_MAIN_PLL1_CLKSEL  | BYPASS_SW_OVRD |
| MAIN_CTRL_MMR_CFG0_MAIN_PLL2_CLKSEL  | BYPASS_SW_OVRD |
| MAIN_CTRL_MMR_CFG0_MAIN_PLL8_CLKSEL  | BYPASS_SW_OVRD |
| MAIN_CTRL_MMR_CFG0_MCAN0_CLKSEL      | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_TIMER0_CLKSEL     | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_TIMER1_CLKSEL     | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_TIMER1_CTRL       | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_TIMER2_CLKSEL     | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_TIMER3_CLKSEL     | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_TIMER3_CTRL       | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_TIMER4_CLKSEL     | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_TIMER5_CLKSEL     | All Bitfields  |
| MAIN_CTRL_MMR_CFG0_TIMER5_CTRL       | All Bitfields  |

## Table 4-38. VTM Module Allocations

<!-- image -->

## Table 4-37. Registers not affected by a Warm Reset (Reset Source = sys\_por\_rst\_n) (continued)

| Register                                    | Bitfields                                                                              |
|---------------------------------------------|----------------------------------------------------------------------------------------|
| MAIN_CTRL_MMR_CFG0_TIMER6_CLKSEL            | All Bitfields                                                                          |
| MAIN_CTRL_MMR_CFG0_TIMER7_CLKSEL            | All Bitfields                                                                          |
| MAIN_CTRL_MMR_CFG0_TIMER7_CTRL              | All Bitfields                                                                          |
| MAIN_SEC_MMR_CFG2_CLSTR16_CORE0_DBG_CFG     | All Bitfields                                                                          |
| MAIN_SEC_MMR_CFG2_CLSTR9_CORE0_DBG_CFG      | All Bitfields                                                                          |
| MAIN_SEC_MMR_CFG2_CLSTR9_CORE1_DBG_CFG      | All Bitfields                                                                          |
| MAIN_SEC_MMR_CFG2_CLSTR9_CORE2_DBG_CFG      | All Bitfields                                                                          |
| MAIN_SEC_MMR_CFG2_CLSTR9_CORE3_DBG_CFG      | All Bitfields                                                                          |
| MCU_CTRL_MMR_CFG0_HFOSC0_CLKOUT_32K_CTRL    | All Bitfields                                                                          |
| MCU_CTRL_MMR_CFG0_MCU_PLL_CLKSEL            | BYPASS_SW_OVRD                                                                         |
| MCU_CTRL_MMR_CFG0_MCU_TIMER0_CLKSEL         | All Bitfields                                                                          |
| MCU_CTRL_MMR_CFG0_MCU_TIMER1_CLKSEL         | All Bitfields                                                                          |
| MCU_CTRL_MMR_CFG0_MCU_TIMER2_CLKSEL         | All Bitfields                                                                          |
| MCU_CTRL_MMR_CFG0_MCU_TIMER3_CLKSEL         | All Bitfields                                                                          |
| WKUP_CTRL_MMR_CFG0_SLEEP_STATUS             | MAIN_DS EXITED_SLEEP                                                                   |
| WKUP_CTRL_MMR_CFG0_WKUP_TIMER0_CLKSEL       | All Bitfields                                                                          |
| WKUP_CTRL_MMR_CFG0_WKUP_TIMER1_CLKSEL       | All Bitfields                                                                          |
| WKUP_CTRL_MMR_CFG0_WKUP_TIMER1_CTRL         | All Bitfields                                                                          |
| WKUP_SEC_MMR_CFG0_CLSTR28_CFG               | LOCKSTEP TEINIT DBG_NO_CLKSTOP LOCKSTEP_EN SINGLE_CORE SINGLE_CORE_ONLY CLSTR_CFG_RSVD |
| WKUP_SEC_MMR_CFG0_CLSTR28_CORE0_BOOTVECT_HI | All Bitfields                                                                          |
| WKUP_SEC_MMR_CFG0_CLSTR28_CORE0_BOOTVECT_LO | All Bitfields                                                                          |
| WKUP_SEC_MMR_CFG0_CLSTR28_CORE0_CFG         | All Bitfields                                                                          |
| WKUP_SEC_MMR_CFG0_CLSTR28_CORE0_PMCTRL      | All Bitfields                                                                          |
| WKUP_SEC_MMR_CFG2_CLSTR28_CORE0_DBG_CFG     | All Bitfields                                                                          |

## 4.2.2 Voltage and Thermal Manager (VTM)

This section contains the integration details for the VTM module on this device. For further information, see the Voltage and Thermal Manager (VTM) section of the Device Configuration chapter.

## 4.2.2.1 Voltage and Thermal Manager Locations

There are 2 Voltage and Thermal Monitors located on AM62x.

- Temp Sensor 0: DDR
- Temp Sensor 1: A53

## 4.2.2.2 VTM Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| WKUP_VTM0  |        |       | ✓      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-39. Integration Attributes for VTM

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain       |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|---------------------|---------|-----------|-----------------|----------------|
| WKUP_VTM0         | PSC0                     | GP_Core_CTL    | LPSC_main_alwayso n |       0 | ON        | NO              |                |

## Table 4-40. Clock Integration for VTM

| Module Instance   | Module Clock Input   | Source Clock      | Source Control Register   | Description     |
|-------------------|----------------------|-------------------|---------------------------|-----------------|
| WKUP_VTM0         | FIX_REF2_CLK         | CLK_12M_RC        |                           | reference clock |
| WKUP_VTM0         | FIX_REF_CLK          | CLK_12M_RC        |                           | reference clock |
| WKUP_VTM0         | FIX_REF_CLK          | HFOSC0 (INSTANCE) |                           | reference clock |
| WKUP_VTM0         | ICLK                 | DM_CLK/4          |                           | interface clock |

## Table 4-41. Reset Integration for VTM

| Module Instance   | Source   | Description     |
|-------------------|----------|-----------------|
| WKUP_VTM0         | PSC0     | WKUP_VTM0 reset |

## Table 4-42. Hardware Requests for VTM

| Module Instance   | Module Interrupt Signal            | Destination Interrupt Input   | Destination        | Description                 | Type   |
|-------------------|------------------------------------|-------------------------------|--------------------|-----------------------------|--------|
| WKUP_VTM0         | WKUP_VTM0_corr_le vel_0            | ESM0_esm_lvl_event _139       | ESM0               | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_corr_le vel_0            | WKUP_ESM0_esm_lv l_event_11   | WKUP_ESM0          | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_gt_th1_intr_0 | MCU_M4FSS0_CORE 0_nvic_29     | MCU_M4FSS0_CORE 0  | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_gt_th1_intr_0 | ESM0_esm_lvl_event _137       | ESM0               | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_gt_th1_intr_0 | WKUP_ESM0_esm_lv l_event_8    | WKUP_ESM0          | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_gt_th1_intr_0 | GICSS0_spi_183                | GICSS0             | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_gt_th1_intr_0 | WKUP_R5FSS0_COR E0_intr_183   | WKUP_R5FSS0_COR E0 | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_gt_th2_intr_0 | MCU_M4FSS0_CORE 0_nvic_30     | MCU_M4FSS0_CORE 0  | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_gt_th2_intr_0 | ESM0_esm_lvl_event _138       | ESM0               | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_gt_th2_intr_0 | WKUP_ESM0_esm_lv l_event_10   | WKUP_ESM0          | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_gt_th2_intr_0 | GICSS0_spi_184                | GICSS0             | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_gt_th2_intr_0 | WKUP_R5FSS0_COR E0_intr_184   | WKUP_R5FSS0_COR E0 | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_lt_th0_intr_0 | MCU_M4FSS0_CORE 0_nvic_28     | MCU_M4FSS0_CORE 0  | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_lt_th0_intr_0 | ESM0_esm_lvl_event _136       | ESM0               | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_lt_th0_intr_0 | WKUP_ESM0_esm_lv l_event_9    | WKUP_ESM0          | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_lt_th0_intr_0 | GICSS0_spi_185                | GICSS0             | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_therm_l vl_lt_th0_intr_0 | WKUP_R5FSS0_COR E0_intr_185   | WKUP_R5FSS0_COR E0 | WKUP_VTM0 interrupt request | level  |

## Table 4-42. Hardware Requests for VTM (continued)

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination   | Description                 | Type   |
|-------------------|---------------------------|-------------------------------|---------------|-----------------------------|--------|
| WKUP_VTM0         | WKUP_VTM0_uncorr_ level_0 | ESM0_esm_lvl_event _140       | ESM0          | WKUP_VTM0 interrupt request | level  |
| WKUP_VTM0         | WKUP_VTM0_uncorr_ level_0 | WKUP_ESM0_esm_lv l_event_12   | WKUP_ESM0     | WKUP_VTM0 interrupt request | level  |

## 4.2.3 Power Sleep Controller (PSC)

This section contains the integration details for the PSC module on this device. For further information, see the Power Sleep Controller (PSC) section of the Device Configuration chapter.

## 4.2.3.1 PSCSS Integration

## Table 4-43. PSCSS Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| PSCSS0     | ✓      |       |        |

## 4.2.3.2 PSC\_FW\_0 Integration

## Table 4-44. PSC\_FW\_0 Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| PSC0_FW_0  | ✓      |       |        |

## Table 4-45. Clock Integration for PSC\_FW\_0

| Module Instance   | Module Clock Input   | Source Clock    | Source Control Register   | Description                    |
|-------------------|----------------------|-----------------|---------------------------|--------------------------------|
| PSC0_FW_0         | FICLK                | MAIN_SYSCLK0/24 |                           | functional and interface clock |

## 4.2.3.3 PSC\_ECC\_AGGR\_0 Integration

## Table 4-46. PSC\_ECC\_AGGR\_0 Module Allocations

| Instance        | MAIN   | MCU   | WKUP   |
|-----------------|--------|-------|--------|
| PSC0_ECC_AGGR_0 | ✓      |       |        |

## Table 4-47. Clock Integration for PSC\_ECC\_AGGR\_0

| Module Instance   | Module Clock Input   | Source Clock    | Source Control Register   | Description   |
|-------------------|----------------------|-----------------|---------------------------|---------------|
| PSC0_ECC_AGGR_0   | FICLK                | MAIN_SYSCLK0/24 |                           | None          |

## Table 4-48. Hardware Requests for PSC\_ECC\_AGGR\_0

| Module Instance   | Module Interrupt Signal                            | Destination Interrupt Input   | Destination   | Description                       | Type   |
|-------------------|----------------------------------------------------|-------------------------------|---------------|-----------------------------------|--------|
| PSC0_ECC_AGGR_0   | PSC0_ECC_AGGR_0 _fw_ch_br_ecc_aggr_ corr_level_0   | ESM0_esm_lvl_event _22        | ESM0          | PSC0_ECC_AGGR_0 interrupt request | level  |
| PSC0_ECC_AGGR_0   | PSC0_ECC_AGGR_0 _fw_ch_br_ecc_aggr_ uncorr_level_0 | ESM0_esm_lvl_event _23        | ESM0          | PSC0_ECC_AGGR_0 interrupt request | level  |

## 4.2.4 Pad Configuration Module (PADCFG\_CTRL)

This section contains the integration details for the PADCFG\_CTRL module on this device. For further information, see the Pad Configuration Register Modules (PADCFG\_CTRL) section of the Device Configuration chapter.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.2.4.1 PADCFG\_CTRL Integration

## Table 4-49. PADCFG\_CTRL Module Allocations

| Instance     | MAIN   | MCU   | WKUP   |
|--------------|--------|-------|--------|
| PADCFG_CTRL0 | ✓      |       |        |

## Table 4-50. Clock Integration for PADCFG\_CTRL

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| PADCFG_CTRL0      | VBUSP_CLK            | MAIN_SYSCLK0/4 |                           | None          |

## Table 4-51. Hardware Requests for PADCFG\_CTRL

| Module Instance   | Module Interrupt Signal    | Destination Interrupt Input   | Destination        | Description                    | Type   |
|-------------------|----------------------------|-------------------------------|--------------------|--------------------------------|--------|
| PADCFG_CTRL0      | PADCFG_CTRL0_acc ess_err_0 | MCU_M4FSS0_CORE 0_nvic_39     | MCU_M4FSS0_CORE 0  | PADCFG_CTRL0 interrupt request | level  |
| PADCFG_CTRL0      | PADCFG_CTRL0_acc ess_err_0 | GICSS0_spi_129                | GICSS0             | PADCFG_CTRL0 interrupt request | level  |
| PADCFG_CTRL0      | PADCFG_CTRL0_acc ess_err_0 | WKUP_R5FSS0_COR E0_intr_128   | WKUP_R5FSS0_COR E0 | PADCFG_CTRL0 interrupt request | level  |

## 4.2.5 PLL

## 4.2.5.1 Spread Spectrum PLLs

Table 4-52 lists PLLs that support Spread Spectrum.

## WARNING

Spread Spectrum only available to clock the parallel video peripheral.

## Table 4-52. Spread Spectrum

| PLL Name   | Type               | HSDIV   | Module   |
|------------|--------------------|---------|----------|
| PLL16      | PLLTS16FFCLAFRACF2 | HSDIV0  | DSS_DPI0 |
| PLL17      | PLLTS16FFCLAFRACF2 | HSDIV0  | DSS_DPI1 |