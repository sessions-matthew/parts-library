## 4.3 Processors and Accelerators

## 4.3.1 Arm Cortex A53 Subsystem (A53SS)

This section contains the integration details for the A53SS module on this device. For Further information, see the Arm Cortex A53 Subsystem (A53SS) section of the Processors and Accelerators chapter

## 4.3.1.1 A53SS Unsupported Features

The following features are not supported on this family of devices:

- There are no unsupported features

## 4.3.1.2 A53SS Integration

Table 4-53. A53SS Module Allocations

| Instance      | MAIN   | MCU   | WKUP   |
|---------------|--------|-------|--------|
| A53SS0_CORE_0 | ✓      |       |        |
| A53SS0_CORE_1 | ✓      |       |        |
| A53SS0_CORE_2 | ✓      |       |        |
| A53SS0_CORE_3 | ✓      |       |        |
| A53SS0        | ✓      |       |        |

Table 4-54. Integration Attributes for A53SS

| Module Instance   | Power Sleep Controller   | Power Domain     | Module Domain       |   Index | Default   | Controlla ble   | Dependencies        |
|-------------------|--------------------------|------------------|---------------------|---------|-----------|-----------------|---------------------|
| A53SS0_CORE_0     | PSC0                     | PD_A53_0         | LPSC_A53_0          |      45 | OFF       | YES             | LPSC_A53_cluster_ 0 |
| A53SS0_CORE_1     | PSC0                     | PD_A53_1         | LPSC_A53_1          |      46 | OFF       | YES             | LPSC_A53_cluster_ 0 |
| A53SS0_CORE_2     | PSC0                     | PD_A53_2         | LPSC_A53_2          |      47 | OFF       | YES             | LPSC_A53_cluster_ 0 |
| A53SS0_CORE_3     | PSC0                     | PD_A53_3         | LPSC_A53_3          |      48 | OFF       | YES             | LPSC_A53_cluster_ 0 |
| A53SS0            | PSC0                     | PD_A53_cluster_0 | LPSC_A53_cluster_ 0 |      42 | OFF       | YES             | LPSC_main_IP        |

Table 4-55. Clock Integration for A53SS

| Module Instance   | Module Clock Input     | Source Clock             | Source Control Register   | Description   |
|-------------------|------------------------|--------------------------|---------------------------|---------------|
| A53SS0_CORE_0     | CLK                    | MAIN_PLL8_HSDIV0_ CLKOUT |                           | None          |
| A53SS0_CORE_1     | CLK                    | MAIN_PLL8_HSDIV0_ CLKOUT |                           | None          |
| A53SS0_CORE_2     | CLK                    | MAIN_PLL8_HSDIV0_ CLKOUT |                           | None          |
| A53SS0_CORE_3     | A53_CORE3_ARM_C LK_CLK | MAIN_PLL8_HSDIV0_ CLKOUT |                           | None          |
| A53SS0            | COREPAC_ARM_CLK        | MAIN_PLL8_HSDIV0_ CLKOUT |                           | a53ss clock   |
| A53SS0            | PLL_CTRL_CLK           | MAIN_SYSCLK0/2           |                           | None          |

## Table 4-56. Reset Integration for A53SS

| Module Instance   | Source   | Description         |
|-------------------|----------|---------------------|
| A53SS0_CORE_0     | PSC0     | A53SS0_CORE_0 reset |
| A53SS0_CORE_1     | PSC0     | A53SS0_CORE_1 reset |
| A53SS0_CORE_2     | PSC0     | A53SS0_CORE_2 reset |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-56. Reset Integration for A53SS (continued)

| Module Instance   | Source   | Description         |
|-------------------|----------|---------------------|
| A53SS0_CORE_3     | PSC0     | A53SS0_CORE_3 reset |
| A53SS0            | PSC0     | A53SS0 reset        |

## Table 4-57. Hardware Requests for A53SS

