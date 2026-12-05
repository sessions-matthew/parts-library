## 4.13 Camera Subsystem

## 4.13.1 Camera Serial Interface Receiver (CSI\_RX\_IF)

This section contains the integration details for the CSI\_RX\_IF module on this device. For Further information, see the Camera Serial Interface Receiver (CSI\_RX\_IF) section of the Peripherals chapter

## 4.13.1.1 CSI\_RX\_IF Unsupported Features

The following features are not supported on this family of devices:

- Line Count Error Interrupt (Streams 1-3)
- Frame Mismatch Error Interrupt (Streams 1-3)
- Frame Count Error Interrupt (Streams 1-3)
- FCC Stop Interrupt (Streams 1-3)
- FCC Start Interrupt (Streams 1-3)
- Line/Byte Interrupt (Streams 1-3)
- Timer / Timer Interrupt (Streams 1-3)
- VID32 Streams to VPAC, no VPAC available
- PPI Retransmission, No Transmit interface available

## 4.13.1.2 csi\_rx\_if Integration

Table 4-222. CSI\_RX\_IF Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| csi_rx_if0 | ✓      |       |        |

## Table 4-223. Integration Attributes for csi\_rx\_if

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| csi_rx_if0        | PSC0                     | GP_Core_CTL    | LPSC_CSI_RX_0   |      25 | OFF       | YES             | LPSC_DPHY_0    |

Table 4-224. Clock Integration for csi\_rx\_if

| Module Instance   | Module Clock Input   | Source Clock        | Source Control Register   | Description                                                                                                                                                                                                                                |
|-------------------|----------------------|---------------------|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| csi_rx_if0        | CSI_RX_MAIN_CLK      | MAIN_SYSCLK0        |                           | main_clk clock runs the csi2 core and psil dma.                                                                                                                                                                                            |
| csi_rx_if0        | CSI_RX_BYTE_CLK      | DPHY_RX0 (INSTANCE) |                           | byte_clk is the clock supplied by the dphy_rx pll and is divided down to byte clock. the dphy_rx is designed for max of 10gbps. this translates to a max byte clock of 312.5mhz. the clock is inactive when dphy_rx is not in hs operation |
| csi_rx_if0        | CSI_RX_VBUS_CLK      | MAIN_SYSCLK0/2      |                           | interface configuration clock that runs at half the speed of the main_clk                                                                                                                                                                  |
| csi_rx_if0        | CSI_RX_VP_CLK        | MAIN_SYSCLK0        |                           | video port clock                                                                                                                                                                                                                           |

Table 4-225. Reset Integration for csi\_rx\_if

| Module Instance   | Source   | Description      |
|-------------------|----------|------------------|
| csi_rx_if0        | PSC0     | csi_rx_if0 reset |

## Table 4-226. Hardware Requests for csi\_rx\_if

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination   | Description                  | Type   |
|-------------------|---------------------------|-------------------------------|---------------|------------------------------|--------|
| csi_rx_if0        | csi_rx_if0_corr_level_ 0  | ESM0_esm_lvl_event _66        | ESM0          | csi_rx_if0 interrupt request | level  |
| csi_rx_if0        | csi_rx_if0_csi_err_irq_ 0 | ESM0_esm_lvl_event _0         | ESM0          | csi_rx_if0 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-226. Hardware Requests for csi\_rx\_if (continued)

| Module Instance   | Module Interrupt Signal    | Destination Interrupt Input   | Destination   | Description                  | Type   |
|-------------------|----------------------------|-------------------------------|---------------|------------------------------|--------|
| csi_rx_if0        | csi_rx_if0_csi_err_irq_ 0  | GICSS0_spi_175                | GICSS0        | csi_rx_if0 interrupt request | level  |
| csi_rx_if0        | csi_rx_if0_csi_fatal_0     | ESM0_esm_lvl_event _70        | ESM0          | csi_rx_if0 interrupt request | level  |
| csi_rx_if0        | csi_rx_if0_csi_irq_0       | GICSS0_spi_173                | GICSS0        | csi_rx_if0 interrupt request | level  |
| csi_rx_if0        | csi_rx_if0_csi_level_0     | ESM0_esm_lvl_event _72        | ESM0          | csi_rx_if0 interrupt request | level  |
| csi_rx_if0        | csi_rx_if0_csi_level_0     | GICSS0_spi_174                | GICSS0        | csi_rx_if0 interrupt request | level  |
| csi_rx_if0        | csi_rx_if0_csi_nonfatal _0 | ESM0_esm_lvl_event _71        | ESM0          | csi_rx_if0 interrupt request | level  |
| csi_rx_if0        | csi_rx_if0_uncorr_leve l_0 | ESM0_esm_lvl_event _77        | ESM0          | csi_rx_if0 interrupt request | level  |

## 4.13.2 MIPI D-PHY Receiver (DPHY\_RX)

This section contains the integration details for the DPHY\_RX module on this device. For Further information, see the MIPI D-PHY Receiver (DPHY\_RX) section of the Peripherals chapter

## 4.13.2.1 DPHY4RX Unsupported Features

The following features are not supported on this family of devices:

- Swapping of Clock &amp; Data Lanes

## 4.13.2.2 dphy\_rx Integration

## Table 4-227. DPHY\_RX Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| DPHY_RX0   | ✓      |       |        |

## Table 4-228. Integration Attributes for dphy\_rx

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| DPHY_RX0          | PSC0                     | GP_Core_CTL    | LPSC_DPHY_0     |      26 | OFF       | YES             | LPSC_main_IP   |

## Table 4-229. Clock Integration for dphy\_rx

| Module Instance   | Module Clock Input   | Source Clock      | Source Control Register   | Description                                                    |
|-------------------|----------------------|-------------------|---------------------------|----------------------------------------------------------------|
| DPHY_RX0          | RXCLKN               | CSI0_RXCLKN (PIN) |                           | clock lane differential pair in                                |
| DPHY_RX0          | RXCLKP               | CSI0_RXCLKP (PIN) |                           | clock lane differential pair in                                |
| DPHY_RX0          | MAIN_CLK             | MAIN_SYSCLK0/4    |                           | clock for lane module state machine and analog reference clock |

## Table 4-230. Reset Integration for dphy\_rx

| Module Instance   | Source   | Description    |
|-------------------|----------|----------------|
| DPHY_RX0          | PSC0     | DPHY_RX0 reset |

<!-- image -->