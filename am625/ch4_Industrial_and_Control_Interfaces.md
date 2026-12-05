<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.12 Industrial and Control Interfaces

## 4.12.1 Modular Controller Area Network (MCAN)

This section contains the integration details for the MCAN module on this device. For Further information, see the Modular Controller Area Network (MCAN) section of the Peripherals chapter

## 4.12.1.1 MCAN Unsupported Features

- Debug DMAs - DMA Ack not supported by PDMA architecture. Debug messages can be traced through the RX FIFO.
- TX DMA channels 3-31 are not supported by the Main domain instance (MCAN0)- Only TX\_DMA[2:0] have associated PDMA channels
- DMA is not supported on the MCU domain instances, MCU\_MCAN0 and MCU\_MCAN1

## 4.12.1.2 MCAN Integration

Table 4-202. MCAN Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| MCAN0      | ✓      |       |        |
| MCU_MCAN0  |        | ✓     |        |
| MCU_MCAN1  |        | ✓     |        |

Table 4-203. Integration Attributes for MCAN

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain       |   Index | Default   | Controlla ble   | Dependencies     |
|-------------------|--------------------------|----------------|---------------------|---------|-----------|-----------------|------------------|
| MCAN0             | PSC0                     | GP_Core_CTL    | LPSC_main_mcanss _0 |      35 | OFF       | YES             | LPSC_main_IP     |
| MCU_MCAN0         | WKUP_PSC0                | PD_M4F         | LPSC_MCU_mcanss _0  |       7 | OFF       | YES             | LPSC_MCU_commo n |
| MCU_MCAN1         | WKUP_PSC0                | PD_M4F         | LPSC_MCU_mcanss _1  |       8 | OFF       | YES             | LPSC_MCU_commo n |

## Table 4-204. Clock Integration for MCAN

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                     | Description      |
|-------------------|----------------------|--------------------------|---------------------------------------------|------------------|
| MCAN0             | FCLK                 | MAIN_PLL0_HSDIV4_ CLKOUT | MAIN_CTRL_MMR_C FG0_MCAN0_CLKSE L[1:0]=0    | functional clock |
| MCAN0             | FCLK                 | MCU_EXT_REFCLK0          | MAIN_CTRL_MMR_C FG0_MCAN0_CLKSE L[1:0]=1    | functional clock |
| MCAN0             | FCLK                 | EXT_REFCLK1              | MAIN_CTRL_MMR_C FG0_MCAN0_CLKSE L[1:0]=2    | functional clock |
| MCAN0             | FCLK                 | CLK_12M_RC               | MAIN_CTRL_MMR_C FG0_MCAN0_CLKSE L[1:0]=3    | functional clock |
| MCAN0             | FCLK                 | HFOSC0 (INSTANCE)        | MAIN_CTRL_MMR_C FG0_MCAN0_CLKSE L[1:0]=3    | functional clock |
| MCAN0             | ICLK                 | MAIN_SYSCLK0/4           |                                             | interface clock  |
| MCU_MCAN0         | FCLK                 | MCU_PLL0_HSDIV4_ CLKOUT  | MCU_CTRL_MMR_CF G0_MCU_MCAN0_CL KSEL[1:0]=0 | functional clock |
| MCU_MCAN0         | FCLK                 | MCU_EXT_REFCLK0          | MCU_CTRL_MMR_CF G0_MCU_MCAN0_CL KSEL[1:0]=1 | functional clock |

## Table 4-204. Clock Integration for MCAN (continued)