| Module Instance   | Module Interrupt Signal                     | Destination Interrupt Input   | Destination   | Description              | Type   |
|-------------------|---------------------------------------------|-------------------------------|---------------|--------------------------|--------|
| A53SS0            | A53SS0_cnthpirq0_0                          | GICSS0_ppi0_0_26              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cnthpirq1_0                          | GICSS0_ppi0_1_26              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cnthpirq2_0                          | GICSS0_ppi0_2_26              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cnthpirq3_0                          | GICSS0_ppi0_3_26              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntpnsirq0_0                         | GICSS0_ppi0_0_30              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntpnsirq1_0                         | GICSS0_ppi0_1_30              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntpnsirq2_0                         | GICSS0_ppi0_2_30              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntpnsirq3_0                         | GICSS0_ppi0_3_30              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntpsirq0_0                          | GICSS0_ppi0_0_29              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntpsirq1_0                          | GICSS0_ppi0_1_29              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntpsirq2_0                          | GICSS0_ppi0_2_29              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntpsirq3_0                          | GICSS0_ppi0_3_29              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntvirq0_0                           | GICSS0_ppi0_0_27              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntvirq1_0                           | GICSS0_ppi0_1_27              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntvirq2_0                           | GICSS0_ppi0_2_27              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_cntvirq3_0                           | GICSS0_ppi0_3_27              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_commirq0_0                           | GICSS0_ppi0_0_22              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_commirq1_0                           | GICSS0_ppi0_1_22              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_commirq2_0                           | GICSS0_ppi0_2_22              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_commirq3_0                           | GICSS0_ppi0_3_22              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq0_0                            | GICSS0_ppi0_0_24              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq0_0                            | GICSS0_ppi0_1_17              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq0_0                            | GICSS0_ppi0_2_17              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq0_0                            | GICSS0_ppi0_3_17              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq1_0                            | GICSS0_ppi0_0_18              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq1_0                            | GICSS0_ppi0_1_24              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq1_0                            | GICSS0_ppi0_2_18              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq1_0                            | GICSS0_ppi0_3_18              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq2_0                            | GICSS0_ppi0_0_19              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq2_0                            | GICSS0_ppi0_1_19              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq2_0                            | GICSS0_ppi0_2_24              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq2_0                            | GICSS0_ppi0_3_19              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq3_0                            | GICSS0_ppi0_0_20              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq3_0                            | GICSS0_ppi0_1_20              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq3_0                            | GICSS0_ppi0_2_20              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ctiirq3_0                            | GICSS0_ppi0_3_24              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ecc_eccaggr 0_corrected_err_level _0 | ESM0_esm_lvl_event _24        | ESM0          | A53SS0 interrupt request | level  |

## Table 4-57. Hardware Requests for A53SS (continued)

<!-- image -->

| Module Instance   | Module Interrupt Signal                              | Destination Interrupt Input   | Destination   | Description              | Type   |
|-------------------|------------------------------------------------------|-------------------------------|---------------|--------------------------|--------|
| A53SS0            | A53SS0_ecc_eccaggr 0_uncorrected_err_lev el_0        | ESM0_esm_lvl_event _94        | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ecc_eccaggr 1_corrected_err_level _0          | ESM0_esm_lvl_event _25        | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ecc_eccaggr 1_uncorrected_err_lev el_0        | ESM0_esm_lvl_event _93        | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ecc_eccaggr 2_corrected_err_level _0          | ESM0_esm_lvl_event _45        | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ecc_eccaggr 2_uncorrected_err_lev el_0        | ESM0_esm_lvl_event _46        | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ecc_eccaggr 3_corrected_err_level _0          | ESM0_esm_lvl_event _47        | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ecc_eccaggr 3_uncorrected_err_lev el_0        | ESM0_esm_lvl_event _48        | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ecc_eccaggr _corepac_corrected_e rr_level_0   | ESM0_esm_lvl_event _26        | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_ecc_eccaggr _corepac_uncorrected _err_level_0 | ESM0_esm_lvl_event _95        | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_exterrirq_0                                   | ESM0_esm_lvl_event _144       | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_interrirq_0                                   | ESM0_esm_lvl_event _145       | ESM0          | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_pmuirq0_0                                     | GICSS0_ppi0_0_23              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_pmuirq1_0                                     | GICSS0_ppi0_1_23              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_pmuirq2_0                                     | GICSS0_ppi0_2_23              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_pmuirq3_0                                     | GICSS0_ppi0_3_23              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_vcpumntirq0 _0                                | GICSS0_ppi0_0_25              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_vcpumntirq1 _0                                | GICSS0_ppi0_1_25              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_vcpumntirq2 _0                                | GICSS0_ppi0_2_25              | GICSS0        | A53SS0 interrupt request | level  |
| A53SS0            | A53SS0_vcpumntirq3 _0                                | GICSS0_ppi0_3_25              | GICSS0        | A53SS0 interrupt request | level  |

