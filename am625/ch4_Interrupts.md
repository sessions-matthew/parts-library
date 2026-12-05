## 4.6 Interrupts

## 4.6.1 Generic Interrupt Controller Subsystem (GICSS)

This section contains the integration details for the GICSS modules on this device. For Further information, see the GICSS section of the Interrupts chapter

## 4.6.1.1 GICSS Unsupported Features

The following features are not supported on this family of devices:

- GICv2 backwards compatibility
- AWID-based LPI mapping

## 4.6.1.2 gicss Integration

## Table 4-105. GICSS Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| GICSS0     | ✓      |       |        |

## Table 4-106. Integration Attributes for gicss

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| GICSS0            | PSC0                     | GP_Core_CTL    | LPSC_GIC        |      36 | ON        | YES             | LPSC_main_IP   |

## Table 4-107. Clock Integration for gicss

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description                    |
|-------------------|----------------------|----------------|---------------------------|--------------------------------|
| GICSS0            | FICLK                | MAIN_SYSCLK0/2 |                           | functional and interface clock |

## Table 4-108. Reset Integration for gicss

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| GICSS0            | PSC0     | GICSS0 reset  |

## Table 4-109. Hardware Requests for gicss

| Module Instance   | Module Interrupt Signal         | Destination Interrupt Input   | Destination        | Description              | Type   |
|-------------------|---------------------------------|-------------------------------|--------------------|--------------------------|--------|
| GICSS0            | GICSS0_axim_err_0               | ESM0_esm_pls_event 0_166      | ESM0               | GICSS0 interrupt request | pulse  |
| GICSS0            | GICSS0_axim_err_0               | ESM0_esm_pls_event 1_166      | ESM0               | GICSS0 interrupt request | pulse  |
| GICSS0            | GICSS0_axim_err_0               | ESM0_esm_pls_event 2_166      | ESM0               | GICSS0 interrupt request | pulse  |
| GICSS0            | GICSS0_ecc_aggr_co rr_level_0   | ESM0_esm_lvl_event _12        | ESM0               | GICSS0 interrupt request | level  |
| GICSS0            | GICSS0_ecc_aggr_un corr_level_0 | ESM0_esm_lvl_event _75        | ESM0               | GICSS0 interrupt request | level  |
| GICSS0            | GICSS0_ecc_fatal_0              | ESM0_esm_pls_event 0_167      | ESM0               | GICSS0 interrupt request | pulse  |
| GICSS0            | GICSS0_ecc_fatal_0              | ESM0_esm_pls_event 1_167      | ESM0               | GICSS0 interrupt request | pulse  |
| GICSS0            | GICSS0_ecc_fatal_0              | ESM0_esm_pls_event 2_167      | ESM0               | GICSS0 interrupt request | pulse  |
| GICSS0            | GICSS0_gic_pwr0_wa ke_request_0 | WKUP_R5FSS0_COR E0_intr_154   | WKUP_R5FSS0_COR E0 | GICSS0 interrupt request | level  |
| GICSS0            | GICSS0_gic_pwr0_wa ke_request_1 | WKUP_R5FSS0_COR E0_intr_155   | WKUP_R5FSS0_COR E0 | GICSS0 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-109. Hardware Requests for gicss (continued)

| Module Instance   | Module Interrupt Signal         | Destination Interrupt Input   | Destination        | Description              | Type   |
|-------------------|---------------------------------|-------------------------------|--------------------|--------------------------|--------|
| GICSS0            | GICSS0_gic_pwr0_wa ke_request_2 | WKUP_R5FSS0_COR E0_intr_156   | WKUP_R5FSS0_COR E0 | GICSS0 interrupt request | level  |
| GICSS0            | GICSS0_gic_pwr0_wa ke_request_3 | WKUP_R5FSS0_COR E0_intr_157   | WKUP_R5FSS0_COR E0 | GICSS0 interrupt request | level  |

## 4.6.2 GPIOMUX\_INTROUTER

This section contains the integration details for the GPIOMUX\_INTROUTER modules on this device. For Further information, see the GPIOMUX\_INTROUTER section of the Interrupts chapter

## 4.6.2.1 main\_gpiomux\_introuter Integration

## Table 4-110. MAIN\_GPIOMUX\_INTROUTER Module Allocations

| Instance                | MAIN   | MCU   | WKUP   |
|-------------------------|--------|-------|--------|
| MAIN_GPIOMUX_INTROUTER0 | ✓      |       |        |

## Table 4-111. Integration Attributes for main\_gpiomux\_introuter

| Module Instance          | Power Sleep Controller   | Power Domain   | Module Domain       |   Index | Default   | Controlla ble   | Dependencies   |
|--------------------------|--------------------------|----------------|---------------------|---------|-----------|-----------------|----------------|
| MAIN_GPIOMUX_IN TROUTER0 | PSC0                     | GP_Core_CTL    | LPSC_main_alwayso n |       0 | ON        | NO              |                |

## Table 4-112. Clock Integration for main\_gpiomux\_introuter

| Module Instance          | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|--------------------------|----------------------|----------------|---------------------------|---------------|
| MAIN_GPIOMUX_INT ROUTER0 | INTR_CLK             | MAIN_SYSCLK0/4 |                           | None          |

## Table 4-113. Reset Integration for main\_gpiomux\_introuter