| Module Instance   | Module Clock Input   | Source Clock            | Source Control Register                     | Description      |
|-------------------|----------------------|-------------------------|---------------------------------------------|------------------|
| MCU_MCAN0         | FCLK                 | CLK_12M_RC              | MCU_CTRL_MMR_CF G0_MCU_MCAN0_CL KSEL[1:0]=2 | functional clock |
| MCU_MCAN0         | FCLK                 | HFOSC0 (INSTANCE)       | MCU_CTRL_MMR_CF G0_MCU_MCAN0_CL KSEL[1:0]=2 | functional clock |
| MCU_MCAN0         | FCLK                 | CLK_12M_RC              | MCU_CTRL_MMR_CF G0_MCU_MCAN0_CL KSEL[1:0]=3 | functional clock |
| MCU_MCAN0         | FCLK                 | HFOSC0 (INSTANCE)       | MCU_CTRL_MMR_CF G0_MCU_MCAN0_CL KSEL[1:0]=3 | functional clock |
| MCU_MCAN0         | ICLK                 | MCU_SYSCLK0/2           |                                             | interface clock  |
| MCU_MCAN1         | FCLK                 | MCU_PLL0_HSDIV4_ CLKOUT | MCU_CTRL_MMR_CF G0_MCU_MCAN1_CL KSEL[1:0]=0 | functional clock |
| MCU_MCAN1         | FCLK                 | MCU_EXT_REFCLK0         | MCU_CTRL_MMR_CF G0_MCU_MCAN1_CL KSEL[1:0]=1 | functional clock |
| MCU_MCAN1         | FCLK                 | CLK_12M_RC              | MCU_CTRL_MMR_CF G0_MCU_MCAN1_CL KSEL[1:0]=2 | functional clock |
| MCU_MCAN1         | FCLK                 | HFOSC0 (INSTANCE)       | MCU_CTRL_MMR_CF G0_MCU_MCAN1_CL KSEL[1:0]=2 | functional clock |
| MCU_MCAN1         | FCLK                 | CLK_12M_RC              | MCU_CTRL_MMR_CF G0_MCU_MCAN1_CL KSEL[1:0]=3 | functional clock |
| MCU_MCAN1         | FCLK                 | HFOSC0 (INSTANCE)       | MCU_CTRL_MMR_CF G0_MCU_MCAN1_CL KSEL[1:0]=3 | functional clock |
| MCU_MCAN1         | ICLK                 | MCU_SYSCLK0/2           |                                             | interface clock  |

## Table 4-205. Reset Integration for MCAN

| Module Instance   | Source    | Description     |
|-------------------|-----------|-----------------|
| MCAN0             | PSC0      | MCAN0 reset     |
| MCU_MCAN0         | WKUP_PSC0 | MCU_MCAN0 reset |
| MCU_MCAN1         | WKUP_PSC0 | MCU_MCAN1 reset |

## Table 4-206. Hardware Requests for MCAN

| Module Instance   | Module Interrupt Signal                 | Destination Interrupt Input   | Destination        | Description             | Type   |
|-------------------|-----------------------------------------|-------------------------------|--------------------|-------------------------|--------|
| MCAN0             | MCAN0_mcanss_ecc_ corr_lvl_int_0        | ESM0_esm_lvl_event _16        | ESM0               | MCAN0 interrupt request | level  |
| MCAN0             | MCAN0_mcanss_ecc_ uncorr_lvl_int_0      | ESM0_esm_lvl_event _78        | ESM0               | MCAN0 interrupt request | level  |
| MCAN0             | MCAN0_mcanss_ext_ ts_rollover_lvl_int_0 | GICSS0_spi_186                | GICSS0             | MCAN0 interrupt request | level  |
| MCAN0             | MCAN0_mcanss_ext_ ts_rollover_lvl_int_0 | WKUP_R5FSS0_COR E0_intr_186   | WKUP_R5FSS0_COR E0 | MCAN0 interrupt request | level  |
| MCAN0             | MCAN0_mcanss_fe_0                       | PDMA0_mcanss_main _0_fe_0     | PDMA0              | MCAN0 interrupt request | pulse  |
| MCAN0             | MCAN0_mcanss_fe_1                       | PDMA0_mcanss_main _0_fe_1     | PDMA0              | MCAN0 interrupt request | pulse  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-206. Hardware Requests for MCAN (continued)