## 4.3.1.3 a53\_rs\_bw\_limiter Integration

## Table 4-58. A53\_RS\_BW\_LIMITER Module Allocations

| Instance           | MAIN   | MCU   | WKUP   |
|--------------------|--------|-------|--------|
| A53_RS_BW_LIMITER0 | ✓      |       |        |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-59. Clock Integration for a53\_rs\_bw\_limiter

| Module Instance     | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|---------------------|----------------------|----------------|---------------------------|---------------|
| A53_RS_BW_LIMITE R0 | CLK_CLK              | MAIN_SYSCLK0/2 |                           | None          |

## 4.3.1.4 a53\_ws\_bw\_limiter Integration

## Table 4-60. A53\_WS\_BW\_LIMITER Module Allocations

| Instance           | MAIN   | MCU   | WKUP   |
|--------------------|--------|-------|--------|
| A53_WS_BW_LIMITER1 | ✓      |       |        |

## Table 4-61. Clock Integration for a53\_ws\_bw\_limiter

| Module Instance     | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|---------------------|----------------------|----------------|---------------------------|---------------|
| A53_WS_BW_LIMITE R1 | CLK_CLK              | MAIN_SYSCLK0/2 |                           | None          |

## 4.3.2 Arm Cortex R5F Subsystem (WKUP\_R5FSS)

This section contains the integration details for the WKUP\_R5FSS module on this device. For Further information, see the Arm Cortex R5F Subsystem (WKUP\_R5FSS) section of the Processors and Accelerators chapter

## 4.3.2.1 WKUP\_R5FSS Unsupported Features

The following features are not supported on this family of devices:

- CPU1 is not supported. This family of devices only supports a single core R5F implementaion

## 4.3.2.2 WKUP\_R5FSS Integration

## Table 4-62. WKUP\_R5FSS Module Allocations

| Instance            | MAIN   | MCU   | WKUP   |
|---------------------|--------|-------|--------|
| WKUP_R5FSS0         |        |       | ✓      |
| WKUP_R5FSS0_CORE0   |        |       | ✓      |
| WKUP_R5FSS0_COMMON0 |        |       | ✓      |

## Table 4-63. Integration Attributes for WKUP\_R5FSS

| Module Instance    | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies        |
|--------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|---------------------|
| WKUP_R5FSS0_CO RE0 | PSC0                     | GP_Core_CTL    | LPSC_main_dm    |       1 | OFF       | YES             | LPSC_main_alwayso n |

## Table 4-64. Clock Integration for WKUP\_R5FSS

| Module Instance    | Module Clock Input   | Source Clock   | Source Control Register   | Description     |
|--------------------|----------------------|----------------|---------------------------|-----------------|
| WKUP_R5FSS0_COR E0 | CLK                  | DM_CLK         |                           | None            |
| WKUP_R5FSS0_COR E0 | ICLK                 | DM_CLK         |                           | interface clock |

## Table 4-65. Reset Integration for WKUP\_R5FSS

| Module Instance   | Source   | Description             |
|-------------------|----------|-------------------------|
| WKUP_R5FSS0_CORE0 | PSC0     | WKUP_R5FSS0_CORE0 reset |

## Table 4-66. Hardware Requests for WKUP\_R5FSS

