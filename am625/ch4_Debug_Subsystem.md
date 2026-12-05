<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-330. Hardware Requests for DSS (continued)

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination        | Description            | Type   |
|-------------------|---------------------------|-------------------------------|--------------------|------------------------|--------|
| DSS0              | DSS0_dispc_intr_req_ 0_0  | WKUP_R5FSS0_COR E0_intr_24    | WKUP_R5FSS0_COR E0 | DSS0 interrupt request | level  |
| DSS0              | DSS0_dispc_intr_req_ 1_0  | MCU_M4FSS0_CORE 0_nvic_41     | MCU_M4FSS0_CORE 0  | DSS0 interrupt request | level  |
| DSS0              | DSS0_dispc_intr_req_ 1_0  | GICSS0_spi_117                | GICSS0             | DSS0 interrupt request | level  |
| DSS0              | DSS0_dispc_intr_req_ 1_0  | WKUP_R5FSS0_COR E0_intr_25    | WKUP_R5FSS0_COR E0 | DSS0 interrupt request | level  |

## 4.16.3 OLDI\_TX Integration Features

Single Link Mode - 1920x1440@60fps with a 200MHz pixel clock

- 1x OLDI\_TX - Duplicate Display

Dual Link Mode - 3840x1080@60fps with a 300MHz pixel clock

- 1x OLDI\_TX - Single, higher resolution image using both OLDI\_TX together

## 4.16.4 dphy\_rx Integration

Table 4-331. DPHY\_RX Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| DPHY_RX0   | ✓      |       |        |

## Table 4-332. Integration Attributes for dphy\_rx

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| DPHY_RX0          | PSC0                     | GP_Core_CTL    | LPSC_DPHY_0     |      26 | OFF       | YES             | LPSC_main_IP   |

## Table 4-333. Clock Integration for dphy\_rx

| Module Instance   | Module Clock Input   | Source Clock      | Source Control Register   | Description                                                    |
|-------------------|----------------------|-------------------|---------------------------|----------------------------------------------------------------|
| DPHY_RX0          | RXCLKN               | CSI0_RXCLKN (PIN) |                           | clock lane differential pair in                                |
| DPHY_RX0          | RXCLKP               | CSI0_RXCLKP (PIN) |                           | clock lane differential pair in                                |
| DPHY_RX0          | MAIN_CLK             | MAIN_SYSCLK0/4    |                           | clock for lane module state machine and analog reference clock |

## Table 4-334. Reset Integration for dphy\_rx

| Module Instance   | Source   | Description    |
|-------------------|----------|----------------|
| DPHY_RX0          | PSC0     | DPHY_RX0 reset |

## 4.17 Debug Subsystem

## 4.17.1 debugss Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| DEBUGSS0   | ✓      |       |        |

## Table 4-335. DEBUGSS Module Allocations

## Table 4-336. Integration Attributes for debugss

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| DEBUGSS0          | PSC0                     | GP_Core_CTL    | LPSC_debugss    |      33 | ON        | YES             | LPSC_main_IP   |

## Table 4-337. Clock Integration for debugss

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| DEBUGSS0          | CFG_CLK              | MAIN_SYSCLK0/4 |                           | None          |
| DEBUGSS0          | DBG_CLK              | MAIN_SYSCLK0/2 |                           | None          |
| DEBUGSS0          | SYS_CLK              | MAIN_SYSCLK0/2 |                           | None          |

## Table 4-338. Reset Integration for debugss

| Module Instance   | Source   | Description    |
|-------------------|----------|----------------|
| DEBUGSS0          | PSC0     | DEBUGSS0 reset |

## Table 4-339. Hardware Requests for debugss

| Module Instance   | Module Interrupt Signal     | Destination Interrupt Input             | Destination        | Description                | Type   |
|-------------------|-----------------------------|-----------------------------------------|--------------------|----------------------------|--------|
| DEBUGSS0          | DEBUGSS0_aqcmpint r_level_0 | GICSS0_spi_201                          | GICSS0             | DEBUGSS0 interrupt request | level  |
| DEBUGSS0          | DEBUGSS0_aqcmpint r_level_0 | WKUP_R5FSS0_COR E0_intr_201             | WKUP_R5FSS0_COR E0 | DEBUGSS0 interrupt request | level  |
| DEBUGSS0          | DEBUGSS0_ctm_leve l_0       | GICSS0_spi_202                          | GICSS0             | DEBUGSS0 interrupt request | level  |
| DEBUGSS0          | DEBUGSS0_ctm_leve l_0       | WKUP_R5FSS0_COR E0_intr_202             | WKUP_R5FSS0_COR E0 | DEBUGSS0 interrupt request | level  |
| DEBUGSS0          | DEBUGSS0_davdma_ level_0    | DMASS0_INTAGGR_ 0_intaggr_levi_pend_2 7 | DMASS0_INTAGGR_ 0  | DEBUGSS0 interrupt request | level  |
| DEBUGSS0          | DEBUGSS0_davdma_ level_0    | USB0_trace_inep_pkt _buff_avail_0       | USB0               | DEBUGSS0 interrupt request | level  |
| DEBUGSS0          | DEBUGSS0_davdma_ level_0    | USB1_trace_inep_pkt _buff_avail_0       | USB1               | DEBUGSS0 interrupt request | level  |

## 4.17.2 DEBUGSS\_WRAP Integration

## Table 4-340. DEBUGSS\_WRAP Module Allocations

| Instance      | MAIN   | MCU   | WKUP   |
|---------------|--------|-------|--------|
| DEBUGSS_WRAP0 | ✓      |       |        |

## Table 4-341. Clock Integration for DEBUGSS\_WRAP

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| DEBUGSS_WRAP0     | ATB_CLK              | MAIN_SYSCLK0/2 |                           | atb clock     |

## 4.17.3 Debug Suspend Router Connections

Debug Suspend Router Connections are shown in Table 4-342.

## Table 4-342. Debug Suspend Router Connections (Inputs)

| Index   | Connection            |
|---------|-----------------------|
| 0       | COMPUTE_CLUSTER0.CPU0 |
| 1       | COMPUTE_CLUSTER0.CPU1 |
| 2       | COMPUTE_CLUSTER0.CPU2 |
| 3       | COMPUTE_CLUSTER0.CPU3 |
| 4-22    | Reserved              |
| 23      | WKUP_R5FSS0           |
| 24      | MCU_M4FSS0            |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-342. Debug Suspend Router Connections (Inputs) (continued)

| Index   | Connection   |
|---------|--------------|
| 27-31   | Reserved     |