<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.8 Audio

## 4.8.1 Multichannel Audio Serial Port (MCASP)

This section contains the integration details for the McASP module on this device. For Further information, see the Multichannel Audio Serial Port (MCASP) section of the Peripherals chapter

## 4.8.1.1 MCASP Unsupported Features

The following features are not supported on this family of devices:

- Muting output (AMUTE)
- Muting input (AMUTEIN)
- Instances may not support all pin options. See device specific datasheet for details on which McASP instance support which pins

## 4.8.1.2 MCASP Integration

## Table 4-137. MCASP Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| MCASP0     | ✓      |       |        |
| MCASP1     | ✓      |       |        |
| MCASP2     | ✓      |       |        |

Table 4-138. Integration Attributes for MCASP

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain      |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|--------------------|---------|-----------|-----------------|----------------|
| MCASP0            | PSC0                     | GP_Core_CTL    | LPSC_main_mcasp_ 0 |      17 | OFF       | YES             | LPSC_main_IP   |
| MCASP1            | PSC0                     | GP_Core_CTL    | LPSC_main_mcasp_ 1 |      18 | OFF       | YES             | LPSC_main_IP   |
| MCASP2            | PSC0                     | GP_Core_CTL    | LPSC_main_mcasp_ 2 |      19 | OFF       | YES             | LPSC_main_IP   |

## Table 4-139. Clock Integration for MCASP

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                     | Description                                                      |
|-------------------|----------------------|--------------------------|---------------------------------------------|------------------------------------------------------------------|
| MCASP0            | AUX_CLK              | MAIN_PLL2_HSDIV8_ CLKOUT | MAIN_CTRL_MMR_C FG0_MCASP0_CLKS EL[0:0]=0   | auxillary clock input. audio clocks are derived from this clock. |
| MCASP0            | AUX_CLK              | MAIN_PLL1_HSDIV6_ CLKOUT | MAIN_CTRL_MMR_C FG0_MCASP0_CLKS EL[0:0]=1   | auxillary clock input. audio clocks are derived from this clock. |
| MCASP0            | ACLKR_I              | MCASP0_ACLKR (PIN)       |                                             | receive audio data clock                                         |
| MCASP0            | ACLKX_I              | MCASP0_ACLKX (PIN)       |                                             | transmit audio data clock                                        |
| MCASP0            | AHCLKR_I             | EXT_REFCLK1              | MAIN_CTRL_MMR_C FG0_MCASP0_AHCL KSEL[1:0]=0 | receive audio high frequency clock                               |
| MCASP0            | AHCLKR_I             | CLK_12M_RC               | MAIN_CTRL_MMR_C FG0_MCASP0_AHCL KSEL[1:0]=1 | receive audio high frequency clock                               |
| MCASP0            | AHCLKR_I             | HFOSC0 (INSTANCE)        | MAIN_CTRL_MMR_C FG0_MCASP0_AHCL KSEL[1:0]=1 | receive audio high frequency clock                               |
| MCASP0            | AHCLKR_I             | AUDIO_EXT_REFCLK 0 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP0_AHCL KSEL[1:0]=2 | receive audio high frequency clock                               |