| Module Instance    | Module Interrupt Signal                     | Destination Interrupt Input   | Destination        | Description                         | Type   |
|--------------------|---------------------------------------------|-------------------------------|--------------------|-------------------------------------|--------|
| WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_COR E0_cti_0                    | WKUP_R5FSS0_COR E0_intr_175   | WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_CORE0 interrupt request | level  |
| WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_COR E0_ecc_corrected_lev el_0   | ESM0_esm_lvl_event _30        | ESM0               | WKUP_R5FSS0_CORE0 interrupt request | level  |
| WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_COR E0_ecc_uncorrected_l evel_0 | ESM0_esm_lvl_event _91        | ESM0               | WKUP_R5FSS0_CORE0 interrupt request | level  |
| WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_COR E0_exp_intr_0               | ESM0_esm_lvl_event _124       | ESM0               | WKUP_R5FSS0_CORE0 interrupt request | level  |
| WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_COR E0_exp_intr_0               | WKUP_R5FSS0_COR E0_intr_4     | WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_CORE0 interrupt request | level  |
| WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_COR E0_pmu_0                    | WKUP_R5FSS0_COR E0_intr_58    | WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_CORE0 interrupt request | level  |
| WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_COR E0_valfiq_0                 | WKUP_R5FSS0_COR E0_intr_59    | WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_CORE0 interrupt request | level  |
| WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_COR E0_valirq_0                 | WKUP_R5FSS0_COR E0_intr_60    | WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_CORE0 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-66. Hardware Requests for WKUP\_R5FSS (continued)

| Module Instance      | Module Interrupt Signal                 | Destination Interrupt Input   | Destination        | Description                           | Type   |
|----------------------|-----------------------------------------|-------------------------------|--------------------|---------------------------------------|--------|
| WKUP_R5FSS0_CO MMON0 | WKUP_R5FSS0_CO MMON0_commrx_lev el_0_0  | WKUP_R5FSS0_COR E0_intr_5     | WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_COMMON0 interrupt request | level  |
| WKUP_R5FSS0_CO MMON0 | WKUP_R5FSS0_CO MMON0_commtx_leve l_0_0  | WKUP_R5FSS0_COR E0_intr_6     | WKUP_R5FSS0_COR E0 | WKUP_R5FSS0_COMMON0 interrupt request | level  |
| WKUP_R5FSS0_CO MMON0 | WKUP_R5FSS0_CO MMON0_ecc_de_to_e sm_0_0 | ESM0_esm_lvl_event _40        | ESM0               | WKUP_R5FSS0_COMMON0 interrupt request | level  |
| WKUP_R5FSS0_CO MMON0 | WKUP_R5FSS0_CO MMON0_ecc_se_to_e sm_0_0 | ESM0_esm_lvl_event _42        | ESM0               | WKUP_R5FSS0_COMMON0 interrupt request | level  |

## 4.3.3 Arm Cortex M4F Subsystem (MCU\_M4FSS)

This section contains the integration details for the MCU\_M4FSS module on this device. For Further information, see the Arm Cortex M4F Subsystem (MCU\_M4FSS) section of the Processors and Accelerators chapter

## 4.3.3.1 MCU\_M4FSS Unsupported Features

The following features are not supported on this family of devices:

- Bit Banding
- Big Endian

## 4.3.3.2 M4FSS Integration

## Table 4-67. M4FSS Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| MCU_M4FSS0 |        | ✓     |        |

## 4.3.3.3 M4FSS\_CBASS\_0 Integration

## Table 4-68. M4FSS\_CBASS\_0 Module Allocations

| Instance           | MAIN   | MCU   | WKUP   |
|--------------------|--------|-------|--------|
| MCU_M4FSS0_CBASS_0 |        | ✓     |        |

## 4.3.3.4 M4FSS\_CORE0 Integration

## Table 4-69. M4FSS\_CORE0 Module Allocations

| Instance         | MAIN   | MCU   | WKUP   |
|------------------|--------|-------|--------|
| MCU_M4FSS0_CORE0 |        | ✓     |        |

## Table 4-70. Clock Integration for M4FSS\_CORE0

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register                     | Description   |
|-------------------|----------------------|----------------|---------------------------------------------|---------------|
| MCU_M4FSS0_CORE 0 | DAP_CLK              | MCU_SYSCLK0/2  |                                             | None          |
| MCU_M4FSS0_CORE 0 | VBUS_CLK             | MCU_SYSCLK0    | MCU_CTRL_MMR_CF G0_MCU_M4FSS_CL KSEL[0:0]=0 | None          |
| MCU_M4FSS0_CORE 0 | VBUS_CLK             | MCU_SYSCLK0    | MCU_CTRL_MMR_CF G0_MCU_M4FSS_CL KSEL[0:0]=1 | None          |