| Module Instance         | Source   | Description                   |
|-------------------------|----------|-------------------------------|
| MAIN_GPIOMUX_INTROUTER0 | PSC0     | MAIN_GPIOMUX_INTROUTER0 reset |

## Table 4-114. Hardware Requests for main\_gpiomux\_introuter

| Module Instance          | Module Interrupt Signal         | Destination Interrupt Input   | Destination        | Description                                | Type   |
|--------------------------|---------------------------------|-------------------------------|--------------------|--------------------------------------------|--------|
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_0 | GICSS0_spi_32                 | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_0 | WKUP_R5FSS0_COR E0_intr_32    | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_1 | GICSS0_spi_33                 | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_1 | WKUP_R5FSS0_COR E0_intr_33    | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_2 | GICSS0_spi_34                 | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_2 | WKUP_R5FSS0_COR E0_intr_34    | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_3 | GICSS0_spi_35                 | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_3 | WKUP_R5FSS0_COR E0_intr_35    | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_4 | GICSS0_spi_36                 | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |

<!-- image -->

## Table 4-114. Hardware Requests for main\_gpiomux\_introuter (continued)

| Module Instance          | Module Interrupt Signal          | Destination Interrupt Input     | Destination        | Description                                | Type   |
|--------------------------|----------------------------------|---------------------------------|--------------------|--------------------------------------------|--------|
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_4  | WKUP_R5FSS0_COR E0_intr_36      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_5  | GICSS0_spi_37                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_5  | WKUP_R5FSS0_COR E0_intr_37      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_6  | GICSS0_spi_38                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_6  | WKUP_R5FSS0_COR E0_intr_38      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_7  | GICSS0_spi_39                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_7  | WKUP_R5FSS0_COR E0_intr_39      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_8  | GICSS0_spi_40                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_8  | WKUP_R5FSS0_COR E0_intr_40      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_9  | GICSS0_spi_41                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_9  | WKUP_R5FSS0_COR E0_intr_41      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_10 | GICSS0_spi_42                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_10 | WKUP_R5FSS0_COR E0_intr_42      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_11 | GICSS0_spi_43                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_11 | WKUP_R5FSS0_COR E0_intr_43      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_12 | GICSS0_spi_44                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_12 | WKUP_R5FSS0_COR E0_intr_44      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_13 | GICSS0_spi_45                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_13 | WKUP_R5FSS0_COR E0_intr_45      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_14 | GICSS0_spi_46                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_14 | WKUP_R5FSS0_COR E0_intr_46      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_15 | GICSS0_spi_47                   | GICSS0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_15 | WKUP_R5FSS0_COR E0_intr_47      | WKUP_R5FSS0_COR E0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_16 | ICSSM0_pr1_iep0_ca p_intr_req_0 | ICSSM0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_17 | ICSSM0_pr1_iep0_ca p_intr_req_1 | ICSSM0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_18 | ICSSM0_pr1_iep0_ca p_intr_req_2 | ICSSM0             | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance          | Module Interrupt Signal          | Destination Interrupt Input             | Destination       | Description                                | Type   |
|--------------------------|----------------------------------|-----------------------------------------|-------------------|--------------------------------------------|--------|
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_19 | ICSSM0_pr1_iep0_ca p_intr_req_3         | ICSSM0            | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_20 | ICSSM0_pr1_iep0_ca p_intr_req_4         | ICSSM0            | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_21 | ICSSM0_pr1_iep0_ca p_intr_req_5         | ICSSM0            | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_22 | DMASS0_INTAGGR_ 0_intaggr_levi_pend_2 4 | DMASS0_INTAGGR_ 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_23 | DMASS0_INTAGGR_ 0_intaggr_levi_pend_2 5 | DMASS0_INTAGGR_ 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_24 | DMASS0_INTAGGR_ 0_intaggr_levi_pend_1 6 | DMASS0_INTAGGR_ 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_25 | DMASS0_INTAGGR_ 0_intaggr_levi_pend_1 7 | DMASS0_INTAGGR_ 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_26 | DMASS0_INTAGGR_ 0_intaggr_levi_pend_1 8 | DMASS0_INTAGGR_ 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_27 | DMASS0_INTAGGR_ 0_intaggr_levi_pend_1 9 | DMASS0_INTAGGR_ 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_28 | DMASS0_INTAGGR_ 0_intaggr_levi_pend_2 0 | DMASS0_INTAGGR_ 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_29 | DMASS0_INTAGGR_ 0_intaggr_levi_pend_2 1 | DMASS0_INTAGGR_ 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_30 | DMASS0_INTAGGR_ 0_intaggr_levi_pend_2 2 | DMASS0_INTAGGR_ 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_31 | DMASS0_INTAGGR_ 0_intaggr_levi_pend_2 3 | DMASS0_INTAGGR_ 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_32 | ICSSM0_pr1_slv_intr_ 18                 | ICSSM0            | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_33 | ICSSM0_pr1_slv_intr_ 25                 | ICSSM0            | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_34 | MCU_M4FSS0_CORE 0_nvic_15               | MCU_M4FSS0_CORE 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |
| MAIN_GPIOMUX_INT ROUTER0 | MAIN_GPIOMUX_INT ROUTER0_outp_35 | MCU_M4FSS0_CORE 0_nvic_16               | MCU_M4FSS0_CORE 0 | MAIN_GPIOMUX_INTROUT ER0 interrupt request | pulse  |

## Table 4-114. Hardware Requests for main\_gpiomux\_introuter (continued)