| Module Instance   | Module Interrupt Signal                      | Destination Interrupt Input   | Destination        | Description                 | Type   |
|-------------------|----------------------------------------------|-------------------------------|--------------------|-----------------------------|--------|
| MCAN0             | MCAN0_mcanss_fe_2                            | PDMA0_mcanss_main _0_fe_2     | PDMA0              | MCAN0 interrupt request     | pulse  |
| MCAN0             | MCAN0_mcanss_mca n_lvl_int_0                 | GICSS0_spi_187                | GICSS0             | MCAN0 interrupt request     | level  |
| MCAN0             | MCAN0_mcanss_mca n_lvl_int_0                 | WKUP_R5FSS0_COR E0_intr_187   | WKUP_R5FSS0_COR E0 | MCAN0 interrupt request     | level  |
| MCAN0             | MCAN0_mcanss_mca n_lvl_int_1                 | GICSS0_spi_188                | GICSS0             | MCAN0 interrupt request     | level  |
| MCAN0             | MCAN0_mcanss_mca n_lvl_int_1                 | WKUP_R5FSS0_COR E0_intr_188   | WKUP_R5FSS0_COR E0 | MCAN0 interrupt request     | level  |
| MCAN0             | MCAN0_mcanss_tx_d ma_0                       | PDMA0_mcanss_main _0_tx_0     | PDMA0              | MCAN0 interrupt request     | pulse  |
| MCAN0             | MCAN0_mcanss_tx_d ma_1                       | PDMA0_mcanss_main _0_tx_1     | PDMA0              | MCAN0 interrupt request     | pulse  |
| MCAN0             | MCAN0_mcanss_tx_d ma_2                       | PDMA0_mcanss_main _0_tx_2     | PDMA0              | MCAN0 interrupt request     | pulse  |
| MCU_MCAN0         | MCU_MCAN0_mcans s_ecc_corr_lvl_int_0         | WKUP_ESM0_esm_lv l_event_16   | WKUP_ESM0          | MCU_MCAN0 interrupt request | level  |
| MCU_MCAN0         | MCU_MCAN0_mcans s_ecc_uncorr_lvl_int_ 0      | WKUP_ESM0_esm_lv l_event_17   | WKUP_ESM0          | MCU_MCAN0 interrupt request | level  |
| MCU_MCAN0         | MCU_MCAN0_mcans s_ext_ts_rollover_lvl_i nt_0 | MCU_M4FSS0_CORE 0_nvic_42     | MCU_M4FSS0_CORE 0  | MCU_MCAN0 interrupt request | level  |
| MCU_MCAN0         | MCU_MCAN0_mcans s_mcan_lvl_int_0             | MCU_M4FSS0_CORE 0_nvic_43     | MCU_M4FSS0_CORE 0  | MCU_MCAN0 interrupt request | level  |
| MCU_MCAN0         | MCU_MCAN0_mcans s_mcan_lvl_int_1             | MCU_M4FSS0_CORE 0_nvic_44     | MCU_M4FSS0_CORE 0  | MCU_MCAN0 interrupt request | level  |
| MCU_MCAN1         | MCU_MCAN1_mcans s_ecc_corr_lvl_int_0         | WKUP_ESM0_esm_lv l_event_18   | WKUP_ESM0          | MCU_MCAN1 interrupt request | level  |
| MCU_MCAN1         | MCU_MCAN1_mcans s_ecc_uncorr_lvl_int_ 0      | WKUP_ESM0_esm_lv l_event_19   | WKUP_ESM0          | MCU_MCAN1 interrupt request | level  |
| MCU_MCAN1         | MCU_MCAN1_mcans s_ext_ts_rollover_lvl_i nt_0 | MCU_M4FSS0_CORE 0_nvic_45     | MCU_M4FSS0_CORE 0  | MCU_MCAN1 interrupt request | level  |
| MCU_MCAN1         | MCU_MCAN1_mcans s_mcan_lvl_int_0             | MCU_M4FSS0_CORE 0_nvic_46     | MCU_M4FSS0_CORE 0  | MCU_MCAN1 interrupt request | level  |
| MCU_MCAN1         | MCU_MCAN1_mcans s_mcan_lvl_int_1             | MCU_M4FSS0_CORE 0_nvic_47     | MCU_M4FSS0_CORE 0  | MCU_MCAN1 interrupt request | level  |

## 4.12.2 Enhanced Capture (ECAP)

This section contains the integration details for the ECAP module on this device. For Further information, see the Enhanced Capture (ECAP) section of the Peripherals chapter

## 4.12.2.1 ECAP Unsupported Features

The following features are not supported on this family of devices:

- There are no unsupported features

## 4.12.2.2 ECAP Integration

Table 4-207. ECAP Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| ECAP0      | ✓      |       |        |
| ECAP1      | ✓      |       |        |
| ECAP2      | ✓      |       |        |

## Table 4-208. Integration Attributes for ECAP

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies            |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|-------------------------|
| ECAP0             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| ECAP1             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| ECAP2             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |

## Table 4-209. Clock Integration for ECAP

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description                    |
|-------------------|----------------------|----------------|---------------------------|--------------------------------|
| ECAP0             | FICLK                | MAIN_SYSCLK0/4 |                           | functional and interface clock |
| ECAP1             | FICLK                | MAIN_SYSCLK0/4 |                           | functional and interface clock |
| ECAP2             | FICLK                | MAIN_SYSCLK0/4 |                           | functional and interface clock |

## Table 4-210. Reset Integration for ECAP

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| ECAP0             | PSC0     | ECAP0 reset   |
| ECAP1             | PSC0     | ECAP1 reset   |
| ECAP2             | PSC0     | ECAP2 reset   |