## 4.3.3.5 M4FSS\_CORTEX\_M4F\_SS\_0 Integration

## Table 4-71. M4FSS\_CORTEX\_M4F\_SS\_0 Module Allocations

| Instance                   | MAIN   | MCU   | WKUP   |
|----------------------------|--------|-------|--------|
| MCU_M4FSS0_CORTEX_M4F_SS_0 |        | ✓     |        |

## Table 4-72. Clock Integration for M4FSS\_CORTEX\_M4F\_SS\_0

| Module Instance             | Module Clock Input   | Source Clock   | Source Control Register                     | Description   |
|-----------------------------|----------------------|----------------|---------------------------------------------|---------------|
| MCU_M4FSS0_CORT EX_M4F_SS_0 | DAP_CLK              | MCU_SYSCLK0/2  |                                             | None          |
| MCU_M4FSS0_CORT EX_M4F_SS_0 | VBUS_CLK             | MCU_SYSCLK0    | MCU_CTRL_MMR_CF G0_MCU_M4FSS_CL KSEL[0:0]=0 | None          |
| MCU_M4FSS0_CORT EX_M4F_SS_0 | VBUS_CLK             | MCU_SYSCLK0    | MCU_CTRL_MMR_CF G0_MCU_M4FSS_CL KSEL[0:0]=1 | None          |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.3.3.6 M4FSS\_DRAM\_0 Integration

## Table 4-73. M4FSS\_DRAM\_0 Module Allocations

| Instance          | MAIN   | MCU   | WKUP   |
|-------------------|--------|-------|--------|
| MCU_M4FSS0_DRAM_0 |        | ✓     |        |

## Table 4-74. Clock Integration for M4FSS\_DRAM\_0

| Module Instance    | Module Clock Input   | Source Clock   | Source Control Register                     | Description   |
|--------------------|----------------------|----------------|---------------------------------------------|---------------|
| MCU_M4FSS0_DRAM _0 | CLK                  | MCU_SYSCLK0/2  | MCU_CTRL_MMR_CF G0_MCU_M4FSS_CL KSEL[0:0]=0 | None          |
| MCU_M4FSS0_DRAM _0 | CLK                  | MCU_SYSCLK0/2  | MCU_CTRL_MMR_CF G0_MCU_M4FSS_CL KSEL[0:0]=1 | None          |

## 4.3.3.7 M4FSS\_ECC\_AGGR\_0 Integration

## Table 4-75. M4FSS\_ECC\_AGGR\_0 Module Allocations

| Instance              | MAIN   | MCU   | WKUP   |
|-----------------------|--------|-------|--------|
| MCU_M4FSS0_ECC_AGGR_0 |        | ✓     |        |

## Table 4-76. Clock Integration for M4FSS\_ECC\_AGGR\_0

| Module Instance        | Module Clock Input   | Source Clock   | Source Control Register                     | Description   |
|------------------------|----------------------|----------------|---------------------------------------------|---------------|
| MCU_M4FSS0_ECC_ AGGR_0 | FICLK                | MCU_SYSCLK0/2  | MCU_CTRL_MMR_CF G0_MCU_M4FSS_CL KSEL[0:0]=0 | None          |
| MCU_M4FSS0_ECC_ AGGR_0 | FICLK                | MCU_SYSCLK0/2  | MCU_CTRL_MMR_CF G0_MCU_M4FSS_CL KSEL[0:0]=1 | None          |

## Table 4-77. Hardware Requests for M4FSS\_ECC\_AGGR\_0

| Module Instance        | Module Interrupt Signal                             | Destination Interrupt Input   | Destination   | Description                              | Type   |
|------------------------|-----------------------------------------------------|-------------------------------|---------------|------------------------------------------|--------|
| MCU_M4FSS0_ECC_ AGGR_0 | MCU_M4FSS0_ECC_ AGGR_0_ecc_correct ed_err_level_0   | WKUP_ESM0_esm_lv l_event_4    | WKUP_ESM0     | MCU_M4FSS0_ECC_AGGR _0 interrupt request | level  |
| MCU_M4FSS0_ECC_ AGGR_0 | MCU_M4FSS0_ECC_ AGGR_0_ecc_uncorre cted_err_level_0 | WKUP_ESM0_esm_lv l_event_5    | WKUP_ESM0     | MCU_M4FSS0_ECC_AGGR _0 interrupt request | level  |