## Table 4-139. Clock Integration for MCASP (continued)

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                     | Description                                                      |
|-------------------|----------------------|--------------------------|---------------------------------------------|------------------------------------------------------------------|
| MCASP0            | AHCLKR_I             | AUDIO_EXT_REFCLK 1 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP0_AHCL KSEL[1:0]=3 | receive audio high frequency clock                               |
| MCASP0            | AHCLKX_I             | EXT_REFCLK1              | MAIN_CTRL_MMR_C FG0_MCASP0_AHCL KSEL[9:8]=0 | transmit audio high frequency clock                              |
| MCASP0            | AHCLKX_I             | CLK_12M_RC               | MAIN_CTRL_MMR_C FG0_MCASP0_AHCL KSEL[9:8]=1 | transmit audio high frequency clock                              |
| MCASP0            | AHCLKX_I             | HFOSC0 (INSTANCE)        | MAIN_CTRL_MMR_C FG0_MCASP0_AHCL KSEL[9:8]=1 | transmit audio high frequency clock                              |
| MCASP0            | AHCLKX_I             | AUDIO_EXT_REFCLK 0 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP0_AHCL KSEL[9:8]=2 | transmit audio high frequency clock                              |
| MCASP0            | AHCLKX_I             | AUDIO_EXT_REFCLK 1 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP0_AHCL KSEL[9:8]=3 | transmit audio high frequency clock                              |
| MCASP0            | FICLK                | MAIN_SYSCLK0/2           |                                             | functional and interface clock                                   |
| MCASP1            | AUX_CLK              | MAIN_PLL2_HSDIV8_ CLKOUT | MAIN_CTRL_MMR_C FG0_MCASP1_CLKS EL[0:0]=0   | auxillary clock input. audio clocks are derived from this clock. |
| MCASP1            | AUX_CLK              | MAIN_PLL1_HSDIV6_ CLKOUT | MAIN_CTRL_MMR_C FG0_MCASP1_CLKS EL[0:0]=1   | auxillary clock input. audio clocks are derived from this clock. |
| MCASP1            | ACLKR_I              | MCASP1_ACLKR (PIN)       |                                             | receive audio data clock                                         |
| MCASP1            | ACLKX_I              | MCASP1_ACLKX (PIN)       |                                             | transmit audio data clock                                        |
| MCASP1            | AHCLKR_I             | EXT_REFCLK1              | MAIN_CTRL_MMR_C FG0_MCASP1_AHCL KSEL[1:0]=0 | receive audio high frequency clock                               |
| MCASP1            | AHCLKR_I             | CLK_12M_RC               | MAIN_CTRL_MMR_C FG0_MCASP1_AHCL KSEL[1:0]=1 | receive audio high frequency clock                               |
| MCASP1            | AHCLKR_I             | HFOSC0 (INSTANCE)        | MAIN_CTRL_MMR_C FG0_MCASP1_AHCL KSEL[1:0]=1 | receive audio high frequency clock                               |
| MCASP1            | AHCLKR_I             | AUDIO_EXT_REFCLK 0 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP1_AHCL KSEL[1:0]=2 | receive audio high frequency clock                               |
| MCASP1            | AHCLKR_I             | AUDIO_EXT_REFCLK 1 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP1_AHCL KSEL[1:0]=3 | receive audio high frequency clock                               |
| MCASP1            | AHCLKX_I             | EXT_REFCLK1              | MAIN_CTRL_MMR_C FG0_MCASP1_AHCL KSEL[9:8]=0 | transmit audio high frequency clock                              |
| MCASP1            | AHCLKX_I             | CLK_12M_RC               | MAIN_CTRL_MMR_C FG0_MCASP1_AHCL KSEL[9:8]=1 | transmit audio high frequency clock                              |
| MCASP1            | AHCLKX_I             | HFOSC0 (INSTANCE)        | MAIN_CTRL_MMR_C FG0_MCASP1_AHCL KSEL[9:8]=1 | transmit audio high frequency clock                              |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-139. Clock Integration for MCASP (continued)

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                     | Description                                                      |
|-------------------|----------------------|--------------------------|---------------------------------------------|------------------------------------------------------------------|
| MCASP1            | AHCLKX_I             | AUDIO_EXT_REFCLK 0 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP1_AHCL KSEL[9:8]=2 | transmit audio high frequency clock                              |
| MCASP1            | AHCLKX_I             | AUDIO_EXT_REFCLK 1 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP1_AHCL KSEL[9:8]=3 | transmit audio high frequency clock                              |
| MCASP1            | FICLK                | MAIN_SYSCLK0/2           |                                             | functional and interface clock                                   |
| MCASP2            | AUX_CLK              | MAIN_PLL2_HSDIV8_ CLKOUT | MAIN_CTRL_MMR_C FG0_MCASP2_CLKS EL[0:0]=0   | auxillary clock input. audio clocks are derived from this clock. |
| MCASP2            | AUX_CLK              | MAIN_PLL1_HSDIV6_ CLKOUT | MAIN_CTRL_MMR_C FG0_MCASP2_CLKS EL[0:0]=1   | auxillary clock input. audio clocks are derived from this clock. |
| MCASP2            | ACLKR_I              | MCASP2_ACLKR (PIN)       |                                             | receive audio data clock                                         |
| MCASP2            | ACLKX_I              | MCASP2_ACLKX (PIN)       |                                             | transmit audio data clock                                        |
| MCASP2            | AHCLKR_I             | EXT_REFCLK1              | MAIN_CTRL_MMR_C FG0_MCASP2_AHCL KSEL[1:0]=0 | receive audio high frequency clock                               |
| MCASP2            | AHCLKR_I             | CLK_12M_RC               | MAIN_CTRL_MMR_C FG0_MCASP2_AHCL KSEL[1:0]=1 | receive audio high frequency clock                               |
| MCASP2            | AHCLKR_I             | HFOSC0 (INSTANCE)        | MAIN_CTRL_MMR_C FG0_MCASP2_AHCL KSEL[1:0]=1 | receive audio high frequency clock                               |
| MCASP2            | AHCLKR_I             | AUDIO_EXT_REFCLK 0 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP2_AHCL KSEL[1:0]=2 | receive audio high frequency clock                               |
| MCASP2            | AHCLKR_I             | AUDIO_EXT_REFCLK 1 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP2_AHCL KSEL[1:0]=3 | receive audio high frequency clock                               |
| MCASP2            | AHCLKX_I             | EXT_REFCLK1              | MAIN_CTRL_MMR_C FG0_MCASP2_AHCL KSEL[9:8]=0 | transmit audio high frequency clock                              |
| MCASP2            | AHCLKX_I             | CLK_12M_RC               | MAIN_CTRL_MMR_C FG0_MCASP2_AHCL KSEL[9:8]=1 | transmit audio high frequency clock                              |
| MCASP2            | AHCLKX_I             | HFOSC0 (INSTANCE)        | MAIN_CTRL_MMR_C FG0_MCASP2_AHCL KSEL[9:8]=1 | transmit audio high frequency clock                              |
| MCASP2            | AHCLKX_I             | AUDIO_EXT_REFCLK 0 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP2_AHCL KSEL[9:8]=2 | transmit audio high frequency clock                              |
| MCASP2            | AHCLKX_I             | AUDIO_EXT_REFCLK 1 (PIN) | MAIN_CTRL_MMR_C FG0_MCASP2_AHCL KSEL[9:8]=3 | transmit audio high frequency clock                              |
| MCASP2            | FICLK                | MAIN_SYSCLK0/2           |                                             | functional and interface clock                                   |