## Table 4-211. Hardware Requests for ECAP

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination   | Description             | Type   |
|-------------------|---------------------------|-------------------------------|---------------|-------------------------|--------|
| ECAP0             | ECAP0_ecap_int_0          | GICSS0_spi_145                | GICSS0        | ECAP0 interrupt request | pulse  |
| ECAP0             | ECAP0_ecap_int_0          | ICSSM0_pr1_slv_intr_ 10       | ICSSM0        | ECAP0 interrupt request | pulse  |
| ECAP1             | ECAP1_ecap_int_0          | GICSS0_spi_146                | GICSS0        | ECAP1 interrupt request | pulse  |
| ECAP1             | ECAP1_ecap_int_0          | ICSSM0_pr1_slv_intr_ 3        | ICSSM0        | ECAP1 interrupt request | pulse  |
| ECAP2             | ECAP2_ecap_int_0          | GICSS0_spi_147                | GICSS0        | ECAP2 interrupt request | pulse  |
| ECAP2             | ECAP2_ecap_int_0          | ICSSM0_pr1_slv_intr_ 4        | ICSSM0        | ECAP2 interrupt request | pulse  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.12.3 Enhanced Pulse Width Modulation (EPWM)

This section contains the integration details for the EPWM module on this device. For Further information, see the Enhanced Pulse Width Modulation (EPWM) section of the Peripherals chapter

## 4.12.3.1 EPWM Unsupported Features

The following features are not supported on this family of devices:

- EPWM digital comparators
- Hi Res Extension (Delay Line Based)

## 4.12.3.2 EPWM Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| EPWM0      | ✓      |       |        |
| EPWM1      | ✓      |       |        |
| EPWM2      | ✓      |       |        |

## Table 4-212. EPWM Module Allocations

## Table 4-213. Integration Attributes for EPWM

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies            |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|-------------------------|
| EPWM0             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| EPWM1             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| EPWM2             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |

## Table 4-214. Clock Integration for EPWM

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description                    |
|-------------------|----------------------|----------------|---------------------------|--------------------------------|
| EPWM0             | FICLK                | MAIN_SYSCLK0/2 |                           | functional and interface clock |
| EPWM1             | FICLK                | MAIN_SYSCLK0/2 |                           | functional and interface clock |
| EPWM2             | FICLK                | MAIN_SYSCLK0/2 |                           | functional and interface clock |

## Table 4-215. Reset Integration for EPWM

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| EPWM0             | PSC0     | EPWM0 reset   |
| EPWM1             | PSC0     | EPWM1 reset   |
| EPWM2             | PSC0     | EPWM2 reset   |

## Table 4-216. Hardware Requests for EPWM

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination             | Description             | Type   |
|-------------------|---------------------------|-------------------------------|-------------------------|-------------------------|--------|
| EPWM0             | EPWM0_epwm_etint_ 0       | MCU_M4FSS0_CORE 0_nvic_36     | MCU_M4FSS0_CORE 0       | EPWM0 interrupt request | pulse  |
| EPWM0             | EPWM0_epwm_etint_ 0       | GICSS0_spi_229                | GICSS0                  | EPWM0 interrupt request | pulse  |
| EPWM0             | EPWM0_epwm_etint_ 0       | ICSSM0_pr1_slv_intr_ 11       | ICSSM0                  | EPWM0 interrupt request | pulse  |
| EPWM0             | EPWM0_epwm_synco _o_0     | TIMESYNC_EVENT_ ROUTER0_in_8  | TIMESYNC_EVENT_ ROUTER0 | EPWM0 interrupt request | level  |
| EPWM0             | EPWM0_epwm_synco ut_0     | EPWM1_epwm_synci n_0          | EPWM1                   | EPWM0 interrupt request | level  |

## Table 4-216. Hardware Requests for EPWM (continued)

