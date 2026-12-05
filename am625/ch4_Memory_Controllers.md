<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.5 Memory Controllers

## 4.5.1 DDR16 Subsystem (DDR16SS)

This section contains the integration details for the 16-bit DDR module on this device. For Further information, see the DDR16 Subsystem (DDR16SS) section of the Processors and Accelerators chapter

## 4.5.1.1 DDR16SS Not Supported Features

The following features are not supported on this family of devices:

- DDR3, DDR3L, DDR3U, and LPDDR4x Devices
- ½ width (8-bit) mode
- DIMMS
- Data bus obfuscation / data encryption
- Automatic periodic scrubbing of SDRAM for ECC
- Address range of greater than 8GBytes for DDR4
- Address range of greater than 4GBytes for LPDDR4
- memory devices with more than 17 row address bits
- LPDDR4 devices with byte mode die configurations
- 1T command timing (only 2T timing is supported)

## 4.5.1.2 ddr16ss Integration

## Table 4-100. DDR16SS Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| DDR16SS0   | ✓      |       |        |

## Table 4-101. Integration Attributes for ddr16ss

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|----------------|
| DDR16SS0          | PSC0                     | GP_Core_CTL    | LPSC_EMIF_local |       9 | OFF       | YES             | LPSC_main_IP   |

## Table 4-102. Clock Integration for ddr16ss

| Module Instance   | Module Clock Input   | Source Clock              | Source Control Register   | Description   |
|-------------------|----------------------|---------------------------|---------------------------|---------------|
| DDR16SS0          | DDRSS_DDR_PLL_C LK   | MAIN_PLL12_HSDIV0 _CLKOUT |                           | None          |
| DDR16SS0          | PLL_CTRL_CLK         | MAIN_SYSCLK0              |                           | None          |

## Table 4-103. Reset Integration for ddr16ss

| Module Instance   | Source   | Description    |
|-------------------|----------|----------------|
| DDR16SS0          | PSC0     | DDR16SS0 reset |

## Table 4-104. Hardware Requests for ddr16ss

| Module Instance   | Module Interrupt Signal                    | Destination Interrupt Input   | Destination        | Description                | Type   |
|-------------------|--------------------------------------------|-------------------------------|--------------------|----------------------------|--------|
| DDR16SS0          | DDR16SS0_ddrss_co ntroller_0               | GICSS0_spi_151                | GICSS0             | DDR16SS0 interrupt request | level  |
| DDR16SS0          | DDR16SS0_ddrss_co ntroller_0               | WKUP_R5FSS0_COR E0_intr_151   | WKUP_R5FSS0_COR E0 | DDR16SS0 interrupt request | level  |
| DDR16SS0          | DDR16SS0_ddrss_dra m_ecc_corr_err_lvl_0    | ESM0_esm_lvl_event _6         | ESM0               | DDR16SS0 interrupt request | level  |
| DDR16SS0          | DDR16SS0_ddrss_dra m_ecc_uncorr_err_lvl_ 0 | ESM0_esm_lvl_event _69        | ESM0               | DDR16SS0 interrupt request | level  |
| DDR16SS0          | DDR16SS0_ddrss_pll _freq_change_req_0      | GICSS0_spi_172                | GICSS0             | DDR16SS0 interrupt request | level  |
| DDR16SS0          | DDR16SS0_ddrss_pll _freq_change_req_0      | WKUP_R5FSS0_COR E0_intr_181   | WKUP_R5FSS0_COR E0 | DDR16SS0 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-104. Hardware Requests for ddr16ss (continued)

| Module Instance   | Module Interrupt Signal             | Destination Interrupt Input   | Destination   | Description                | Type   |
|-------------------|-------------------------------------|-------------------------------|---------------|----------------------------|--------|
| DDR16SS0          | DDR16SS0_ddrss_v2 a_other_err_lvl_0 | ESM0_esm_lvl_event _110       | ESM0          | DDR16SS0 interrupt request | level  |