## 4.3.4 Programmable Real-Time Unit Subsystem (PRUSS)

This section contains the integration details for the PRUSS module on this device. For Further information, see the Programmable Real-Time Unit Subsystem(PRUSS) section of the Processors and Accelerators chapter

## 4.3.4.1 PRUSS Unsupported Features

The following features are not supported on this family of devices:

- Industrial Communications Subsystem features
- -Ethernet (MII, MDIO, Industrial Communication Protocols are not supported)
- -Three Channel Peripheral Interface (EnDat 2.2 and BiSS not supported)
- -Sigma-Delta (SD)

## 4.3.4.2 ICSSM Integration

Table 4-78. ICSSM Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| ICSSM0     | ✓      |       |        |

## Table 4-79. Integration Attributes for ICSSM

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies     |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|------------------|
| ICSSM0            | PSC0                     | PD_ICSSM       | LPSC_ICSSM      |      40 | OFF       | YES             | LPSC_SMS_commo n |

Table 4-80. Clock Integration for ICSSM

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                     | Description   |
|-------------------|----------------------|--------------------------|---------------------------------------------|---------------|
| ICSSM0            | CORE_CLK             | MAIN_PLL2_HSDIV0_ CLKOUT | MAIN_CTRL_MMR_C FG0_ICSSM0_CLKSE L[0:0]=0   | None          |
| ICSSM0            | CORE_CLK             | MAIN_PLL0_HSDIV9_ CLKOUT | MAIN_CTRL_MMR_C FG0_ICSSM0_CLKSE L[0:0]=1   | None          |
| ICSSM0            | IEP_CLK              | MAIN_PLL2_HSDIV5_ CLKOUT | MAIN_CTRL_MMR_C FG0_ICSSM0_CLKSE L[18:16]=0 | None          |
| ICSSM0            | IEP_CLK              | MAIN_PLL0_HSDIV6_ CLKOUT | MAIN_CTRL_MMR_C FG0_ICSSM0_CLKSE L[18:16]=1 | None          |
| ICSSM0            | IEP_CLK              | CP_GEMAC_CPTS_R EF_CLK   | MAIN_CTRL_MMR_C FG0_ICSSM0_CLKSE L[18:16]=2 | None          |
| ICSSM0            | IEP_CLK              | MCU_EXT_REFCLK0          | MAIN_CTRL_MMR_C FG0_ICSSM0_CLKSE L[18:16]=4 | None          |
| ICSSM0            | IEP_CLK              | EXT_REFCLK1              | MAIN_CTRL_MMR_C FG0_ICSSM0_CLKSE L[18:16]=5 | None          |
| ICSSM0            | IEP_CLK              | MCU_SYSCLK0              | MAIN_CTRL_MMR_C FG0_ICSSM0_CLKSE L[18:16]=6 | None          |
| ICSSM0            | IEP_CLK              | MAIN_SYSCLK0             | MAIN_CTRL_MMR_C FG0_ICSSM0_CLKSE L[18:16]=7 | None          |
| ICSSM0            | UCLK_CLK             | MAIN_PLL1_HSDIV0_ CLKOUT |                                             | None          |
| ICSSM0            | VCLK_CLK             | MAIN_SYSCLK0/2           |                                             | None          |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-81. Reset Integration for ICSSM

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| ICSSM0            | PSC0     | ICSSM0 reset  |

## Table 4-82. Hardware Requests for ICSSM

