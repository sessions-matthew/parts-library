## 4.16 Display Subsystem (DSS)

This section contains the integration details for the DSS module on this device. For Further information, see the Display Subsystem (DSS) section of the Peripherals chapter

## 4.16.1 DSS\_UL Unsupported Features

The following features are not supported on this family of devices:

- Video output from Port 1 (dpi\_0 interface)
- Fragmented frame buffers
- OLDITX does not support independent displays on each link. Links may be combined to support a single 2K display, or the second link can be used to mirror the first link.
- Write-back pipeline for memory-to-memory composition
- 2-D Tiled buffer access
- On-the-fly rotation
- Compressed data format

## 4.16.2 DSS Integration

## Table 4-326. DSS Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| DSS0       | ✓      |       |        |

## Table 4-327. Integration Attributes for DSS

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| DSS0              | PSC0                     | PD_DSS         | LPSC_DSS        |      51 | OFF       | YES             | LPSC_main_IP   |

## Table 4-328. Clock Integration for DSS

| Module Instance   | Module Clock Input   | Source Clock              | Source Control Register                        | Description                                                                                                                                          |
|-------------------|----------------------|---------------------------|------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| DSS0              | DPI_0_IN_CLK         | MAIN_PLL16_HSDIV0 _CLKOUT |                                                | pixel clock intput to video pipeline                                                                                                                 |
| DSS0              | DPI_0_IN_CLK         | MAIN_PLL16_HSDIV0 _CLKOUT |                                                | pixel clock intput to video pipeline                                                                                                                 |
| DSS0              | DPI_1_IN_CLK         | MAIN_PLL17_HSDIV0 _CLKOUT | MAIN_CTRL_MMR_C FG0_DSS_DISPC0_C LKSEL1[0:0]=0 | pixel clock input to video lite pipeline                                                                                                             |
| DSS0              | DPI_1_IN_CLK         | VOUT0_EXTPCLKIN (PIN)     | MAIN_CTRL_MMR_C FG0_DSS_DISPC0_C LKSEL1[0:0]=1 | pixel clock input to video lite pipeline                                                                                                             |
| DSS0              | DSS_FUNC_CLK         | MAIN_SYSCLK0/2            |                                                | dss main functional clock for the controller and peripheral interface ports to system interconnect, and all of the display controller (dispc) logic. |

## Table 4-329. Reset Integration for DSS

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| DSS0              | PSC0     | DSS0 reset    |

## Table 4-330. Hardware Requests for DSS

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination       | Description            | Type   |
|-------------------|---------------------------|-------------------------------|-------------------|------------------------|--------|
| DSS0              | DSS0_dispc_intr_req_ 0_0  | MCU_M4FSS0_CORE 0_nvic_40     | MCU_M4FSS0_CORE 0 | DSS0 interrupt request | level  |
| DSS0              | DSS0_dispc_intr_req_ 0_0  | GICSS0_spi_116                | GICSS0            | DSS0 interrupt request | level  |

<!-- image -->