<!-- image -->

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination       | Description             | Type   |
|-------------------|---------------------------|-------------------------------|-------------------|-------------------------|--------|
| EPWM0             | EPWM0_epwm_tripzin t_0    | ICSSM0_pr1_slv_intr_ 24       | ICSSM0            | EPWM0 interrupt request | pulse  |
| EPWM0             | EPWM0_epwm_tripzin t_0    | GICSS0_spi_230                | GICSS0            | EPWM0 interrupt request | pulse  |
| EPWM1             | EPWM1_epwm_etint_ 0       | MCU_M4FSS0_CORE 0_nvic_37     | MCU_M4FSS0_CORE 0 | EPWM1 interrupt request | pulse  |
| EPWM1             | EPWM1_epwm_etint_ 0       | GICSS0_spi_231                | GICSS0            | EPWM1 interrupt request | pulse  |
| EPWM1             | EPWM1_epwm_etint_ 0       | ICSSM0_pr1_slv_intr_ 14       | ICSSM0            | EPWM1 interrupt request | pulse  |
| EPWM1             | EPWM1_epwm_synco ut_0     | EPWM2_epwm_synci n_0          | EPWM2             | EPWM1 interrupt request | level  |
| EPWM1             | EPWM1_epwm_tripzin t_0    | ICSSM0_pr1_slv_intr_ 24       | ICSSM0            | EPWM1 interrupt request | pulse  |
| EPWM1             | EPWM1_epwm_tripzin t_0    | GICSS0_spi_233                | GICSS0            | EPWM1 interrupt request | pulse  |
| EPWM2             | EPWM2_epwm_etint_ 0       | MCU_M4FSS0_CORE 0_nvic_38     | MCU_M4FSS0_CORE 0 | EPWM2 interrupt request | pulse  |
| EPWM2             | EPWM2_epwm_etint_ 0       | GICSS0_spi_234                | GICSS0            | EPWM2 interrupt request | pulse  |
| EPWM2             | EPWM2_epwm_etint_ 0       | ICSSM0_pr1_slv_intr_ 5        | ICSSM0            | EPWM2 interrupt request | pulse  |
| EPWM2             | EPWM2_epwm_tripzin t_0    | ICSSM0_pr1_slv_intr_ 24       | ICSSM0            | EPWM2 interrupt request | pulse  |
| EPWM2             | EPWM2_epwm_tripzin t_0    | GICSS0_spi_235                | GICSS0            | EPWM2 interrupt request | pulse  |

<!-- image -->

## 4.12.4 Enhanced Quadrature Encoder Pulse (EQEP)

This section contains the integration details for the EQEP module on this device. For Further information, see the Enhanced Quadrature Encoder Pulse (EQEP) section of the Peripherals chapter

## 4.12.4.1 EQEP Unsupported Features

The following features are not supported on this family of devices:

- EQEPA\_i[15:1], EQEPB\_i[15:1] are not pinned out.

## 4.12.4.2 EQEP Integration

## Table 4-217. EQEP Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| EQEP0      | ✓      |       |        |
| EQEP1      | ✓      |       |        |
| EQEP2      | ✓      |       |        |

## Table 4-218. Integration Attributes for EQEP

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies            |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|-------------------------|
| EQEP0             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| EQEP1             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| EQEP2             | PSC0                     | GP_Core_CTL    | LPSC_main_IP    |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |

## Table 4-219. Clock Integration for EQEP

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description                    |
|-------------------|----------------------|----------------|---------------------------|--------------------------------|
| EQEP0             | FICLK                | MAIN_SYSCLK0/4 |                           | functional and interface clock |
| EQEP1             | FICLK                | MAIN_SYSCLK0/4 |                           | functional and interface clock |
| EQEP2             | FICLK                | MAIN_SYSCLK0/4 |                           | functional and interface clock |

## Table 4-220. Reset Integration for EQEP

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| EQEP0             | PSC0     | EQEP0 reset   |
| EQEP1             | PSC0     | EQEP1 reset   |
| EQEP2             | PSC0     | EQEP2 reset   |

## Table 4-221. Hardware Requests for EQEP

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination   | Description             | Type   |
|-------------------|---------------------------|-------------------------------|---------------|-------------------------|--------|
| EQEP0             | EQEP0_eqep_int_0          | GICSS0_spi_148                | GICSS0        | EQEP0 interrupt request | pulse  |
| EQEP0             | EQEP0_eqep_int_0          | ICSSM0_pr1_slv_intr_ 13       | ICSSM0        | EQEP0 interrupt request | pulse  |
| EQEP1             | EQEP1_eqep_int_0          | GICSS0_spi_149                | GICSS0        | EQEP1 interrupt request | pulse  |
| EQEP1             | EQEP1_eqep_int_0          | ICSSM0_pr1_slv_intr_ 16       | ICSSM0        | EQEP1 interrupt request | pulse  |
| EQEP2             | EQEP2_eqep_int_0          | GICSS0_spi_150                | GICSS0        | EQEP2 interrupt request | pulse  |
| EQEP2             | EQEP2_eqep_int_0          | ICSSM0_pr1_slv_intr_ 17       | ICSSM0        | EQEP2 interrupt request | pulse  |