| Module Instance   | Module Interrupt Signal         | Destination Interrupt Input   | Destination             | Description              | Type   |
|-------------------|---------------------------------|-------------------------------|-------------------------|--------------------------|--------|
| ICSSM0            | ICSSM0_iso_reset_pr otcol_ack_0 | MCU_M4FSS0_CORE 0_nvic_53     | MCU_M4FSS0_CORE 0       | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_iso_reset_pr otcol_ack_0 | GICSS0_spi_167                | GICSS0                  | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_iso_reset_pr otcol_ack_0 | WKUP_R5FSS0_COR E0_intr_170   | WKUP_R5FSS0_COR E0      | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_ecc_ded _err_pend_0  | ESM0_esm_lvl_event _76        | ESM0                    | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_ecc_sec _err_pend_0  | ESM0_esm_lvl_event _13        | ESM0                    | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_edc0_sy nc0_out_0    | TIMESYNC_EVENT_ ROUTER0_in_10 | TIMESYNC_EVENT_ ROUTER0 | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_edc0_sy nc1_out_0    | TIMESYNC_EVENT_ ROUTER0_in_9  | TIMESYNC_EVENT_ ROUTER0 | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_edio0_w d_triig_0    | ESM0_esm_lvl_event _68        | ESM0                    | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_0    | GICSS0_spi_120                | GICSS0                  | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_0    | WKUP_R5FSS0_COR E0_intr_120   | WKUP_R5FSS0_COR E0      | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_1    | GICSS0_spi_121                | GICSS0                  | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_1    | WKUP_R5FSS0_COR E0_intr_121   | WKUP_R5FSS0_COR E0      | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_2    | GICSS0_spi_122                | GICSS0                  | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_2    | WKUP_R5FSS0_COR E0_intr_122   | WKUP_R5FSS0_COR E0      | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_3    | GICSS0_spi_123                | GICSS0                  | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_3    | WKUP_R5FSS0_COR E0_intr_123   | WKUP_R5FSS0_COR E0      | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_4    | GICSS0_spi_124                | GICSS0                  | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_4    | WKUP_R5FSS0_COR E0_intr_124   | WKUP_R5FSS0_COR E0      | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_5    | GICSS0_spi_125                | GICSS0                  | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_5    | WKUP_R5FSS0_COR E0_intr_125   | WKUP_R5FSS0_COR E0      | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_6    | EPWM0_epwm_synci n_0          | EPWM0                   | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_6    | MCU_M4FSS0_CORE 0_nvic_51     | MCU_M4FSS0_CORE 0       | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_6    | GICSS0_spi_126                | GICSS0                  | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_6    | WKUP_R5FSS0_COR E0_intr_126   | WKUP_R5FSS0_COR E0      | ICSSM0 interrupt request | level  |

## Table 4-82. Hardware Requests for ICSSM (continued)

<!-- image -->

| Module Instance   | Module Interrupt Signal          | Destination Interrupt Input   | Destination           | Description              | Type   |
|-------------------|----------------------------------|-------------------------------|-----------------------|--------------------------|--------|
| ICSSM0            | ICSSM0_pr1_host_intr _pend_7     | MCU_M4FSS0_CORE 0_nvic_52     | MCU_M4FSS0_CORE 0     | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_7     | GICSS0_spi_127                | GICSS0                | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _pend_7     | WKUP_R5FSS0_COR E0_intr_127   | WKUP_R5FSS0_COR E0    | ICSSM0 interrupt request | level  |
| ICSSM0            | ICSSM0_pr1_host_intr _req_0      | CMP_EVENT_INTRO UTER0_in_0    | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_host_intr _req_1      | CMP_EVENT_INTRO UTER0_in_1    | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_host_intr _req_2      | CMP_EVENT_INTRO UTER0_in_2    | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_host_intr _req_3      | CMP_EVENT_INTRO UTER0_in_3    | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_host_intr _req_4      | CMP_EVENT_INTRO UTER0_in_4    | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_host_intr _req_5      | CMP_EVENT_INTRO UTER0_in_5    | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_host_intr _req_6      | CMP_EVENT_INTRO UTER0_in_6    | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_host_intr _req_7      | CMP_EVENT_INTRO UTER0_in_7    | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_0  | CMP_EVENT_INTRO UTER0_in_8    | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_1  | CMP_EVENT_INTRO UTER0_in_9    | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_2  | CMP_EVENT_INTRO UTER0_in_10   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_3  | CMP_EVENT_INTRO UTER0_in_11   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_4  | CMP_EVENT_INTRO UTER0_in_12   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_5  | CMP_EVENT_INTRO UTER0_in_13   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_6  | CMP_EVENT_INTRO UTER0_in_14   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_7  | CMP_EVENT_INTRO UTER0_in_15   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_8  | CMP_EVENT_INTRO UTER0_in_16   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_9  | CMP_EVENT_INTRO UTER0_in_17   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_10 | CMP_EVENT_INTRO UTER0_in_18   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_11 | CMP_EVENT_INTRO UTER0_in_19   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_12 | CMP_EVENT_INTRO UTER0_in_20   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_13 | CMP_EVENT_INTRO UTER0_in_21   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_14 | CMP_EVENT_INTRO UTER0_in_22   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-82. Hardware Requests for ICSSM (continued)