## Table 4-140. Reset Integration for MCASP

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| MCASP0            | PSC0     | MCASP0 reset  |
| MCASP1            | PSC0     | MCASP1 reset  |

## Table 4-140. Reset Integration for MCASP (continued)

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| MCASP2            | PSC0     | MCASP2 reset  |

## Table 4-141. Hardware Requests for MCASP

| Module Instance   | Module Interrupt Signal      | Destination Interrupt Input   | Destination   | Description              | Type   |
|-------------------|------------------------------|-------------------------------|---------------|--------------------------|--------|
| MCASP0            | MCASP0_rec_dma_ev ent_req_0  | PDMA2_mcasp_main _0_rx_0      | PDMA2         | MCASP0 interrupt request | pulse  |
| MCASP0            | MCASP0_rec_intr_pe nd_0      | GICSS0_spi_267                | GICSS0        | MCASP0 interrupt request | level  |
| MCASP0            | MCASP0_rec_intr_pe nd_0      | ICSSM0_pr1_slv_intr_ 22       | ICSSM0        | MCASP0 interrupt request | level  |
| MCASP0            | MCASP0_xmit_dma_e vent_req_0 | PDMA2_mcasp_main _0_tx_0      | PDMA2         | MCASP0 interrupt request | pulse  |
| MCASP0            | MCASP0_xmit_intr_pe nd_0     | GICSS0_spi_268                | GICSS0        | MCASP0 interrupt request | level  |
| MCASP0            | MCASP0_xmit_intr_pe nd_0     | ICSSM0_pr1_slv_intr_ 23       | ICSSM0        | MCASP0 interrupt request | level  |
| MCASP1            | MCASP1_rec_dma_ev ent_req_0  | PDMA2_mcasp_main _1_rx_0      | PDMA2         | MCASP1 interrupt request | pulse  |
| MCASP1            | MCASP1_rec_intr_pe nd_0      | GICSS0_spi_269                | GICSS0        | MCASP1 interrupt request | level  |
| MCASP1            | MCASP1_rec_intr_pe nd_0      | ICSSM0_pr1_slv_intr_ 2        | ICSSM0        | MCASP1 interrupt request | level  |
| MCASP1            | MCASP1_xmit_dma_e vent_req_0 | PDMA2_mcasp_main _1_tx_0      | PDMA2         | MCASP1 interrupt request | pulse  |
| MCASP1            | MCASP1_xmit_intr_pe nd_0     | GICSS0_spi_270                | GICSS0        | MCASP1 interrupt request | level  |
| MCASP1            | MCASP1_xmit_intr_pe nd_0     | ICSSM0_pr1_slv_intr_ 1        | ICSSM0        | MCASP1 interrupt request | level  |
| MCASP2            | MCASP2_rec_dma_ev ent_req_0  | PDMA2_mcasp_main _2_rx_0      | PDMA2         | MCASP2 interrupt request | pulse  |
| MCASP2            | MCASP2_rec_intr_pe nd_0      | GICSS0_spi_271                | GICSS0        | MCASP2 interrupt request | level  |
| MCASP2            | MCASP2_rec_intr_pe nd_0      | ICSSM0_pr1_slv_intr_ 28       | ICSSM0        | MCASP2 interrupt request | level  |
| MCASP2            | MCASP2_xmit_dma_e vent_req_0 | PDMA2_mcasp_main _2_tx_0      | PDMA2         | MCASP2 interrupt request | pulse  |
| MCASP2            | MCASP2_xmit_intr_pe nd_0     | GICSS0_spi_272                | GICSS0        | MCASP2 interrupt request | level  |
| MCASP2            | MCASP2_xmit_intr_pe nd_0     | ICSSM0_pr1_slv_intr_ 27       | ICSSM0        | MCASP2 interrupt request | level  |

<!-- image -->