| Module Instance   | Module Interrupt Signal          | Destination Interrupt Input   | Destination           | Description              | Type   |
|-------------------|----------------------------------|-------------------------------|-----------------------|--------------------------|--------|
| ICSSM0            | ICSSM0_pr1_iep0_cm p_intr_req_15 | CMP_EVENT_INTRO UTER0_in_23   | CMP_EVENT_INTRO UTER0 | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_rx_sof_i ntr_req_0    | GICSS0_spi_244                | GICSS0                | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_rx_sof_i ntr_req_0    | WKUP_R5FSS0_COR E0_intr_244   | WKUP_R5FSS0_COR E0    | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_rx_sof_i ntr_req_1    | GICSS0_spi_245                | GICSS0                | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_rx_sof_i ntr_req_1    | WKUP_R5FSS0_COR E0_intr_245   | WKUP_R5FSS0_COR E0    | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_tx_sof_i ntr_req_0    | GICSS0_spi_246                | GICSS0                | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_tx_sof_i ntr_req_0    | WKUP_R5FSS0_COR E0_intr_246   | WKUP_R5FSS0_COR E0    | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_tx_sof_i ntr_req_1    | GICSS0_spi_247                | GICSS0                | ICSSM0 interrupt request | pulse  |
| ICSSM0            | ICSSM0_pr1_tx_sof_i ntr_req_1    | WKUP_R5FSS0_COR E0_intr_247   | WKUP_R5FSS0_COR E0    | ICSSM0 interrupt request | pulse  |

## 4.3.4.3 PRUSS CORE Clock Generation

Figure 4-1. PRUSS Integration

<!-- image -->

## 4.3.5 Graphics Processing Unit (GPU)

This section contains the integration details for the GPU module on this device. For Further information, see the Graphics Processing Unit (GPU) section of the Peripherals chapter

## 4.3.5.1 GPU Unsupported Features

The following features are not supported on this family of devices:

- There are no unsupported features

## 4.3.5.2 GPU Integration

Table 4-83. Integration Atributes for GPU

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| GPU0              | PSC0                     | PD_GPU         | LPSC_GPU        |      49 | OFF       | YES             | LPSC_main_IP   |

## Table 4-84. Clock Integration for GPU

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register   | Description   |
|-------------------|----------------------|--------------------------|---------------------------|---------------|
| GPU0              | GPU_CLK              | MAIN_PLL2_HSDIV4_ CLKOUT |                           |               |

## Table 4-85. Reset Integration for GPU

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| GPU0              | PSC0     | GPU0 reset    |

## Table 4-86. Hardware Requests for GPU

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination   | Description            | Type   |
|-------------------|---------------------------|-------------------------------|---------------|------------------------|--------|
| GPU0              | GPU0_gpu_os_irq_0         | GICSS0_spi_118                | GICSS0        | GPU0 interrupt request | level  |
| GPU0              | GPU0_gpu_os_irq_1         | GICSS0_spi_119                | GICSS0        | GPU0 interrupt request | level  |

## 4.3.5.3 gpu\_rs\_bw\_limiter Integration

## Table 4-87. Clock Integration for gpu\_rs\_bw\_limiter

| Module Instance     | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|---------------------|----------------------|----------------|---------------------------|---------------|
| GPU_RS_BW_LIMITE R2 | CLK_CLK              | MAIN_SYSCLK0/2 |                           |               |

## 4.3.5.4 gpu\_ws\_bw\_limiter Integration

## Table 4-88. Clock Integration for gpu\_ws\_bw\_limiter

| Module Instance     | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|---------------------|----------------------|----------------|---------------------------|---------------|
| GPU_WS_BW_LIMITE R3 | CLK_CLK              | MAIN_SYSCLK0/2 |                           |               |

<!-- image -->