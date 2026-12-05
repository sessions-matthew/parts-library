Memory Map www.ti.com

## Chapter 2 Memory Map

<!-- image -->

AM62 SoC level memory map is constructed using 36b physical address and follows the guideline to put peripheral at 64KB aligned boundary. No virtual address is supported on the SoC level. However, A53 core can support virtual address internally. If software utilizes the address more than 36b, only the lower 36b is used for SoC level address decoding and the upper address bits will be ignored by the SoC. Not all the 36b memory regions are implemented by AM62. Any transactions hitting the unimplemented address range will be terminated and routed to null end point to avoid system hang. An interrupt will be asserted and the above transaction will be logged.

All the SoC level peripherals and processors use the common SoC memory except the 32b only processors, such as M4F core and R5 core. For those processors and peripherals which natively only supports 32b physical address, the Region based Address Translation (RAT) module is used to remap the 32b address into the common 36b SoC address map.

AM62 contains three domains: main domain, mcu domain and wkup domain. The following sections shows the detailed memory map in each domain.

| 2.1 Memory Maps ..............................................................................................................................................................33   |    |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----|
| 2.2 SoC Address Aliasing ................................................................................................................................................46        |    |
| 2.3 Processor Memory Map View ....................................................................................................................................46               |    |
| 2.4 Memory Map Summary ..............................................................................................................................................              | 49 |
| 2.5 MMU Optimization Note .............................................................................................................................................            | 67 |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 2.1 Memory Maps

## 2.1.1 MAIN Memory Map

Table 2-1. MAIN Memory Map

| Region Name                                         | Start Address   | End Address   | Size   |
|-----------------------------------------------------|-----------------|---------------|--------|
| PSRAMECC0_RAM                                       | 0x0000000000    | 0x00000003FF  | 1KB    |
| PADCFG_CTRL0_CFG0                                   | 0x00000F0000    | 0x00000F7FFF  | 32KB   |
| CTRL_MMR0_CFG0                                      | 0x0000100000    | 0x000011FFFF  | 128KB  |
| CBASS_DBG0_ERR                                      | 0x0000200000    | 0x00002003FF  | 1KB    |
| CBASS_INFRA1_ERR                                    | 0x0000210000    | 0x00002103FF  | 1KB    |
| CBASS_FW0_ERR                                       | 0x0000220000    | 0x00002203FF  | 1KB    |
| CBASS_IPCSS0_ERR                                    | 0x0000230000    | 0x00002303FF  | 1KB    |
| CBASS_MCASP0_ERR                                    | 0x0000240000    | 0x00002403FF  | 1KB    |
| EFUSE0                                              | 0x0000300000    | 0x00003000FF  | 256B   |
| PBIST1                                              | 0x0000310000    | 0x00003103FF  | 1KB    |
| COMPUTE_CLUSTER0_PBIST                              | 0x0000330000    | 0x00003303FF  | 1KB    |
| PSCSS0_PSC                                          | 0x0000400000    | 0x0000400FFF  | 4KB    |
| PLLCTRL0                                            | 0x0000410000    | 0x00004101FF  | 512B   |
| ESM0_CFG                                            | 0x0000420000    | 0x0000420FFF  | 4KB    |
| DFTSS0                                              | 0x0000500000    | 0x00005003FF  | 1KB    |
| DDPA0                                               | 0x0000580000    | 0x00005803FF  | 1KB    |
| GPIO0                                               | 0x0000600000    | 0x00006000FF  | 256B   |
| GPIO1                                               | 0x0000601000    | 0x00006010FF  | 256B   |
| PLL0_CFG                                            | 0x0000680000    | 0x000069FFFF  | 128KB  |
| PSRAMECC0_ECC_AGGR                                  | 0x0000700000    | 0x00007003FF  | 1KB    |
| PSCSS0_REGS                                         | 0x0000700400    | 0x00007007FF  | 1KB    |
| USB0_DEBUG_TRACE_MMR_TRACE_VBUSP_USB2SS_DEBUG_TRACE | 0x0000703000    | 0x00007031FF  | 512B   |
| CPSW0_ECC                                           | 0x0000704000    | 0x00007043FF  | 1KB    |
| MMCSD0_ECC_AGGR_RXMEM                               | 0x0000706000    | 0x00007063FF  | 1KB    |
| MMCSD0_ECC_AGGR_TXMEM                               | 0x0000707000    | 0x00007073FF  | 1KB    |
| MMCSD1_ECC_AGGR_RXMEM                               | 0x0000708000    | 0x00007083FF  | 1KB    |
| MMCSD1_ECC_AGGR_TXMEM                               | 0x0000709000    | 0x00007093FF  | 1KB    |
| MMCSD2_ECC_AGGR_TXMEM                               | 0x000070A000    | 0x000070A3FF  | 1KB    |
| MMCSD2_ECC_AGGR_RXMEM                               | 0x000070B000    | 0x000070B3FF  | 1KB    |
| USB1_DEBUG_TRACE_MMR_TRACE_VBUSP_USB2SS_DEBUG_TRACE | 0x000070C000    | 0x000070C1FF  | 512B   |
| CSI_RX_IF0_ECC_AGGR_CFG                             | 0x000070E000    | 0x000070E3FF  | 1KB    |
| SA3_SS0_ECC_AGGR                                    | 0x0000712000    | 0x00007123FF  | 1KB    |
| FSS0_OSPI0_ECC_AGGR                                 | 0x0000716000    | 0x00007163FF  | 1KB    |
| COMPUTE_CLUSTER0_SS_ECC_AGGR                        | 0x0000718000    | 0x00007183FF  | 1KB    |
| COMPUTE_CLUSTER0_CORE0_ECC_AGGR                     | 0x0000718400    | 0x00007187FF  | 1KB    |
| COMPUTE_CLUSTER0_CORE1_ECC_AGGR                     | 0x0000718800    | 0x0000718BFF  | 1KB    |
| COMPUTE_CLUSTER0_CORE2_ECC_AGGR                     | 0x0000718C00    | 0x0000718FFF  | 1KB    |
| COMPUTE_CLUSTER0_CORE3_ECC_AGGR                     | 0x0000719000    | 0x00007193FF  | 1KB    |
| DCC0                                                | 0x0000800000    | 0x000080003F  | 64B    |
| DCC1                                                | 0x0000804000    | 0x000080403F  | 64B    |
| DCC2                                                | 0x0000808000    | 0x000080803F  | 64B    |
| DCC3                                                | 0x000080C000    | 0x000080C03F  | 64B    |

## Table 2-1. MAIN Memory Map (continued)

| Region Name                             | Start Address   | End Address   | Size   |
|-----------------------------------------|-----------------|---------------|--------|
| DCC4                                    | 0x0000810000    | 0x000081003F  | 64B    |
| DCC5                                    | 0x0000814000    | 0x000081403F  | 64B    |
| DCC6                                    | 0x0000818000    | 0x000081803F  | 64B    |
| MAIN_GPIOMUX_INTROUTER0_INTR_ROUTER_CFG | 0x0000A00000    | 0x0000A007FF  | 2KB    |
| CMP_EVENT_INTROUTER0_INTR_ROUTER_CFG    | 0x0000A30000    | 0x0000A307FF  | 2KB    |
| TIMESYNC_EVENT_ROUTER0_INTR_ROUTER_CFG  | 0x0000A40000    | 0x0000A403FF  | 1KB    |
| WKUP_GTC0_CFG0                          | 0x0000A80000    | 0x0000A803FF  | 1KB    |
| WKUP_GTC0_CFG1                          | 0x0000A90000    | 0x0000A93FFF  | 16KB   |
| WKUP_GTC0_CFG2                          | 0x0000AA0000    | 0x0000AA3FFF  | 16KB   |
| WKUP_GTC0_CFG3                          | 0x0000AB0000    | 0x0000AB3FFF  | 16KB   |
| WKUP_VTM0_VTM_CFG1                      | 0x0000B00000    | 0x0000B003FF  | 1KB    |
| WKUP_VTM0_VTM_CFG2                      | 0x0000B01000    | 0x0000B013FF  | 1KB    |
| WKUP_VTM0_ECCAGGR_CFG                   | 0x0000B02000    | 0x0000B023FF  | 1KB    |
| PDMA0                                   | 0x0000C00000    | 0x0000C003FF  | 1KB    |
| PDMA1                                   | 0x0000C01000    | 0x0000C013FF  | 1KB    |
| GICSS0_GIC_TRANSLATER                   | 0x0001000000    | 0x00013FFFFF  | 4MB    |
| GICSS0_GIC                              | 0x0001800000    | 0x00018FFFFF  | 1MB    |
| TIMER0_CFG                              | 0x0002400000    | 0x00024003FF  | 1KB    |
| TIMER1_CFG                              | 0x0002410000    | 0x00024103FF  | 1KB    |
| TIMER2_CFG                              | 0x0002420000    | 0x00024203FF  | 1KB    |
| TIMER3_CFG                              | 0x0002430000    | 0x00024303FF  | 1KB    |
| TIMER4_CFG                              | 0x0002440000    | 0x00024403FF  | 1KB    |
| TIMER5_CFG                              | 0x0002450000    | 0x00024503FF  | 1KB    |
| TIMER6_CFG                              | 0x0002460000    | 0x00024603FF  | 1KB    |
| TIMER7_CFG                              | 0x0002470000    | 0x00024703FF  | 1KB    |
| UART0                                   | 0x0002800000    | 0x00028001FF  | 512B   |
| UART1                                   | 0x0002810000    | 0x00028101FF  | 512B   |
| UART2                                   | 0x0002820000    | 0x00028201FF  | 512B   |
| UART3                                   | 0x0002830000    | 0x00028301FF  | 512B   |
| UART4                                   | 0x0002840000    | 0x00028401FF  | 512B   |
| UART5                                   | 0x0002850000    | 0x00028501FF  | 512B   |
| UART6                                   | 0x0002860000    | 0x00028601FF  | 512B   |
| MCASP0_CFG                              | 0x0002B00000    | 0x0002B01FFF  | 8KB    |
| MCASP0_DMA                              | 0x0002B08000    | 0x0002B083FF  | 1KB    |
| MCASP1_CFG                              | 0x0002B10000    | 0x0002B11FFF  | 8KB    |
| MCASP1_DMA                              | 0x0002B18000    | 0x0002B183FF  | 1KB    |
| MCASP2_CFG                              | 0x0002B20000    | 0x0002B21FFF  | 8KB    |
| MCASP2_DMA                              | 0x0002B28000    | 0x0002B283FF  | 1KB    |
| WKUP_PSC0_PSC                           | 0x0004000000    | 0x0004000FFF  | 4KB    |
| MCU_PLLCTRL0                            | 0x0004020000    | 0x00040201FF  | 512B   |
| WKUP_SAFE_ECC_AGGR0_ECC_AGGR            | 0x0004030000    | 0x00040303FF  | 1KB    |
| WKUP_PLL0_CFG                           | 0x0004040000    | 0x0004040FFF  | 4KB    |
| MCU_PADCFG_CTRL0_CFG0                   | 0x0004080000    | 0x0004087FFF  | 32KB   |
| WKUP_ESM0_CFG                           | 0x0004100000    | 0x0004100FFF  | 4KB    |
| MCU_GPIO0                               | 0x0004201000    | 0x00042010FF  | 256B   |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 2-1. MAIN Memory Map (continued)

| Region Name                                 | Start Address   | End Address   | Size   |
|---------------------------------------------|-----------------|---------------|--------|
| WKUP_MCU_GPIOMUX_INTROUTER0_INTR_ROUTER_CFG | 0x0004210000    | 0x00042101FF  | 512B   |
| MCU_TIMEOUT0_CFG                            | 0x0004300000    | 0x00043003FF  | 1KB    |
| MCU_TIMEOUT1_CFG                            | 0x0004301000    | 0x00043013FF  | 1KB    |
| MCU_CTRL_MMR0_CFG0                          | 0x0004500000    | 0x000451FFFF  | 128KB  |
| WKUP_CBASS_SAFE1_ERR                        | 0x0004600000    | 0x00046003FF  | 1KB    |
| MCU_MCAN0_ECC_AGGR                          | 0x0004701000    | 0x00047013FF  | 1KB    |
| MCU_MCAN1_ECC_AGGR                          | 0x0004702000    | 0x00047023FF  | 1KB    |
| MCU_ECC_AGGR0_ECC_AGGR                      | 0x0004703000    | 0x00047033FF  | 1KB    |
| MCU_CBASS0_ERR                              | 0x0004720000    | 0x00047203FF  | 1KB    |
| MCU_TIMER0_CFG                              | 0x0004800000    | 0x00048003FF  | 1KB    |
| MCU_TIMER1_CFG                              | 0x0004810000    | 0x00048103FF  | 1KB    |
| MCU_TIMER2_CFG                              | 0x0004820000    | 0x00048203FF  | 1KB    |
| MCU_TIMER3_CFG                              | 0x0004830000    | 0x00048303FF  | 1KB    |
| MCU_RTI0_CFG                                | 0x0004880000    | 0x00048800FF  | 256B   |
| MCU_I2C0_CFG                                | 0x0004900000    | 0x00049000FF  | 256B   |
| MCU_UART0                                   | 0x0004A00000    | 0x0004A001FF  | 512B   |
| MCU_MCSPI0_CFG                              | 0x0004B00000    | 0x0004B003FF  | 1KB    |
| MCU_MCSPI1_CFG                              | 0x0004B10000    | 0x0004B103FF  | 1KB    |
| MCU_DCC0                                    | 0x0004C00000    | 0x0004C0003F  | 64B    |
| MCU_MCRC64_0_REGS                           | 0x0004D00000    | 0x0004D00FFF  | 4KB    |
| MCU_MCAN0_MSGMEM_RAM                        | 0x0004E00000    | 0x0004E07FFF  | 32KB   |
| MCU_MCAN0_CFG                               | 0x0004E08000    | 0x0004E081FF  | 512B   |
| MCU_MCAN0_SS                                | 0x0004E09000    | 0x0004E090FF  | 256B   |
| MCU_MCAN1_MSGMEM_RAM                        | 0x0004E10000    | 0x0004E17FFF  | 32KB   |
| MCU_MCAN1_CFG                               | 0x0004E18000    | 0x0004E181FF  | 512B   |
| MCU_MCAN1_SS                                | 0x0004E19000    | 0x0004E190FF  | 256B   |
| MCU_M4FSS0_IRAM                             | 0x0005000000    | 0x000503FFFF  | 256KB  |
| MCU_M4FSS0_DRAM                             | 0x0005040000    | 0x000504FFFF  | 64KB   |
| MCU_M4FSS0_RAT                              | 0x0005FF0000    | 0x0005FF0FFF  | 4KB    |
| MCU_M4FSS0_ECC_AGGR                         | 0x0005FF1000    | 0x0005FF13FF  | 1KB    |
| CPSW0_NUSS                                  | 0x0008000000    | 0x00081FFFFF  | 2MB    |
| RTI0_CFG                                    | 0x000E000000    | 0x000E0000FF  | 256B   |
| RTI1_CFG                                    | 0x000E010000    | 0x000E0100FF  | 256B   |
| RTI2_CFG                                    | 0x000E020000    | 0x000E0200FF  | 256B   |
| RTI3_CFG                                    | 0x000E030000    | 0x000E0300FF  | 256B   |
| RTI15_CFG                                   | 0x000E0F0000    | 0x000E0F00FF  | 256B   |
| DDR16SS0_REGS_SS_CFG_SSCFG                  | 0x000F300000    | 0x000F3001FF  | 512B   |
| DDR16SS0_CTLPHY_WRAP_CTL_CFG_CTLCFG         | 0x000F308000    | 0x000F30FFFF  | 32KB   |
| USB0_MMR_MMRVBP_USB2SS_CFG                  | 0x000F900000    | 0x000F9007FF  | 2KB    |
| USB0_PHY2                                   | 0x000F908000    | 0x000F9083FF  | 1KB    |
| USB1_MMR_MMRVBP_USB2SS_CFG                  | 0x000F910000    | 0x000F9107FF  | 2KB    |
| USB1_PHY2                                   | 0x000F918000    | 0x000F9183FF  | 1KB    |
| USB0_ECC_AGGR                               | 0x000F980000    | 0x000F9803FF  | 1KB    |
| USB1_ECC_AGGR                               | 0x000F990000    | 0x000F9903FF  | 1KB    |
| MMCSD1_CTL_CFG                              | 0x000FA00000    | 0x000FA00FFF  | 4KB    |

## Table 2-1. MAIN Memory Map (continued)

| Region Name             | Start Address   | End Address   | Size   |
|-------------------------|-----------------|---------------|--------|
| MMCSD1_SS_CFG           | 0x000FA08000    | 0x000FA083FF  | 1KB    |
| MMCSD0_CTL_CFG          | 0x000FA10000    | 0x000FA10FFF  | 4KB    |
| MMCSD0_SS_CFG           | 0x000FA18000    | 0x000FA183FF  | 1KB    |
| MMCSD2_CTL_CFG          | 0x000FA20000    | 0x000FA20FFF  | 4KB    |
| MMCSD2_SS_CFG           | 0x000FA28000    | 0x000FA283FF  | 1KB    |
| FSS0_CFG                | 0x000FC00000    | 0x000FC000FF  | 256B   |
| FSS0_FSAS_CFG           | 0x000FC10000    | 0x000FC100FF  | 256B   |
| FSS0_OTFA_CFG           | 0x000FC20000    | 0x000FC20FFF  | 4KB    |
| FSS0_OSPI0_CTRL         | 0x000FC40000    | 0x000FC400FF  | 256B   |
| FSS0_OSPI0_SS_CFG       | 0x000FC44000    | 0x000FC441FF  | 512B   |
| I2C0_CFG                | 0x0020000000    | 0x00200000FF  | 256B   |
| I2C1_CFG                | 0x0020010000    | 0x00200100FF  | 256B   |
| I2C2_CFG                | 0x0020020000    | 0x00200200FF  | 256B   |
| I2C3_CFG                | 0x0020030000    | 0x00200300FF  | 256B   |
| MCSPI0_CFG              | 0x0020100000    | 0x00201003FF  | 1KB    |
| MCSPI1_CFG              | 0x0020110000    | 0x00201103FF  | 1KB    |
| MCSPI2_CFG              | 0x0020120000    | 0x00201203FF  | 1KB    |
| CBASS_MISC_PERI0_ERR    | 0x00201F0000    | 0x00201F03FF  | 1KB    |
| MCAN0_SS                | 0x0020700000    | 0x00207000FF  | 256B   |
| MCAN0_CFG               | 0x0020701000    | 0x00207011FF  | 512B   |
| MCAN0_MSGMEM_RAM        | 0x0020708000    | 0x002070FFFF  | 32KB   |
| EPWM0_EPWM              | 0x0023000000    | 0x00230000FF  | 256B   |
| EPWM1_EPWM              | 0x0023010000    | 0x00230100FF  | 256B   |
| EPWM2_EPWM              | 0x0023020000    | 0x00230200FF  | 256B   |
| ECAP0_CTL_STS           | 0x0023100000    | 0x00231000FF  | 256B   |
| ECAP1_CTL_STS           | 0x0023110000    | 0x00231100FF  | 256B   |
| ECAP2_CTL_STS           | 0x0023120000    | 0x00231200FF  | 256B   |
| EQEP0_REG               | 0x0023200000    | 0x00232000FF  | 256B   |
| EQEP1_REG               | 0x0023210000    | 0x00232100FF  | 256B   |
| EQEP2_REG               | 0x0023220000    | 0x00232200FF  | 256B   |
| MCAN0_ECC_AGGR          | 0x0024018000    | 0x00240183FF  | 1KB    |
| ELM0                    | 0x0025010000    | 0x0025010FFF  | 4KB    |
| MAILBOX0_REGS0          | 0x0029000000    | 0x00290001FF  | 512B   |
| SPINLOCK0               | 0x002A000000    | 0x002A007FFF  | 32KB   |
| WKUP_RTI0_CFG           | 0x002B000000    | 0x002B0000FF  | 256B   |
| WKUP_TIMER0_CFG         | 0x002B100000    | 0x002B1003FF  | 1KB    |
| WKUP_TIMER1_CFG         | 0x002B110000    | 0x002B1103FF  | 1KB    |
| WKUP_RTCSS0_RTC         | 0x002B1F0000    | 0x002B1F007F  | 128B   |
| WKUP_I2C0_CFG           | 0x002B200000    | 0x002B2000FF  | 256B   |
| WKUP_UART0              | 0x002B300000    | 0x002B3001FF  | 512B   |
| WKUP_CBASS0_ERR         | 0x002B400000    | 0x002B4003FF  | 1KB    |
| WKUP_PBIST0             | 0x002B500000    | 0x002B5003FF  | 1KB    |
| WKUP_ECC_AGGR0_ECC_AGGR | 0x002B600000    | 0x002B6003FF  | 1KB    |
| ICSSM0_DRAM0_SLV_RAM    | 0x0030040000    | 0x0030041FFF  | 8KB    |
| ICSSM0_DRAM1_SLV_RAM    | 0x0030042000    | 0x0030043FFF  | 8KB    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 2-1. MAIN Memory Map (continued)

| Region Name                                           | Start Address   | End Address   | Size   |
|-------------------------------------------------------|-----------------|---------------|--------|
| ICSSM0_RAT_SLICE0_CFG                                 | 0x0030048000    | 0x0030048FFF  | 4KB    |
| ICSSM0_RAT_SLICE1_CFG                                 | 0x0030049000    | 0x0030049FFF  | 4KB    |
| ICSSM0_RAM_SLV_RAM                                    | 0x0030050000    | 0x0030057FFF  | 32KB   |
| ICSSM0_PR1_ICSS_INTC_INTC_SLV                         | 0x0030060000    | 0x0030061FFF  | 8KB    |
| ICSSM0_PR1_PDSP0_IRAM                                 | 0x0030062000    | 0x00300620FF  | 256B   |
| ICSSM0_PR1_PDSP0_IRAM_DEBUG                           | 0x0030062400    | 0x00300624FF  | 256B   |
| ICSSM0_PR1_PDSP1_IRAM                                 | 0x0030064000    | 0x00300640FF  | 256B   |
| ICSSM0_PR1_PDSP1_IRAM_DEBUG                           | 0x0030064400    | 0x00300644FF  | 256B   |
| ICSSM0_PR1_PROTECT_SLV                                | 0x0030064C00    | 0x0030064CFF  | 256B   |
| ICSSM0_PR1_CFG_SLV                                    | 0x0030066000    | 0x00300661FF  | 512B   |
| ICSSM0_PR1_ICSS_UART_UART_SLV                         | 0x0030068000    | 0x003006803F  | 64B    |
| ICSSM0_PR1_IEP0_SLV                                   | 0x003006E000    | 0x003006EFFF  | 4KB    |
| ICSSM0_PR1_ICSS_ECAP0_ECAP_SLV                        | 0x0030070000    | 0x00300700FF  | 256B   |
| ICSSM0_PR1_MII_RT_PR1_MII_RT_CFG                      | 0x0030072000    | 0x00300720FF  | 256B   |
| ICSSM0_PR1_MDIO_V1P7_MDIO                             | 0x0030072400    | 0x00300724FF  | 256B   |
| ICSSM0_PR1_MII_RT_PR1_MII_RT_G_CFG_REGS_G             | 0x0030073000    | 0x0030073FFF  | 4KB    |
| ICSSM0_PR1_PDSP0_IRAM_RAM                             | 0x0030074000    | 0x0030077FFF  | 16KB   |
| ICSSM0_PR1_PDSP1_IRAM_RAM                             | 0x0030078000    | 0x003007BFFF  | 16KB   |
| CSI_RX_IF0_CP_INTD_CFG_INTD_CFG                       | 0x0030100000    | 0x0030100FFF  | 4KB    |
| CSI_RX_IF0_VBUS2APB_WRAP_VBUSP_APB_CSI2RX             | 0x0030101000    | 0x0030101FFF  | 4KB    |
| CSI_RX_IF0_RX_SHIM_VBUSP_MMR_CSI2RXIF                 | 0x0030102000    | 0x0030102FFF  | 4KB    |
| DPHY_RX0_VBUS2APB_WRAP_VBUSP_K3_DPHY_RX               | 0x0030110000    | 0x0030110FFF  | 4KB    |
| DPHY_RX0_MMR_SLV_K3_DPHY_WRAP                         | 0x0030111000    | 0x00301110FF  | 256B   |
| DSS0_COMMON                                           | 0x0030200000    | 0x0030200FFF  | 4KB    |
| DSS0_COMMON1                                          | 0x0030201000    | 0x0030201FFF  | 4KB    |
| DSS0_VIDL1                                            | 0x0030202000    | 0x0030202FFF  | 4KB    |
| DSS0_VID                                              | 0x0030206000    | 0x0030206FFF  | 4KB    |
| DSS0_OVR1                                             | 0x0030207000    | 0x0030207FFF  | 4KB    |
| DSS0_OVR2                                             | 0x0030208000    | 0x0030208FFF  | 4KB    |
| DSS0_VP1                                              | 0x003020A000    | 0x003020AFFF  | 4KB    |
| DSS0_VP2                                              | 0x003020B000    | 0x003020BFFF  | 4KB    |
| MCRC64_0_REGS                                         | 0x0030300000    | 0x0030300FFF  | 4KB    |
| GPU_WS_BW_LIMITER3_REGS                               | 0x0030400000    | 0x0030400FFF  | 4KB    |
| GPU_RS_BW_LIMITER2_REGS                               | 0x0030401000    | 0x0030401FFF  | 4KB    |
| A53_WS_BW_LIMITER1_REGS                               | 0x0030402000    | 0x0030402FFF  | 4KB    |
| A53_RS_BW_LIMITER0_REGS                               | 0x0030403000    | 0x0030403FFF  | 4KB    |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_CAP        | 0x0031000000    | 0x003100001F  | 32B    |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_OPER       | 0x0031000020    | 0x003100005F  | 64B    |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_PORT       | 0x0031000420    | 0x003100043F  | 32B    |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_RUNTIME    | 0x0031000440    | 0x003100045F  | 32B    |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_INTR       | 0x0031000460    | 0x003100049F  | 64B    |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_DB         | 0x0031000560    | 0x003100075F  | 512B   |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_EXTCAP     | 0x0031000960    | 0x003100096F  | 16B    |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_SUPPRTCAP2 | 0x0031000970    | 0x003100097F  | 16B    |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_SUPPRTCAP3 | 0x0031000980    | 0x003100099F  | 32B    |

## Table 2-1. MAIN Memory Map (continued)

| Region Name                                           | Region Name   | Start Address   | End Address Size   |
|-------------------------------------------------------|---------------|-----------------|--------------------|
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_GBL        | 0x003100C100  | 0x003100C8FF    | 2KB                |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_DEV        | 0x003100C700  | 0x003100CEFF    | 2KB                |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_LINK       | 0x003100D000  | 0x003100D07F    | 128B               |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_DEBUG      | 0x003100D800  | 0x003100D9FF    | 512B               |
| USB0_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_DEBUG_RAM0 | 0x0031040000  | 0x003104FFFF    | 64KB               |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_CAP        | 0x0031100000  | 0x003110001F    | 32B                |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_OPER       | 0x0031100020  | 0x003110005F    | 64B                |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_PORT       | 0x0031100420  | 0x003110043F    | 32B                |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_RUNTIME    | 0x0031100440  | 0x003110045F    | 32B                |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_INTR       | 0x0031100460  | 0x003110049F    | 64B                |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_DB         | 0x0031100560  | 0x003110075F    | 512B               |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_EXTCAP     | 0x0031100960  | 0x003110096F    | 16B                |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_SUPPRTCAP2 | 0x0031100970  | 0x003110097F    | 16B                |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_SUPPRTCAP3 | 0x0031100980  | 0x003110099F    | 32B                |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_GBL        | 0x003110C100  | 0x003110C8FF    | 2KB                |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_DEV        | 0x003110C700  | 0x003110CEFF    | 2KB                |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_LINK       | 0x003110D000  | 0x003110D07F    | 128B               |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_DEBUG      | 0x003110D800  | 0x003110D9FF    | 512B               |
| USB1_VBP2AHB_WRAP_CONTROLLER_VBP_USB3_CORE_DEBUG_RAM0 | 0x0031140000  | 0x003114FFFF    | 64KB               |
| CBASS0_ERR                                            | 0x003A000000  | 0x003A0003FF    | 1KB                |
| GPMC0_CFG                                             | 0x003B000000  | 0x003B0003FF    | 1KB                |
| WKUP_R5FSS0_EVNT_BUS_VBUSP_MMRS                       | 0x003C018000  | 0x003C0180FF    | 256B               |
| PSRAMECC_16K0_ECC_AGGR                                | 0x003F001000  | 0x003F0013FF    | 1KB                |
| GICSS0_REGS                                           | 0x003F004000  | 0x003F0043FF    | 1KB                |
| DMASS0_ECCAGGR                                        | 0x003F005000  | 0x003F0053FF    | 1KB                |
| ICSSM0_ECC_AGGR                                       | 0x003F00C000  | 0x003F00C3FF    | 1KB                |
| WKUP_R5FSS0_CORE0_ECC_AGGR                            | 0x003F00D000  | 0x003F00D3FF    | 1KB                |
| ECC_AGGR0_ECC_AGGR                                    | 0x003F00F000  | 0x003F00F3FF    | 1KB                |
| CBASS_CENTRAL2_ERR                                    | 0x003F012000  | 0x003F0123FF    | 1KB                |
| PBIST0                                                | 0x003F110000  | 0x003F1103FF    | 1KB                |
| SA3_SS0_REGS                                          | 0x0040900000  | 0x0040900FFF    | 4KB                |
| SA3_SS0_MMRA                                          | 0x0040901000  | 0x00409011FF    | 512B               |
| SA3_SS0_EIP_76                                        | 0x0040910000  | 0x004091007F    | 128B               |
| SA3_SS0_EIP_29T2                                      | 0x0040920000  | 0x004092FFFF    | 64KB               |
| DEBUGSS0_SYS                                          | 0x0041000000  | 0x0041000FFF    | 4KB                |
| WKUP_ROM0                                             | 0x0041800000  | 0x004183FFFF    | 256KB              |
| STM0_STIMULUS                                         | 0x0042000000  | 0x0042FFFFFF    | 16MB               |
| WKUP_CTRL_MMR0_CFG0                                   | 0x0043000000  | 0x004301FFFF    | 128KB              |
| SA3_SS0_SEC_PROXY_SRC_TARGET_DATA                     | 0x0043600000  | 0x004360FFFF    | 64KB               |
| SA3_SS0_ECCAGGR_CFG                                   | 0x0043702000  | 0x00437023FF    | 1KB                |
| SA3_SS0_PSILCFG_CFG_PROXY                             | 0x0044801000  | 0x00448011FF    | 512B               |
| SA3_SS0_PSILSS_CFG_MMRS                               | 0x0044802000  | 0x0044802FFF    | 4KB                |
| SA3_SS0_IPCSS_SEC_PROXY_CFG_MMRS                      | 0x0044804000  | 0x00448040FF    | 256B               |
| SA3_SS0_IPCSS_RINGACC_CFG_GCFG                        | 0x0044805000  | 0x00448053FF    | 1KB                |
| SA3_SS0_INTAGGR_CFG                                   | 0x0044808000  | 0x004480801F    | 32B                |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Region Name                      | Start Address   | End Address   | Size   |
|----------------------------------|-----------------|---------------|--------|
| SA3_SS0_INTAGGR_CFG_IMAP         | 0x0044809000    | 0x00448093FF  | 1KB    |
| SA3_SS0_INTAGGR_CFG_MCAST        | 0x004480A000    | 0x004480A3FF  | 1KB    |
| SA3_SS0_INTAGGR_CFG_GCNTCFG      | 0x004480B000    | 0x004480B3FF  | 1KB    |
| SA3_SS0_INTAGGR_CFG_INTR         | 0x0044810000    | 0x0044817FFF  | 32KB   |
| SA3_SS0_INTAGGR_CFG_GCNTRTI      | 0x0044820000    | 0x004483FFFF  | 128KB  |
| SA3_SS0_INTAGGR_CFG_UNMAP        | 0x0044840000    | 0x004484FFFF  | 64KB   |
| SA3_SS0_IPCSS_SEC_PROXY_CFG_SCFG | 0x0044860000    | 0x004487FFFF  | 128KB  |
| SA3_SS0_IPCSS_SEC_PROXY_CFG_RT   | 0x0044880000    | 0x004489FFFF  | 128KB  |
| SA3_SS0_IPCSS_RINGACC_CFG        | 0x00448C0000    | 0x00448FFFFF  | 256KB  |
| SA3_SS0_PKTDMA_CFG_GCFG          | 0x0044910000    | 0x00449100FF  | 256B   |
| SA3_SS0_PKTDMA_CFG_RFLOW         | 0x0044911000    | 0x00449113FF  | 1KB    |
| SA3_SS0_PKTDMA_CFG_RCHAN         | 0x0044912000    | 0x00449123FF  | 1KB    |
| SA3_SS0_PKTDMA_CFG_TCHAN         | 0x0044913000    | 0x00449131FF  | 512B   |
| SA3_SS0_PKTDMA_CFG_RCHANRT       | 0x0044914000    | 0x0044917FFF  | 16KB   |
| SA3_SS0_PKTDMA_CFG_TCHANRT       | 0x0044918000    | 0x0044919FFF  | 8KB    |
| SA3_SS0_PKTDMA_CFG_RING          | 0x004491A000    | 0x004491BFFF  | 8KB    |
| SA3_SS0_PKTDMA_CFG_RINGRT        | 0x0044940000    | 0x004497FFFF  | 256KB  |
| SA3_SS0_IPCSS_RINGACC_CFG_RT     | 0x0044C00000    | 0x0044FFFFFF  | 4MB    |
| CBASS0_FW                        | 0x0045000000    | 0x0045003FFF  | 16KB   |
| WKUP_CBASS0_FW                   | 0x0045008000    | 0x0045008FFF  | 4KB    |
| CBASS_CENTRAL2_FW                | 0x0045010000    | 0x0045010FFF  | 4KB    |
| PSCSS0_FW                        | 0x0045020000    | 0x00450203FF  | 1KB    |
| CBASS_IPCSS0_FW                  | 0x0045028000    | 0x00450287FF  | 2KB    |
| CBASS_CENTRAL2_ISC               | 0x0045804000    | 0x00458047FF  | 2KB    |
| DMASS0_PKTDMA_CRED               | 0x0045810000    | 0x0045810FFF  | 4KB    |
| DMASS0_BCDMA_CRED                | 0x0045812000    | 0x00458127FF  | 2KB    |
| WKUP_CBASS0_ISC                  | 0x0045814000    | 0x0045814FFF  | 4KB    |
| MCU_CBASS0_ISC                   | 0x0045818000    | 0x00458183FF  | 1KB    |
| CBASS0_ISC                       | 0x0045820000    | 0x0045827FFF  | 32KB   |
| MAIN_SEC_MMR0_CFG2               | 0x0045900000    | 0x004591FFFF  | 128KB  |
| WKUP_WKUP_SEC_MMR0_CFG2          | 0x0045920000    | 0x004593FFFF  | 128KB  |
| MAIN_SEC_MMR0_CFG0               | 0x0045A00000    | 0x0045A1FFFF  | 128KB  |
| WKUP_WKUP_SEC_MMR0_CFG0          | 0x0045A20000    | 0x0045A3FFFF  | 128KB  |
| CBASS_IPCSS0_GLB                 | 0x0045B01000    | 0x0045B013FF  | 1KB    |
| MCU_CBASS0_GLB                   | 0x0045B02000    | 0x0045B023FF  | 1KB    |
| WKUP_CBASS0_GLB                  | 0x0045B03000    | 0x0045B033FF  | 1KB    |
| CBASS_CENTRAL2_GLB               | 0x0045B04000    | 0x0045B043FF  | 1KB    |
| CBASS0_GLB                       | 0x0045B08000    | 0x0045B083FF  | 1KB    |
| PSCSS0_GLB                       | 0x0045B09000    | 0x0045B093FF  | 1KB    |
| CBASS_CENTRAL2_QOS               | 0x0045D04000    | 0x0045D047FF  | 2KB    |
| WKUP_CBASS0_QOS                  | 0x0045D14000    | 0x0045D14FFF  | 4KB    |
| MCU_CBASS0_QOS                   | 0x0045D18000    | 0x0045D183FF  | 1KB    |
| CBASS0_QOS                       | 0x0045D20000    | 0x0045D27FFF  | 32KB   |
| DMASS0_INTAGGR_INTR              | 0x0048000000    | 0x00480FFFFF  | 1MB    |
| DMASS0_INTAGGR_IMAP              | 0x0048100000    | 0x0048103FFF  | 16KB   |

## Table 2-1. MAIN Memory Map (continued)

## Table 2-1. MAIN Memory Map (continued)

| Region Name                                       | Start Address   | End Address   | Size   |
|---------------------------------------------------|-----------------|---------------|--------|
| DMASS0_INTAGGR_CFG                                | 0x0048110000    | 0x004811001F  | 32B    |
| DMASS0_INTAGGR_L2G                                | 0x0048120000    | 0x00481203FF  | 1KB    |
| DMASS0_PSILCFG_PROXY                              | 0x0048130000    | 0x00481301FF  | 512B   |
| DMASS0_PSILSS_MMRS                                | 0x0048140000    | 0x0048140FFF  | 4KB    |
| DMASS0_INTAGGR_UNMAP                              | 0x0048180000    | 0x004819FFFF  | 128KB  |
| DMASS0_INTAGGR_MCAST                              | 0x0048210000    | 0x0048210FFF  | 4KB    |
| DMASS0_INTAGGR_GCNTCFG                            | 0x0048220000    | 0x0048221FFF  | 8KB    |
| DMASS0_ETLSW_MMRS                                 | 0x0048230000    | 0x0048230FFF  | 4KB    |
| DMASS0_RINGACC_GCFG                               | 0x0048240000    | 0x00482403FF  | 1KB    |
| DMASS0_SEC_PROXY_MMRS                             | 0x0048250000    | 0x00482500FF  | 256B   |
| DMASS0_BCDMA_BCHAN                                | 0x0048420000    | 0x0048421FFF  | 8KB    |
| DMASS0_PKTDMA_RFLOW                               | 0x0048430000    | 0x0048430FFF  | 4KB    |
| DMASS0_PKTDMA_TCHAN                               | 0x00484A0000    | 0x00484A1FFF  | 8KB    |
| DMASS0_BCDMA_TCHAN                                | 0x00484A4000    | 0x00484A5FFF  | 8KB    |
| DMASS0_PKTDMA_RCHAN                               | 0x00484C0000    | 0x00484C1FFF  | 8KB    |
| DMASS0_BCDMA_RCHAN                                | 0x00484C2000    | 0x00484C3FFF  | 8KB    |
| DMASS0_PKTDMA_GCFG                                | 0x00485C0000    | 0x00485C00FF  | 256B   |
| DMASS0_BCDMA_GCFG                                 | 0x00485C0100    | 0x00485C01FF  | 256B   |
| DMASS0_PKTDMA_RING                                | 0x00485E0000    | 0x00485EFFFF  | 64KB   |
| DMASS0_BCDMA_RING                                 | 0x0048600000    | 0x0048607FFF  | 32KB   |
| DMASS0_RINGACC_RT                                 | 0x0049000000    | 0x00493FFFFF  | 4MB    |
| DMASS0_RINGACC_CFG                                | 0x0049800000    | 0x004983FFFF  | 256KB  |
| DMASS0_INTAGGR_GCNTRTI                            | 0x004A000000    | 0x004A0FFFFF  | 1MB    |
| DMASS0_SEC_PROXY_SCFG                             | 0x004A400000    | 0x004A47FFFF  | 512KB  |
| DMASS0_SEC_PROXY_RT                               | 0x004A600000    | 0x004A67FFFF  | 512KB  |
| DMASS0_PKTDMA_RCHANRT                             | 0x004A800000    | 0x004A81FFFF  | 128KB  |
| DMASS0_BCDMA_RCHANRT                              | 0x004A820000    | 0x004A83FFFF  | 128KB  |
| DMASS0_PKTDMA_TCHANRT                             | 0x004AA00000    | 0x004AA1FFFF  | 128KB  |
| DMASS0_BCDMA_TCHANRT                              | 0x004AA40000    | 0x004AA5FFFF  | 128KB  |
| DMASS0_PKTDMA_RINGRT                              | 0x004B800000    | 0x004B9FFFFF  | 2MB    |
| DMASS0_BCDMA_RINGRT                               | 0x004BC00000    | 0x004BCFFFFF  | 1MB    |
| DMASS0_BCDMA_BCHANRT                              | 0x004C000000    | 0x004C01FFFF  | 128KB  |
| DMASS0_SEC_PROXY_SRC_TARGET_DATA                  | 0x004D000000    | 0x004D07FFFF  | 512KB  |
| GPMC0_DATA                                        | 0x0050000000    | 0x0057FFFFFF  | 128MB  |
| FSS0_DAT_REG1                                     | 0x0060000000    | 0x0067FFFFFF  | 128MB  |
| PSRAMECC_16K0_RAM                                 | 0x0070000000    | 0x007000FFFF  | 64KB   |
| WKUP_R5FSS0_CORE0_ICACHE                          | 0x0074000000    | 0x00747FFFFF  | 8MB    |
| WKUP_R5FSS0_CORE0_DCACHE                          | 0x0074800000    | 0x0074FFFFFF  | 8MB    |
| WKUP_R5FSS0_CORE0_ATCM (1)                        | 0x0078000000    | 0x0078007FFF  | 32KB   |
| WKUP_R5FSS0_CORE0_BTCM (1)                        | 0x0078100000    | 0x0078107FFF  | 32KB   |
| DDR16SS0_SDRAM                                    | 0x0080000000    | 0x00FFFFFFFF  | 2GB    |
| FSS0_DAT_REG0                                     | 0x0400000000    | 0x04FFFFFFFF  | 4GB    |
| FSS0_DAT_REG3                                     | 0x0500000000    | 0x05FFFFFFFF  | 4GB    |
| DEBUGSS_WRAP0_ROM_TABLE_0_0 DEBUGSS_WRAP0_RESV0_0 | 0x0700000000    | 0x0700000FFF  | 4KB    |
|                                                   | 0x0700001000    | 0x0700001FFF  | 4KB    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 2-1. MAIN Memory Map (continued)

| Region Name                         | Start Address   | End Address   | Size   |
|-------------------------------------|-----------------|---------------|--------|
| DEBUGSS_WRAP0_CFGAP0                | 0x0700002000    | 0x07000020FF  | 256B   |
| DEBUGSS_WRAP0_APBAP0                | 0x0700002100    | 0x07000021FF  | 256B   |
| DEBUGSS_WRAP0_AXIAP0                | 0x0700002200    | 0x07000022FF  | 256B   |
| DEBUGSS_WRAP0_PWRAP0                | 0x0700002300    | 0x07000023FF  | 256B   |
| DEBUGSS_WRAP0_PVIEW0                | 0x0700002400    | 0x07000024FF  | 256B   |
| DEBUGSS_WRAP0_JTAGAP0               | 0x0700002500    | 0x07000025FF  | 256B   |
| DEBUGSS_WRAP0_SECAP0                | 0x0700002600    | 0x07000026FF  | 256B   |
| DEBUGSS_WRAP0_CORTEX0_CFG0          | 0x0700002700    | 0x07000027FF  | 256B   |
| DEBUGSS_WRAP0_CORTEX1_CFG0          | 0x0700002800    | 0x07000028FF  | 256B   |
| DEBUGSS_WRAP0_CORTEX2_CFG0          | 0x0700002900    | 0x07000029FF  | 256B   |
| DEBUGSS_WRAP0_CORTEX3_CFG0          | 0x0700002A00    | 0x0700002AFF  | 256B   |
| DEBUGSS_WRAP0_CORTEX4_CFG0          | 0x0700002B00    | 0x0700002BFF  | 256B   |
| DEBUGSS_WRAP0_CORTEX5_CFG0          | 0x0700002C00    | 0x0700002CFF  | 256B   |
| DEBUGSS_WRAP0_CORTEX6_CFG0          | 0x0700002D00    | 0x0700002DFF  | 256B   |
| DEBUGSS_WRAP0_CORTEX7_CFG0          | 0x0700002E00    | 0x0700002EFF  | 256B   |
| DEBUGSS_WRAP0_CORTEX8_CFG0          | 0x0700002F00    | 0x0700002FFF  | 256B   |
| DEBUGSS_WRAP0_RESV1_0               | 0x0700003000    | 0x0700003FFF  | 4KB    |
| DEBUGSS_WRAP0_RESV2_0               | 0x0700004000    | 0x0702003FFF  | 32MB   |
| DEBUGSS_WRAP0_ROM_TABLE_1_0         | 0x0720000000    | 0x0720000FFF  | 4KB    |
| DEBUGSS_WRAP0_CSCTI                 | 0x0720001000    | 0x0720001FFF  | 4KB    |
| DEBUGSS_WRAP0_DRM0                  | 0x0720002000    | 0x0720002FFF  | 4KB    |
| DEBUGSS_WRAP0_RESV3_0               | 0x0720003000    | 0x0720003FFF  | 4KB    |
| DEBUGSS_WRAP0_CSTPIU0               | 0x0720004000    | 0x0720004FFF  | 4KB    |
| DEBUGSS_WRAP0_CTF0                  | 0x0720005000    | 0x0720005FFF  | 4KB    |
| DEBUGSS_WRAP0_RESV4_0               | 0x0720006000    | 0x0721005FFF  | 16MB   |
| COMPUTE_CLUSTER0_SS_ROM             | 0x0730000000    | 0x073000FFFF  | 64KB   |
| DEBUGSS_WRAP0_EXT_APB0              | 0x0730000000    | 0x073FFFFFFF  | 256MB  |
| COMPUTE_CLUSTER0_CORE0_DBG          | 0x0730010000    | 0x073001FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE0_CTI          | 0x0730020000    | 0x073002FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE0_PMU          | 0x0730030000    | 0x073003FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE0_ETM          | 0x0730040000    | 0x073004FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE1_DBG          | 0x0730110000    | 0x073011FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE1_PMU          | 0x0730120000    | 0x073012FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE1_ETM          | 0x0730130000    | 0x073013FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE1_CTI          | 0x0730140000    | 0x073014FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE2_DBG          | 0x0730210000    | 0x073021FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE2_PMU          | 0x0730220000    | 0x073022FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE2_ETM          | 0x0730230000    | 0x073023FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE2_CTI          | 0x0730240000    | 0x073024FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE3_DBG          | 0x0730310000    | 0x073031FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE3_PMU          | 0x0730320000    | 0x073032FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE3_ETM          | 0x0730330000    | 0x073033FFFF  | 64KB   |
| COMPUTE_CLUSTER0_CORE3_CTI          | 0x0730340000    | 0x073034FFFF  | 64KB   |
| DEBUGSS0_ROM                        | 0x073C020000    | 0x073C020FFF  | 4KB    |
| DEBUGSS0_CTSET2_WRAP_CFG_CTSET2_CFG | 0x073C022000    | 0x073C023FFF  | 8KB    |

## Table 2-1. MAIN Memory Map (continued)

| Region Name                                     | Start Address   | End Address   | Size   |
|-------------------------------------------------|-----------------|---------------|--------|
| DEBUGSS0_ATB_REPLICATOR_CFG_CXATBREPLICATOR_CFG | 0x073C024000    | 0x073C024FFF  | 4KB    |
| DEBUGSS0_TBR_VBUSP_WRAP_TBR_CFG_TBR_CFG         | 0x073C025000    | 0x073C025FFF  | 4KB    |
| DEBUGSS0_ARM_CTI_0_CFG_CSCTI_CFG                | 0x073C026000    | 0x073C026FFF  | 4KB    |
| DEBUGSS0_ARM_CTI_1_CFG_CSCTI_CFG                | 0x073C028000    | 0x073C028FFF  | 4KB    |
| DEBUGSS0_ARM_CTI_2_CFG_CSCTI_CFG                | 0x073C029000    | 0x073C029FFF  | 4KB    |
| DEBUGSS0_ARM_CTI_3_CFG_CSCTI_CFG                | 0x073C02A000    | 0x073C02AFFF  | 4KB    |
| DEBUGSS0_ARM_CTI_4_CFG_CSCTI_CFG                | 0x073C02B000    | 0x073C02BFFF  | 4KB    |
| DEBUGSS0_ARM_CTI_5_CFG_CSCTI_CFG                | 0x073C02C000    | 0x073C02CFFF  | 4KB    |
| DEBUGSS0_ARM_CTI_6_CFG_CSCTI_CFG                | 0x073C02D000    | 0x073C02DFFF  | 4KB    |
| DEBUGSS0_ARM_CTI_7_CFG_CSCTI_CFG                | 0x073C02E000    | 0x073C02EFFF  | 4KB    |
| DEBUGSS0_ARM_CTI_8_CFG_CSCTI_CFG                | 0x073C02F000    | 0x073C02FFFF  | 4KB    |
| STM0_CSSTM                                      | 0x073D200000    | 0x073D200FFF  | 4KB    |
| STM0_CTI_CSCTI                                  | 0x073D201000    | 0x073D201FFF  | 4KB    |
| DBGSUSPENDROUTER0_INTR_ROUTER_CFG               | 0x073D300000    | 0x073D3007FF  | 2KB    |
| CPT2_AGGR0_MMR                                  | 0x073E100000    | 0x073E1000FF  | 256B   |
| CPT2_AGGR0_STP2ATB_CFG                          | 0x073E100100    | 0x073E1001FF  | 256B   |
| CPT2_AGGR0_MEM0                                 | 0x073E120000    | 0x073E120FFF  | 4KB    |
| CPT2_AGGR0_MEM1                                 | 0x073E121000    | 0x073E121FFF  | 4KB    |
| CPT2_AGGR0_MEM2                                 | 0x073E122000    | 0x073E122FFF  | 4KB    |
| CPT2_AGGR0_MEM3                                 | 0x073E123000    | 0x073E123FFF  | 4KB    |
| CPT2_AGGR0_MEM4                                 | 0x073E124000    | 0x073E124FFF  | 4KB    |
| CPT2_AGGR0_MEM5                                 | 0x073E125000    | 0x073E125FFF  | 4KB    |
| CPT2_AGGR0_MEM6                                 | 0x073E126000    | 0x073E126FFF  | 4KB    |
| CPT2_AGGR0_MEM7                                 | 0x073E127000    | 0x073E127FFF  | 4KB    |
| CPT2_AGGR0_MEM8                                 | 0x073E128000    | 0x073E128FFF  | 4KB    |
| CPT2_AGGR0_MEM9                                 | 0x073E129000    | 0x073E129FFF  | 4KB    |
| CPT2_AGGR0_MEM10                                | 0x073E12A000    | 0x073E12AFFF  | 4KB    |
| CPT2_AGGR0_MEM11                                | 0x073E12B000    | 0x073E12BFFF  | 4KB    |
| CPT2_AGGR0_MEM12                                | 0x073E12C000    | 0x073E12CFFF  | 4KB    |
| CPT2_AGGR0_MEM13                                | 0x073E12D000    | 0x073E12DFFF  | 4KB    |
| CPT2_AGGR0_MEM14                                | 0x073E12E000    | 0x073E12EFFF  | 4KB    |
| CPT2_AGGR0_MEM15                                | 0x073E12F000    | 0x073E12FFFF  | 4KB    |
| CPT2_AGGR0_MEM16                                | 0x073E130000    | 0x073E130FFF  | 4KB    |
| CPT2_AGGR0_MEM17                                | 0x073E131000    | 0x073E131FFF  | 4KB    |
| CPT2_AGGR0_MEM18                                | 0x073E132000    | 0x073E132FFF  | 4KB    |
| CPT2_AGGR0_MEM19                                | 0x073E133000    | 0x073E133FFF  | 4KB    |
| CPT2_AGGR0_MEM20                                | 0x073E134000    | 0x073E134FFF  | 4KB    |
| CPT2_AGGR0_MEM21                                | 0x073E135000    | 0x073E135FFF  | 4KB    |
| CPT2_AGGR0_MEM22                                | 0x073E136000    | 0x073E136FFF  | 4KB    |
| CPT2_AGGR0_MEM23                                | 0x073E137000    | 0x073E137FFF  | 4KB    |
| CPT2_AGGR0_MEM24                                | 0x073E138000    | 0x073E138FFF  | 4KB    |
| CPT2_AGGR0_MEM25                                | 0x073E139000    | 0x073E139FFF  | 4KB    |
| CPT2_AGGR0_MEM26                                | 0x073E13A000    | 0x073E13AFFF  | 4KB    |
| CPT2_AGGR0_MEM27                                | 0x073E13B000    | 0x073E13BFFF  | 4KB    |
| CPT2_AGGR0_MEM28                                | 0x073E13C000    | 0x073E13CFFF  | 4KB    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 2-1. MAIN Memory Map (continued)

| Region Name                 | Start Address   | End Address   | Size   |
|-----------------------------|-----------------|---------------|--------|
| CPT2_AGGR0_MEM29            | 0x073E13D000    | 0x073E13DFFF  | 4KB    |
| CPT2_AGGR0_MEM30            | 0x073E13E000    | 0x073E13EFFF  | 4KB    |
| CPT2_AGGR0_MEM31            | 0x073E13F000    | 0x073E13FFFF  | 4KB    |
| CPT2_AGGR1_MMR              | 0x073E140000    | 0x073E1400FF  | 256B   |
| CPT2_AGGR1_STP2ATB_CFG      | 0x073E140100    | 0x073E1401FF  | 256B   |
| CPT2_AGGR1_MEM0             | 0x073E160000    | 0x073E160FFF  | 4KB    |
| CPT2_AGGR1_MEM1             | 0x073E161000    | 0x073E161FFF  | 4KB    |
| CPT2_AGGR1_MEM2             | 0x073E162000    | 0x073E162FFF  | 4KB    |
| CPT2_AGGR1_MEM3             | 0x073E163000    | 0x073E163FFF  | 4KB    |
| CPT2_AGGR1_MEM4             | 0x073E164000    | 0x073E164FFF  | 4KB    |
| CPT2_AGGR1_MEM5             | 0x073E165000    | 0x073E165FFF  | 4KB    |
| CPT2_AGGR1_MEM6             | 0x073E166000    | 0x073E166FFF  | 4KB    |
| CPT2_AGGR1_MEM7             | 0x073E167000    | 0x073E167FFF  | 4KB    |
| CPT2_AGGR1_MEM8             | 0x073E168000    | 0x073E168FFF  | 4KB    |
| CPT2_AGGR1_MEM9             | 0x073E169000    | 0x073E169FFF  | 4KB    |
| CPT2_AGGR1_MEM10            | 0x073E16A000    | 0x073E16AFFF  | 4KB    |
| CPT2_AGGR1_MEM11            | 0x073E16B000    | 0x073E16BFFF  | 4KB    |
| CPT2_AGGR1_MEM12            | 0x073E16C000    | 0x073E16CFFF  | 4KB    |
| CPT2_AGGR1_MEM13            | 0x073E16D000    | 0x073E16DFFF  | 4KB    |
| CPT2_AGGR1_MEM14            | 0x073E16E000    | 0x073E16EFFF  | 4KB    |
| CPT2_AGGR1_MEM15            | 0x073E16F000    | 0x073E16FFFF  | 4KB    |
| CPT2_AGGR1_MEM16            | 0x073E170000    | 0x073E170FFF  | 4KB    |
| CPT2_AGGR1_MEM17            | 0x073E171000    | 0x073E171FFF  | 4KB    |
| CPT2_AGGR1_MEM18            | 0x073E172000    | 0x073E172FFF  | 4KB    |
| CPT2_AGGR1_MEM19            | 0x073E173000    | 0x073E173FFF  | 4KB    |
| CPT2_AGGR1_MEM20            | 0x073E174000    | 0x073E174FFF  | 4KB    |
| CPT2_AGGR1_MEM21            | 0x073E175000    | 0x073E175FFF  | 4KB    |
| CPT2_AGGR1_MEM22            | 0x073E176000    | 0x073E176FFF  | 4KB    |
| CPT2_AGGR1_MEM23            | 0x073E177000    | 0x073E177FFF  | 4KB    |
| CPT2_AGGR1_MEM24            | 0x073E178000    | 0x073E178FFF  | 4KB    |
| CPT2_AGGR1_MEM25            | 0x073E179000    | 0x073E179FFF  | 4KB    |
| CPT2_AGGR1_MEM26            | 0x073E17A000    | 0x073E17AFFF  | 4KB    |
| CPT2_AGGR1_MEM27            | 0x073E17B000    | 0x073E17BFFF  | 4KB    |
| CPT2_AGGR1_MEM28            | 0x073E17C000    | 0x073E17CFFF  | 4KB    |
| CPT2_AGGR1_MEM29            | 0x073E17D000    | 0x073E17DFFF  | 4KB    |
| CPT2_AGGR1_MEM30            | 0x073E17E000    | 0x073E17EFFF  | 4KB    |
| CPT2_AGGR1_MEM31            | 0x073E17F000    | 0x073E17FFFF  | 4KB    |
| DEBUGSS_WRAP0_ROM_TABLE_0_1 | 0x0740000000    | 0x0740000FFF  | 4KB    |
| DEBUGSS_WRAP0_RESV0_1       | 0x0740001000    | 0x0740001FFF  | 4KB    |
| DEBUGSS_WRAP0_CFGAP1        | 0x0740002000    | 0x07400020FF  | 256B   |
| DEBUGSS_WRAP0_APBAP1        | 0x0740002100    | 0x07400021FF  | 256B   |
| DEBUGSS_WRAP0_AXIAP1        | 0x0740002200    | 0x07400022FF  | 256B   |
| DEBUGSS_WRAP0_PWRAP1        | 0x0740002300    | 0x07400023FF  | 256B   |
| DEBUGSS_WRAP0_PVIEW1        | 0x0740002400    | 0x07400024FF  | 256B   |
| DEBUGSS_WRAP0_JTAGAP1       | 0x0740002500    | 0x07400025FF  | 256B   |

## Table 2-1. MAIN Memory Map (continued)

| Region Name                 | Start Address   | End Address   | Size   |
|-----------------------------|-----------------|---------------|--------|
| DEBUGSS_WRAP0_SECAP1        | 0x0740002600    | 0x07400026FF  | 256B   |
| DEBUGSS_WRAP0_CORTEX0_CFG1  | 0x0740002700    | 0x07400027FF  | 256B   |
| DEBUGSS_WRAP0_CORTEX1_CFG1  | 0x0740002800    | 0x07400028FF  | 256B   |
| DEBUGSS_WRAP0_CORTEX2_CFG1  | 0x0740002900    | 0x07400029FF  | 256B   |
| DEBUGSS_WRAP0_CORTEX3_CFG1  | 0x0740002A00    | 0x0740002AFF  | 256B   |
| DEBUGSS_WRAP0_CORTEX4_CFG1  | 0x0740002B00    | 0x0740002BFF  | 256B   |
| DEBUGSS_WRAP0_CORTEX5_CFG1  | 0x0740002C00    | 0x0740002CFF  | 256B   |
| DEBUGSS_WRAP0_CORTEX6_CFG1  | 0x0740002D00    | 0x0740002DFF  | 256B   |
| DEBUGSS_WRAP0_CORTEX7_CFG1  | 0x0740002E00    | 0x0740002EFF  | 256B   |
| DEBUGSS_WRAP0_CORTEX8_CFG1  | 0x0740002F00    | 0x0740002FFF  | 256B   |
| DEBUGSS_WRAP0_RESV1_1       | 0x0740003000    | 0x0740003FFF  | 4KB    |
| DEBUGSS_WRAP0_RESV2_1       | 0x0740004000    | 0x0742003FFF  | 32MB   |
| DEBUGSS_WRAP0_ROM_TABLE_1_1 | 0x0760000000    | 0x0760000FFF  | 4KB    |
| DEBUGSS_WRAP0_CSCTI         | 0x0760001000    | 0x0760001FFF  | 4KB    |
| DEBUGSS_WRAP0_DRM1          | 0x0760002000    | 0x0760002FFF  | 4KB    |
| DEBUGSS_WRAP0_RESV3_1       | 0x0760003000    | 0x0760003FFF  | 4KB    |
| DEBUGSS_WRAP0_CSTPIU1       | 0x0760004000    | 0x0760004FFF  | 4KB    |
| DEBUGSS_WRAP0_CTF1          | 0x0760005000    | 0x0760005FFF  | 4KB    |
| DEBUGSS_WRAP0_RESV4_1       | 0x0760006000    | 0x0761005FFF  | 16MB   |
| DEBUGSS_WRAP0_EXT_APB1      | 0x0770000000    | 0x077FFFFFFF  | 256MB  |
| DDR16SS0_SDRAM              | 0x0880000000    | 0x08FFFFFFFF  | 2GB    |
| DDR16SS0_SDRAM              | 0x0900000000    | 0x09FFFFFFFF  | 4GB    |

- (1) The SOC Memory region for external accesses to the R5F ATCM and BTCM memories are not accessible via the R5F AXI bus initiator. However, the R5F has direct access to ATCM and BTCM as tightly coupled memories and the R5F can also map the base address of the ATCM and BTCM to be the same as the SOC Memory Region Address if desired.

## 2.1.2 DMASS0 Memory Map

## Table 2-2. DMASS0 Memory Map

| Region Name                | Start Address   | End Address   | Size   |
|----------------------------|-----------------|---------------|--------|
| DMASS0_RINGACC__SRC__FIFOS | 0x0000400000    | 0x00007FFFFF  | 4MB    |

## 2.1.3 ICSSM0 Memory Map

## Table 2-3. ICSSM0 Memory Map

| Region Name                   | Start Address   | End Address   | Size   |
|-------------------------------|-----------------|---------------|--------|
| ICSSM0_DRAM0_SLV_RAM          | 0x0000000000    | 0x0000001FFF  | 8KB    |
| ICSSM0_DRAM1_SLV_RAM          | 0x0000002000    | 0x0000003FFF  | 8KB    |
| ICSSM0_RAT_SLICE0_CFG         | 0x0000008000    | 0x0000008FFF  | 4KB    |
| ICSSM0_RAT_SLICE1_CFG         | 0x0000009000    | 0x0000009FFF  | 4KB    |
| ICSSM0_RAM_SLV_RAM            | 0x0000010000    | 0x0000017FFF  | 32KB   |
| ICSSM0_PR1_ICSS_INTC_INTC_SLV | 0x0000020000    | 0x0000021FFF  | 8KB    |
| ICSSM0_PR1_PDSP0_IRAM         | 0x0000022000    | 0x00000220FF  | 256B   |
| ICSSM0_PR1_PDSP0_IRAM_DEBUG   | 0x0000022400    | 0x00000224FF  | 256B   |
| ICSSM0_PR1_PDSP1_IRAM         | 0x0000024000    | 0x00000240FF  | 256B   |
| ICSSM0_PR1_PDSP1_IRAM_DEBUG   | 0x0000024400    | 0x00000244FF  | 256B   |
| ICSSM0_PR1_PROT_SLV           | 0x0000024C00    | 0x0000024CFF  | 256B   |
| ICSSM0_PR1_CFG_SLV            | 0x0000026000    | 0x00000261FF  | 512B   |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 2-3. ICSSM0 Memory Map (continued)

| Region Name                               | Start Address   | End Address   | Size   |
|-------------------------------------------|-----------------|---------------|--------|
| ICSSM0_PR1_ICSS_UART_UART_SLV             | 0x0000028000    | 0x000002803F  | 64B    |
| ICSSM0_IEP0                               | 0x000002E000    | 0x000002EFFF  | 4KB    |
| ICSSM0_PR1_ICSS_ECAP0_ECAP_SLV            | 0x0000030000    | 0x00000300FF  | 256B   |
| ICSSM0_PR1_MII_RT_PR1_MII_RT_CFG          | 0x0000032000    | 0x00000320FF  | 256B   |
| ICSSM0_PR1_MDIO_V1P7_MDIO                 | 0x0000032400    | 0x00000324FF  | 256B   |
| ICSSM0_PR1_MII_RT_PR1_MII_RT_G_CFG_REGS_G | 0x0000033000    | 0x0000033FFF  | 4KB    |
| ICSSM0_PR1_PDSP0_IRAM_RAM                 | 0x0000034000    | 0x0000037FFF  | 16KB   |
| ICSSM0_PR1_PDSP1_IRAM_RAM                 | 0x0000038000    | 0x000003BFFF  | 16KB   |
| ICSSM0_RAT_REGION0                        | 0x0000040000    | 0x00FFFFFFFF  | 4GB    |

## 2.1.4 SA3\_SS0 Memory Map

## Table 2-4. SA3\_SS0 Memory Map

| Region Name                 | Start Address   | End Address   | Size   |
|-----------------------------|-----------------|---------------|--------|
| SA3_SS0_RINGACC__SRC__FIFOS | 0x0000400000    | 0x0000405FFF  | 24KB   |

## 2.1.5 MCU\_M4FSS0 Memory Map

| Region Name            | Start Address   | End Address   | Size   |
|------------------------|-----------------|---------------|--------|
| MCU_M4FSS0_RAM0        | 0x0000000000    | 0x000002FFFF  | 192KB  |
| MCU_M4FSS0_DRAM        | 0x0000030000    | 0x000003FFFF  | 64KB   |
| MCU_M4FSS0_RAT_CFG     | 0x0044200000    | 0x0044200FFF  | 4KB    |
| MCU_M4FSS0_ECC_AGGR    | 0x0044201000    | 0x00442013FF  | 1KB    |
| MCU_M4FSS0_RAT_REGION0 | 0x0060000000    | 0x00DFFFFFFF  | 2GB    |
| MCU_M4FSS0_ITM         | 0x00E0000000    | 0x00E0000FFF  | 4KB    |
| MCU_M4FSS0_DWT         | 0x00E0001000    | 0x00E0001FFF  | 4KB    |
| MCU_M4FSS0_FBP         | 0x00E0002000    | 0x00E0002FFF  | 4KB    |
| MCU_M4FSS0_NVIC        | 0x00E000E000    | 0x00E000EFFF  | 4KB    |
| MCU_M4FSS0_MPU         | 0x00E000ED90    | 0x00E000EDEF  | 96B    |
| MCU_M4FSS0_ETM         | 0x00E0041000    | 0x00E0041FFF  | 4KB    |
| MCU_M4FSS0_CSCTI       | 0x00E0042000    | 0x00E0042FFF  | 4KB    |
| MCU_M4FSS0_REVID       | 0x00E0043000    | 0x00E0043003  | 4B     |
| MCU_M4FSS0_ROMTABLE    | 0x00E00FF000    | 0x00E00FFFFF  | 4KB    |

## Table 2-5. MCU\_M4FSS0 Memory Map

## 2.1.6 WKUP\_R5FSS0 Memory Map

## Table 2-6. WKUP\_R5FSS0 Memory Map

| Region Name                     | Start Address   | End Address   | Size   |
|---------------------------------|-----------------|---------------|--------|
| WKUP_R5FSS0_ATCM (1)            | 0x0000000000    | 0x0000007FFF  | 32KB   |
| WKUP_R5FSS0_RAT_REGION0         | 0x0000010000    | 0x001FFFFFFF  | 512MB  |
| WKUP_R5FSS0_NON_RAT_SOC_REGION0 | 0x0020000000    | 0x002FFDFFFF  | 256MB  |
| WKUP_R5FSS0_NON_RAT_SOC_REGION0 | 0x0020000000    | 0x002FFFFFFF  | 256MB  |
| WKUP_R5FSS0_RAT_CFG             | 0x002FFE0000    | 0x002FFE0FFF  | 4KB    |
| WKUP_R5FSS0_VIC_CFG             | 0x002FFF0000    | 0x002FFF3FFF  | 16KB   |
| WKUP_R5FSS0_RAT_REGION1         | 0x0030000000    | 0x004100FFFF  | 272MB  |
| WKUP_R5FSS0_RAT_SOC_REGION1     | 0x0030000000    | 0x004100FFFF  | 272MB  |
| WKUP_R5FSS0_BTCM (1)            | 0x0041010000    | 0x0041017FFF  | 32KB   |
| WKUP_R5FSS0_RAT_REGION2         | 0x0041018000    | 0x007FFFFFFF  | 1008MB |

## Table 2-6. WKUP\_R5FSS0 Memory Map (continued)

| Region Name             | Start Address   | End Address   | Size   |
|-------------------------|-----------------|---------------|--------|
| WKUP_R5FSS0_RAT_REGION3 | 0x0080000000    | 0x00FFFFFFFF  | 2GB    |

## 2.2 SoC Address Aliasing

In general, a single end point has a unique address assignment in the common SoC memory map. However, there are some exceptions.

The I/D RAM for HSM M4F has two sets of the SoC level address assignments shown in Table 2-7. The purpose of this SoC level address aliasing is to provide a single continuous memory view for TIFS core, if the TIFS code is more than 276KB by utilizing the HSM's I/D RAM.

Table 2-7. AM62 SoC Level Address Aliasing

| Memory End Points   | Size   | SoC address   | Aliased address in the common 36b SoC address map   |
|---------------------|--------|---------------|-----------------------------------------------------|
| hsm_sram0_0         | 128K   | 0x43C0_0000   | 0x4408_0000                                         |
| hsm_sram0_1         | 32K    | 0x43C2_0000   | 0x440A_0000                                         |
| hsm_sram0_2         | 16K    | 0x43C2_8000   | 0x440A_8000                                         |
| hsm_sram0_3         | 16K    | 0x43C2_c000   | 0x4406_c000                                         |
| hsm_sram1           | 64K    | 0x43C3_0000   | 0x4407_0000                                         |

## 2.3 Processor Memory Map View

Since AM62 is built on 36b physical address, there are memory regions beyond 4GB address, such as DDR data space and debug configuration space. This is not a problem for the ARM V8 core such as A53, since it supports up to 44b physical address. However, for the micro control processor such as M4F and R5, the processor only natively supports 32b physical address space. In order to allow those micro controllers accessing the full 36b physical address space, a region based remapping module is dedicated for each processor.

## 2.3.1 A53 Memory View

All the A53 cores use the common 36b SoC memory map shown in Section 2.1 for its physical address map. Since A53 natively supports up to 44b physical address, if A53 issues any transaction with non-zero upper 8 physical address bits, those upper 8 address bits are ignored by SoC address decoding logic.

Sitara's SoC memory map is constructed to allow software utilizing bigger MMU page. The majority of the peripherals are put at 64KB aligned boundary. This is to allow A53 software to use 64KB MMU page to manage individual peripherals instead of using 4KB MMU page. There are a few exceptions.

Main domain GPIO is implemented by using two GPIO modules. However, these two GPIO modules are putting back to back together. Software needs to manage two GPIO modules using a single MMU page. Since each GPIO pin is managed by a single bit inside GPIO registers, there is no virtual machine or OS isolation implemented.

SoC also contains multiple DCC modules and they are put at 4KB boundary instead of 64KB. A53 software can still use 64KB MMU page to manage those DCC modules. If any of the DCC needs to be allocated for other processors, the region-based firewall can provide the additional isolation needed. The firewall granularity is at 4KB boundary, which allows each DDC is assigned individually.

Firewall, QoS, ISC configurations are not on 64KB boundary. And each individual firewall module, QoS module and ISC module are put at 1KB boundary.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 2.3.2 MCU M4F Memory View

MCU domain has a M4F micro-controller core, which is natively 32b processor. A dedicated RAT module is added to allow M4F processor to access full 36b common SoC address map.

Table 2-8. MCU M4F Memory Map View

| CortexM4 Start Address (32 bit)   | CortexM4 End Address (32 bit)   | Which end points MCU M4F will access                                                                                                         | Additional Description                                                                                               |
|-----------------------------------|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| 0x0000_0000                       | 0x0002_FFFF                     | MCU M4F's I-RAM                                                                                                                              | Other initiator access MCU M4F's I-RAM using address 0x0500_0000                                                     |
| 0x0003_0000                       | 0x0003_FFFF                     | MCU M4F's D-RaM                                                                                                                              | Other initiator access MCU M4F's I-RAM using address 0x0504_0000                                                     |
| 0x0004_0000                       | 0x0083_FFFF                     | Any transactions hitting this address range coming from MCU M4F will go through RAT for address re-mapping before reaching other end points. | Can be mapped to any memory regions in the SoC common memory map except MCU M4F's I/D RAM.                           |
| 0x0084_0000                       | 0x441F_FFFF                     | Reserved region. Any transaction coming from M4F hitting this region will be gracefully terminated                                           |                                                                                                                      |
| 0x4420_0000                       | 0x4420_0FFF                     | MCU M4F core's RAT config                                                                                                                    | Other initiators access this end point using the SoC common memory map place MCU M4F's RAT config at 0x05FF_0000     |
| 0x4420_1000                       | 0x4420_13FF                     | MCU M4F core's ECC Aggregator                                                                                                                | Other initiators access this end point using the SoC common memory map place MCU M4F's ECC aggregator at 0x05FF_1000 |
| 0x4420_1400                       | 0x5FFF_FFFF                     | Reserved region. Any transaction coming from M4F hitting this region will be gracefully terminated                                           |                                                                                                                      |
| 0x6000_0000                       | 0xDFFF_FFFF                     | Any transactions hitting this address range coming from MCU M4F will go through RAT for address re-mapping before reaching other end points. | Can be mapped to any memory regions in the SoC common memory map except MCU M4F's I/D RAM.                           |
| 0xE000_0000                       | 0xE000_0FFF                     | MCU M4F core's ITM                                                                                                                           | Only visiable by MCU M4F core itself.                                                                                |
| 0xE000_1000                       | 0xE000_1FFF                     | MCU M4F core's DWT                                                                                                                           | Only visiable by MCU M4F core itself.                                                                                |
| 0xE000_2000                       | 0xE000_2FFF                     | MCU M4F core's FBP                                                                                                                           | Only visiable by MCU M4F core itself.                                                                                |
| 0xE000_E000                       | 0xE000_EFFF                     | MCU M4F core's SCS                                                                                                                           | Only visiable by MCU M4F core itself.                                                                                |
| 0xE004_2000                       | 0xE004_2FFF                     | MCU M4F core's CTI                                                                                                                           | Only visiable by MCU M4F core itself.                                                                                |
| 0xE000_E000                       | 0xE000_E4EF                     | MCU M4F core's NVIC config region                                                                                                            | Only visiable by MCU M4F core itself.                                                                                |
| 0xE00F_F000                       |                                 | MCU M4F core's ROM Table                                                                                                                     |                                                                                                                      |
| 0xE010_0000                       | 0xFFFF_FFFF                     | Any transactions hitting this address range coming from MCU M4F will go through RAT for address re-mapping before reaching other end points. |                                                                                                                      |

## 2.3.3 WKUP R5 Memory View

AM62 has one single R5 core in the wakeup domain. R5 is a native 32b processor, which R5 core itself can only generate transactions using 32b address. A dedicated RAT module is integrated for this single core R5 to allow R5 software to remap the 32b R5 address into the common 36b SoC address.

In addition, R5 core has its own TCM, which R5 core can access with its TCM with a single R5 core cycle. Those TCM memories have two sets of address, one set address is used for R5 core for a single cycle access to those TCM. The second set of address is used by other initiators outside this R5 subsystem to access those TCM. R5 core shall always uses the first set of address to access its TCM. If R5 core utilizes the second set of address to those TCM, R5 core will receives an exception, since those transactions will be routed to be terminated by sending them to the null end point.

While the SoC level address for TCM is fixed, the address used by R5 to access to its own TCM can be remapped by software. By default, AM62 puts R5's ATCM at address 0x0 and the BTCM address at 0x4101\_0000.

R5 also has one section of the region dedicated for peripheral access from address 0x2000\_0000 to 0x2FFF\_FFFF. This memory region is treated as normally memory, which can't be cached. R5 accesses this memory region through a dedicated single-issue interface, and none of the transactions accessing this memory region can be remapped by using RAT module.

R5 core accesses its own ATCM and BTCM memory directly, and there is no address remapping for those access. All the other access than ATCM, BTCM and address range 0x2000\_0000 to 0x2FFF\_FFFF from R5 core go through RAT module, which could be remapped into different address to access the rest of the SoC using the common 36b SoC memory map.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 2-1. WKUP R5 32b Address Map View (Default)

<!-- image -->

The common SoC memory map assigns R5's ATCM and BTCM to address 0x7800\_0000 and 0x7810\_0000. R5 software can optionally reprogram the its internal ATCM and BTCM address to match the address assigned by the common SoC memory map as well. Regardless where R5 puts its own ATCM and BTCM, R5 accesses its own ATCM and BTCM directly without going through RAT.

ATCM is by default disabled at address 0x0. BTCM is by default enabled and the default address for BTCM is 0x4101\_0000. The base address of VIM is at 0x2FFF\_0000 and the base address for RAT configuration is at 0x2FFE\_0000.

All the R5 transactions can go through RAT for address re-mapping function except the transactions targeted to address range 0x2000\_0000 to 0x2FFF\_FFFF and its own ATCM and BTCM. It is highly recommended only remap R5's address range from 0x8000\_0000 to 0xFFFF\_FFFF to access the target region located at the common memory map between 0x8000\_0000 and 0xF\_FFFF\_FFFF.

## 2.4 Memory Map Summary

Since different type of the processors have different memory map views, this section provides a summary on how each type of processor and initiator access various target end points within the SoC.

Table 2-9. Memory Map Summary

| Memory Region Name   | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|----------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| PSRAMECC0_RAM        | 0x00000000                                 | via RAT          | via RAT                 | via RAT                |
| PADCFG_CTRL0_CFG0    | 0x000F0000                                 | via RAT          | via RAT                 | via RAT                |

## Table 2-9. Memory Map Summary (continued)

<!-- image -->

| Memory Region Name                                    | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|-------------------------------------------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| CTRL_MMR0_CFG0                                        | 0x00100000                                 | via RAT          | via RAT                 | via RAT                |
| CBASS_DBG0_ERR                                        | 0x00200000                                 | via RAT          | via RAT                 | via RAT                |
| CBASS_INFRA1_ERR                                      | 0x00210000                                 | via RAT          | via RAT                 | via RAT                |
| CBASS_FW0_ERR                                         | 0x00220000                                 | via RAT          | via RAT                 | via RAT                |
| CBASS_IPCSS0_ERR                                      | 0x00230000                                 | via RAT          | via RAT                 | via RAT                |
| CBASS_MCASP0_ERR                                      | 0x00240000                                 | via RAT          | via RAT                 | via RAT                |
| EFUSE0                                                | 0x00300000                                 | via RAT          | via RAT                 | via RAT                |
| PBIST1                                                | 0x00310000                                 | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ PBIST                               | 0x00330000                                 | via RAT          | via RAT                 | via RAT                |
| PSC0                                                  | 0x00400000                                 | via RAT          | via RAT                 | via RAT                |
| PLLCTRL0                                              | 0x00410000                                 | via RAT          | via RAT                 | via RAT                |
| ESM0_CFG                                              | 0x00420000                                 | via RAT          | via RAT                 | via RAT                |
| DFTSS0                                                | 0x00500000                                 | via RAT          | via RAT                 | via RAT                |
| DDPA0                                                 | 0x00580000                                 | via RAT          | via RAT                 | via RAT                |
| GPIO0                                                 | 0x00600000                                 | via RAT          | via RAT                 | via RAT                |
| GPIO1                                                 | 0x00601000                                 | via RAT          | via RAT                 | via RAT                |
| PLL0_CFG                                              | 0x00680000                                 | via RAT          | via RAT                 | via RAT                |
| PSRAMECC0_ECC_AGG R                                   | 0x00700000                                 | via RAT          | via RAT                 | via RAT                |
| PSC0_REGS                                             | 0x00700400                                 | via RAT          | via RAT                 | via RAT                |
| USB0_DEBUG_TRACE_ MMR_TRACE_VBUSP_U SB2SS_DEBUG_TRACE | 0x00703000                                 | via RAT          | via RAT                 | via RAT                |
| CPSW0_ECC                                             | 0x00704000                                 | via RAT          | via RAT                 | via RAT                |
| MMCSD0_ECC_AGGR_R XMEM                                | 0x00706000                                 | via RAT          | via RAT                 | via RAT                |
| MMCSD0_ECC_AGGR_T XMEM                                | 0x00707000                                 | via RAT          | via RAT                 | via RAT                |
| MMCSD1_ECC_AGGR_R XMEM                                | 0x00708000                                 | via RAT          | via RAT                 | via RAT                |
| MMCSD1_ECC_AGGR_T XMEM                                | 0x00709000                                 | via RAT          | via RAT                 | via RAT                |
| MMCSD2_ECC_AGGR_T XMEM                                | 0x0070A000                                 | via RAT          | via RAT                 | via RAT                |
| MMCSD2_ECC_AGGR_R XMEM                                | 0x0070B000                                 | via RAT          | via RAT                 | via RAT                |
| USB1_DEBUG_TRACE_ MMR_TRACE_VBUSP_U SB2SS_DEBUG_TRACE | 0x0070C000                                 | via RAT          | via RAT                 | via RAT                |
| CSI_RX_IF0_ECC_AGGR _CFG                              | 0x0070E000                                 | via RAT          | via RAT                 | via RAT                |
| SA3_SS0_ECC_AGGR                                      | 0x00712000                                 | via RAT          | via RAT                 | via RAT                |
| FSS0_OSPI0_ECC_AGG R                                  | 0x00716000                                 | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ SS_ECC_AGGR                         | 0x00718000                                 | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE0_ECC_AGGR                      | 0x00718400                                 | via RAT          | via RAT                 | via RAT                |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Memory Region Name                        | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|-------------------------------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| COMPUTE_CLUSTER0_ CORE1_ECC_AGGR          | 0x00718800                                 | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE2_ECC_AGGR          | 0x00718C00                                 | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE3_ECC_AGGR          | 0x00719000                                 | via RAT          | via RAT                 | via RAT                |
| DCC0                                      | 0x00800000                                 | via RAT          | via RAT                 | via RAT                |
| DCC1                                      | 0x00804000                                 | via RAT          | via RAT                 | via RAT                |
| DCC2                                      | 0x00808000                                 | via RAT          | via RAT                 | via RAT                |
| DCC3                                      | 0x0080C000                                 | via RAT          | via RAT                 | via RAT                |
| DCC4                                      | 0x00810000                                 | via RAT          | via RAT                 | via RAT                |
| DCC5                                      | 0x00814000                                 | via RAT          | via RAT                 | via RAT                |
| DCC6                                      | 0x00818000                                 | via RAT          | via RAT                 | via RAT                |
| MAIN_GPIOMUX_INTRO UTER0_INTR_ROUTER_ CFG | 0x00A00000                                 | via RAT          | via RAT                 | via RAT                |
| CMP_EVENT_INTROUTE R0_INTR_ROUTER_CFG     | 0x00A30000                                 | via RAT          | via RAT                 | via RAT                |
| TIMESYNC_EVENT_ROU TER0_INTR_ROUTER_C FG  | 0x00A40000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_GTC0_GTC_CFG 0                       | 0x00A80000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_GTC0_GTC_CFG 1                       | 0x00A90000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_GTC0_GTC_CFG 2                       | 0x00AA0000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_GTC0_GTC_CFG 3                       | 0x00AB0000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_VTM0_MMR_VBU SP_CFG1                 | 0x00B00000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_VTM0_MMR_VBU SP_CFG2                 | 0x00B01000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_VTM0_ECCAGGR _CFG                    | 0x00B02000                                 | via RAT          | via RAT                 | via RAT                |
| PDMA0                                     | 0x00C00000                                 | via RAT          | via RAT                 | via RAT                |
| PDMA1                                     | 0x00C01000                                 | via RAT          | via RAT                 | via RAT                |
| GICSS0_GIC_TRANSLAT ER                    | 0x01000000                                 | via RAT          | via RAT                 | via RAT                |
| GICSS0_GIC                                | 0x01800000                                 | via RAT          | via RAT                 | via RAT                |
| TIMER0_CFG                                | 0x02400000                                 | via RAT          | via RAT                 | via RAT                |
| TIMER1_CFG                                | 0x02410000                                 | via RAT          | via RAT                 | via RAT                |
| TIMER2_CFG                                | 0x02420000                                 | via RAT          | via RAT                 | via RAT                |
| TIMER3_CFG                                | 0x02430000                                 | via RAT          | via RAT                 | via RAT                |
| TIMER4_CFG                                | 0x02440000                                 | via RAT          | via RAT                 | via RAT                |
| TIMER5_CFG                                | 0x02450000                                 | via RAT          | via RAT                 | via RAT                |
| TIMER6_CFG                                | 0x02460000                                 | via RAT          | via RAT                 | via RAT                |
| TIMER7_CFG                                | 0x02470000                                 | via RAT          | via RAT                 | via RAT                |
| UART0                                     | 0x02800000                                 | via RAT          | via RAT                 | via RAT                |

## Table 2-9. Memory Map Summary (continued)

<!-- image -->

Table 2-9. Memory Map Summary (continued)

| Memory Region Name                            | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|-----------------------------------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| UART1                                         | 0x02810000                                 | via RAT          | via RAT                 | via RAT                |
| UART2                                         | 0x02820000                                 | via RAT          | via RAT                 | via RAT                |
| UART3                                         | 0x02830000                                 | via RAT          | via RAT                 | via RAT                |
| UART4                                         | 0x02840000                                 | via RAT          | via RAT                 | via RAT                |
| UART5                                         | 0x02850000                                 | via RAT          | via RAT                 | via RAT                |
| UART6                                         | 0x02860000                                 | via RAT          | via RAT                 | via RAT                |
| MCASP0_CFG                                    | 0x02B00000                                 | via RAT          | via RAT                 | via RAT                |
| MCASP0_DMA                                    | 0x02B08000                                 | via RAT          | via RAT                 | via RAT                |
| MCASP1_CFG                                    | 0x02B10000                                 | via RAT          | via RAT                 | via RAT                |
| MCASP1_DMA                                    | 0x02B18000                                 | via RAT          | via RAT                 | via RAT                |
| MCASP2_CFG                                    | 0x02B20000                                 | via RAT          | via RAT                 | via RAT                |
| MCASP2_DMA                                    | 0x02B28000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_PSC0                                     | 0x04000000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_PLLCTRL0                                  | 0x04020000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_SAFE_ECC_AGG R0_ECC_AGGR                 | 0x04030000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_PLL0_CFG                                 | 0x04040000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_PADCFG_CTRL0 _CFG0                       | 0x04080000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_ESM0_CFG                                 | 0x04100000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_GPIO0                                     | 0x04201000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_MCU_GPIOMUX_ INTROUTER0_INTR_RO UTER_CFG | 0x04210000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_TIMEOUT0_CFG                              | 0x04300000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_TIMEOUT1_CFG                              | 0x04301000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_CTRL_MMR0_CFG 0                           | 0x04500000                                 | via RAT          | via RAT                 | via RAT                |
| WKUP_CBASS_SAFE1_E RR                         | 0x04600000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_MCAN0_ECC_AGG R                           | 0x04701000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_MCAN1_ECC_AGG R                           | 0x04702000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_ECC_AGGR0_ECC _AGGR                       | 0x04703000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_CBASS0_ERR                                | 0x04720000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_TIMER0_CFG                                | 0x04800000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_TIMER1_CFG                                | 0x04810000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_TIMER2_CFG                                | 0x04820000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_TIMER3_CFG                                | 0x04830000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_RTI0_CFG                                  | 0x04880000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_I2C0_CFG                                  | 0x04900000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_UART0                                     | 0x04A00000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_MCSPI0_CFG                                | 0x04B00000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_MCSPI1_CFG                                | 0x04B10000                                 | via RAT          | via RAT                 | via RAT                |
| MCU_DCC0                                      | 0x04C00000                                 | via RAT          | via RAT                 | via RAT                |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

Table 2-9. Memory Map Summary (continued)

| Memory Region Name                   | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access                            |
|--------------------------------------|--------------------------------------------|------------------|-------------------------|-------------------------------------------------|
| MCU_MCRC64_0_REGS                    | 0x04D00000                                 | via RAT          | via RAT                 | via RAT                                         |
| MCU_MCAN0_MSGMEM _RAM                | 0x04E00000                                 | via RAT          | via RAT                 | via RAT                                         |
| MCU_MCAN0_CFG                        | 0x04E08000                                 | via RAT          | via RAT                 | via RAT                                         |
| MCU_MCAN0_SS                         | 0x04E09000                                 | via RAT          | via RAT                 | via RAT                                         |
| MCU_MCAN1_MSGMEM _RAM                | 0x04E10000                                 | via RAT          | via RAT                 | via RAT                                         |
| MCU_MCAN1_CFG                        | 0x04E18000                                 | via RAT          | via RAT                 | via RAT                                         |
| MCU_MCAN1_SS                         | 0x04E19000                                 | via RAT          | via RAT                 | via RAT                                         |
| MCU_M4FSS0_IRAM                      | 0x05000000                                 | via RAT          | via RAT                 | No RAT configuration Address 0x0                |
| MCU_M4FSS0_DRAM                      | 0x05040000                                 | via RAT          | via RAT                 | No RAT configuration. Address 0x4_0000          |
| MCU_M4FSS0_RAT                       | 0x05FF0000                                 | via RAT          | via RAT                 | No RAT configuration. Using address 0x4420_0000 |
| MCU_M4FSS0_ECC_AG GR                 | 0x05FF1000                                 | via RAT          | via RAT                 | No RATconfiguration. Using address 0x4420_1000  |
| CPSW0_NUSS                           | 0x08000000                                 | via RAT          | via RAT                 | via RAT                                         |
| RTI0_CFG                             | 0x0E000000                                 | via RAT          | via RAT                 | via RAT                                         |
| RTI1_CFG                             | 0x0E010000                                 | via RAT          | via RAT                 | via RAT                                         |
| RTI2_CFG                             | 0x0E020000                                 | via RAT          | via RAT                 | via RAT                                         |
| RTI3_CFG                             | 0x0E030000                                 | via RAT          | via RAT                 | via RAT                                         |
| RTI15_CFG                            | 0x0E0F0000                                 | via RAT          | via RAT                 | via RAT                                         |
| DDR16SS0_REGS_SS_C FG_SSCFG          | 0x0F300000                                 | via RAT          | via RAT                 | via RAT                                         |
| DDR16SS0_CTLPHY_WR AP_CTL_CFG_CTLCFG | 0x0F308000                                 | via RAT          | via RAT                 | via RAT                                         |
| USB0_MMR_MMRVBP_U SB2SS_CFG          | 0x0F900000                                 | via RAT          | via RAT                 | via RAT                                         |
| USB0_PHY2                            | 0x0F908000                                 | via RAT          | via RAT                 | via RAT                                         |
| USB1_MMR_MMRVBP_U SB2SS_CFG          | 0x0F910000                                 | via RAT          | via RAT                 | via RAT                                         |
| USB1_PHY2                            | 0x0F918000                                 | via RAT          | via RAT                 | via RAT                                         |
| USB0_ECC_AGGR                        | 0x0F980000                                 | via RAT          | via RAT                 | via RAT                                         |
| USB1_ECC_AGGR                        | 0x0F990000                                 | via RAT          | via RAT                 | via RAT                                         |
| MMCSD1_CTL_CFG                       | 0x0FA00000                                 | via RAT          | via RAT                 | via RAT                                         |
| MMCSD1_SS_CFG                        | 0x0FA08000                                 | via RAT          | via RAT                 | via RAT                                         |
| MMCSD0_CTL_CFG                       | 0x0FA10000                                 | via RAT          | via RAT                 | via RAT                                         |
| MMCSD0_SS_CFG                        | 0x0FA18000                                 | via RAT          | via RAT                 | via RAT                                         |
| MMCSD2_CTL_CFG                       | 0x0FA20000                                 | via RAT          | via RAT                 | via RAT                                         |
| MMCSD2_SS_CFG                        | 0x0FA28000                                 | via RAT          | via RAT                 | via RAT                                         |
| FSS0_CFG                             | 0x0FC00000                                 | via RAT          | via RAT                 | via RAT                                         |
| FSS0_FSAS_CFG                        | 0x0FC10000                                 | via RAT          | via RAT                 | via RAT                                         |
| FSS0_OTFA_CFG                        | 0x0FC20000                                 | via RAT          | via RAT                 | via RAT                                         |
| FSS0_OSPI0_CTRL                      | 0x0FC40000                                 | via RAT          | via RAT                 | via RAT                                         |
| FSS0_OSPI0_SS_CFG                    | 0x0FC44000                                 | via RAT          | via RAT                 | via RAT                                         |

Table 2-9. Memory Map Summary (continued)

| Memory Region Name    | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access               | How MCU MCUSS access   |
|-----------------------|--------------------------------------------|------------------|-------------------------------------|------------------------|
| GPU0_RGX_CR           | 0x0FD00000                                 | via RAT          | via RAT                             | via RAT                |
| I2C0_CFG              | 0x20000000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| I2C1_CFG              | 0x20010000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| I2C2_CFG              | 0x20020000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| I2C3_CFG              | 0x20030000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| MCSPI0_CFG            | 0x20100000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| MCSPI1_CFG            | 0x20110000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| MCSPI2_CFG            | 0x20120000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| CBASS_MISC_PERI0_ER R | 0x201F0000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| MCAN0_SS              | 0x20700000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| MCAN0_CFG             | 0x20701000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| MCAN0_MSGMEM_RAM      | 0x20708000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| EPWM0_EPWM            | 0x23000000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| EPWM1_EPWM            | 0x23010000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| EPWM2_EPWM            | 0x23020000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| ECAP0_CTL_STS         | 0x23100000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| ECAP1_CTL_STS         | 0x23110000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| ECAP2_CTL_STS         | 0x23120000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| EQEP0_REG             | 0x23200000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| EQEP1_REG             | 0x23210000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| EQEP2_REG             | 0x23220000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| MCAN0_ECC_AGGR        | 0x24018000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| ELM0                  | 0x25010000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| MAILBOX0_REGS0        | 0x29000000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| SPINLOCK0             | 0x2A000000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| WKUP_RTI0_CFG         | 0x2B000000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |

<!-- image -->

<!-- image -->

Table 2-9. Memory Map Summary (continued)

| Memory Region Name                          | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access               | How MCU MCUSS access   |
|---------------------------------------------|--------------------------------------------|------------------|-------------------------------------|------------------------|
| WKUP_TIMER0_CFG                             | 0x2B100000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| WKUP_TIMER1_CFG                             | 0x2B110000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| WKUP_RTCSS0_RTC                             | 0x2B1F0000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| WKUP_I2C0_CFG                               | 0x2B200000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| WKUP_UART0                                  | 0x2B300000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| WKUP_CBASS0_ERR                             | 0x2B400000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| WKUP_PBIST0                                 | 0x2B500000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| WKUP_ECC_AGGR0_EC C_AGGR                    | 0x2B600000                                 | via RAT          | No RAT configuration for wkup R5FSS | via RAT                |
| ICSSM0_DRAM0_SLV_R AM                       | 0x30040000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_DRAM1_SLV_R AM                       | 0x30042000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_RAT_SLICE0_C FG                      | 0x30048000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_RAT_SLICE1_C FG                      | 0x30049000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_RAM_SLV_RAM                          | 0x30050000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_ICSS_INT C_INTC_SLV              | 0x30060000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_PDSP0_IR AM                      | 0x30062000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_PDSP0_IR AM_DEBUG                | 0x30062400                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_PDSP1_IR AM                      | 0x30064000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_PDSP1_IR AM_DEBUG                | 0x30064400                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_PROT_SL V                        | 0x30064C00                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_CFG_SLV                          | 0x30066000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_ICSS_UAR T_UART_SLV              | 0x30068000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_IEP0                                 | 0x3006E000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_ICSS_ECA P0_ECAP_SLV             | 0x30070000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_MII_RT_P R1_MII_RT_CFG           | 0x30072000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_MDIO_V1P 7_MDIO                  | 0x30072400                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_MII_RT_P R1_MII_RT_G_CFG_REG S_G | 0x30073000                                 | via RAT          | via RAT                             | via RAT                |
| ICSSM0_PR1_PDSP0_IR AM_RAM                  | 0x30074000                                 | via RAT          | via RAT                             | via RAT                |

## Table 2-9. Memory Map Summary (continued)

<!-- image -->

| Memory Region Name                                   | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|------------------------------------------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| ICSSM0_PR1_PDSP1_IR AM_RAM                           | 0x30078000                                 | via RAT          | via RAT                 | via RAT                |
| CSI_RX_IF0_CP_INTD_C FG_INTD_CFG                     | 0x30100000                                 | via RAT          | via RAT                 | via RAT                |
| CSI_RX_IF0_VBUS2APB _WRAP_VBUSP_APB_C SI2RX          | 0x30101000                                 | via RAT          | via RAT                 | via RAT                |
| CSI_RX_IF0_RX_SHIM_V BUSP_MMR_CSI2RXIF               | 0x30102000                                 | via RAT          | via RAT                 | via RAT                |
| DPHY_RX0_VBUS2APB_ WRAP_VBUSP_K3_DPH Y_RX            | 0x30110000                                 | via RAT          | via RAT                 | via RAT                |
| DPHY_RX0_MMR_SLV_K 3_DPHY_WRAP                       | 0x30111000                                 | via RAT          | via RAT                 | via RAT                |
| DSS0_COMMON                                          | 0x30200000                                 | via RAT          | via RAT                 | via RAT                |
| DSS0_COMMON1                                         | 0x30201000                                 | via RAT          | via RAT                 | via RAT                |
| DSS0_VIDL1                                           | 0x30202000                                 | via RAT          | via RAT                 | via RAT                |
| DSS0_VID                                             | 0x30206000                                 | via RAT          | via RAT                 | via RAT                |
| DSS0_OVR1                                            | 0x30207000                                 | via RAT          | via RAT                 | via RAT                |
| DSS0_OVR2                                            | 0x30208000                                 | via RAT          | via RAT                 | via RAT                |
| DSS0_VP1                                             | 0x3020A000                                 | via RAT          | via RAT                 | via RAT                |
| DSS0_VP2                                             | 0x3020B000                                 | via RAT          | via RAT                 | via RAT                |
| MCRC64_0_REGS                                        | 0x30300000                                 | via RAT          | via RAT                 | via RAT                |
| GPU_WS_BW_LIMITER3 _REGS                             | 0x30400000                                 | via RAT          | via RAT                 | via RAT                |
| GPU_RS_BW_LIMITER2_ REGS                             | 0x30401000                                 | via RAT          | via RAT                 | via RAT                |
| A53_WS_BW_LIMITER1_ REGS                             | 0x30402000                                 | via RAT          | via RAT                 | via RAT                |
| A53_RS_BW_LIMITER0_ REGS                             | 0x30403000                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_CAP     | 0x31000000                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_OPER    | 0x31000020                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_PORT    | 0x31000420                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_RUNTIME | 0x31000440                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_INTR    | 0x31000460                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_DB      | 0x31000560                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_EXTCAP  | 0x31000960                                 | via RAT          | via RAT                 | via RAT                |

<!-- image -->

[www.ti.com www.ti.com www.ti.com](https://www.ti.com/)

Table 2-9. Memory Map Summary (continued)

| Memory Region Name                                       | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|----------------------------------------------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_SUPPRTCA P2 | 0x31000970                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_SUPPRTCA P3 | 0x31000980                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_GBL         | 0x3100C100                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_DEV         | 0x3100C700                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_LINK        | 0x3100D000                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_DEBUG       | 0x3100D800                                 | via RAT          | via RAT                 | via RAT                |
| USB0_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_DEBUG_RA M0 | 0x31040000                                 | via RAT          | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_CAP         | 0x31100000                                 | via RAT          | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_OPER        | 0x31100020                                 | via RAT          | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_PORT        | 0x31100420                                 | via RAT          | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_RUNTIME     | 0x31100440                                 | via RAT          | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_INTR        | 0x31100460                                 | via RAT          | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_DB          | 0x31100560                                 | via RAT          | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_EXTCAP      | 0x31100960                                 | via RAT          | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_SUPPRTCA P2 | 0x31100970                                 | via RAT          | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_SUPPRTCA P3 | 0x31100980                                 | via RAT          | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_GBL         | 0x3110C100                                 | via RAT          | via RAT                 | via RAT                |

<!-- image -->

Table 2-9. Memory Map Summary (continued)

| Memory Region Name                                       | Address used by A53 and other initiators   | How HSM access                    | How wkup R5FSS access   | How MCU MCUSS access   |
|----------------------------------------------------------|--------------------------------------------|-----------------------------------|-------------------------|------------------------|
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_DEV         | 0x3110C700                                 | via RAT                           | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_LINK        | 0x3110D000                                 | via RAT                           | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_DEBUG       | 0x3110D800                                 | via RAT                           | via RAT                 | via RAT                |
| USB1_VBP2AHB_WRAP_ CONTROLLER_VBP_US B3_CORE_DEBUG_RA M0 | 0x31140000                                 | via RAT                           | via RAT                 | via RAT                |
| CBASS0_ERR                                               | 0x3A000000                                 | via RAT                           | via RAT                 | via RAT                |
| GPMC0_CFG                                                | 0x3B000000                                 | via RAT                           | via RAT                 | via RAT                |
| R5FSS0_EVNT_BUS_VB USP_MMRS                              | 0x3C018000                                 | via RAT                           | via RAT                 | via RAT                |
| PSRAMECC_16K0_ECC_ AGGR                                  | 0x3F001000                                 | via RAT                           | via RAT                 | via RAT                |
| GICSS0_REGS                                              | 0x3F004000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_ECCAGGR                                           | 0x3F005000                                 | via RAT                           | via RAT                 | via RAT                |
| ICSSM0_ECC_AGGR                                          | 0x3F00C000                                 | via RAT                           | via RAT                 | via RAT                |
| R5FSS0_CORE0_ECC_A GGR                                   | 0x3F00D000                                 | via RAT                           | via RAT                 | via RAT                |
| ECC_AGGR0_ECC_AGG R                                      | 0x3F00F000                                 | via RAT                           | via RAT                 | via RAT                |
| CBASS_CENTRAL2_ERR                                       | 0x3F012000                                 | via RAT                           | via RAT                 | via RAT                |
| PBIST0                                                   | 0x3F110000                                 | via RAT                           | via RAT                 | via RAT                |
| SA3_SS0_REGS                                             | 0x40900000                                 | via RAT                           | via RAT                 | via RAT                |
| SA3_SS0_MMRA                                             | 0x40901000                                 | via RAT                           | via RAT                 | via RAT                |
| SA3_SS0_EIP_76                                           | 0x40910000                                 | via RAT                           | via RAT                 | via RAT                |
| SA3_SS0_EIP_29T2                                         | 0x40920000                                 | via RAT                           | via RAT                 | via RAT                |
| DEBUGSS0_SYS                                             | 0x41000000                                 | via RAT                           | via RAT                 | via RAT                |
| WKUP_ROM0                                                | 0x41800000                                 | via RAT                           | via RAT                 | via RAT                |
| STM0_STIMULUS                                            | 0x42000000                                 | via RAT                           | via RAT                 | via RAT                |
| WKUP_CTRL_MMR0_CF G0                                     | 0x43000000                                 | via RAT                           | via RAT                 | via RAT                |
| SA3_SS0_SEC_PROXY_ SRC_TARGET_DATA                       | 0x43600000                                 | via RAT                           | via RAT                 | via RAT                |
| SA3_SS0_ECCAGGR_CF G                                     | 0x43702000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_PSILCFG_CFG _PROXY                               | 0x44801000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_PSILSS_CFG_ MMRS                                 | 0x44802000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_IPCSS_SEC_P ROXY_CFG_MMRS                        | 0x44804000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_IPCSS_RINGA CC_CFG_GCFG                          | 0x44805000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_INTAGGR_CF G                                     | 0x44808000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |

<!-- image -->

Table 2-9. Memory Map Summary (continued)

| Memory Region Name                | Address used by A53 and other initiators   | How HSM access                    | How wkup R5FSS access   | How MCU MCUSS access   |
|-----------------------------------|--------------------------------------------|-----------------------------------|-------------------------|------------------------|
| SA3_SS0_INTAGGR_CF G_IMAP         | 0x44809000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_INTAGGR_CF G_MCAST        | 0x4480A000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_INTAGGR_CF G_GCNTCFG      | 0x4480B000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_INTAGGR_CF G_INTR         | 0x44810000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_INTAGGR_CF G_GCNTRTI      | 0x44820000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_INTAGGR_CF G_UNMAP        | 0x44840000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_IPCSS_SEC_P ROXY_CFG_SCFG | 0x44860000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_IPCSS_SEC_P ROXY_CFG_RT   | 0x44880000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_IPCSS_RINGA CC_CFG        | 0x448C0000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_PKTDMA_CFG _GCFG          | 0x44910000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_PKTDMA_CFG _RFLOW         | 0x44911000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_PKTDMA_CFG _RCHAN         | 0x44912000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_PKTDMA_CFG _TCHAN         | 0x44913000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_PKTDMA_CFG _RCHANRT       | 0x44914000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_PKTDMA_CFG _TCHANRT       | 0x44918000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_PKTDMA_CFG _RING          | 0x4491A000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_PKTDMA_CFG _RINGRT        | 0x44940000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| SA3_SS0_IPCSS_RINGA CC_CFG_RT     | 0x44C00000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| CBASS0_FW                         | 0x45000000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| WKUP_CBASS0_FW                    | 0x45008000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| CBASS_CENTRAL2_FW                 | 0x45010000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| PSC0_FW                           | 0x45020000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| CBASS_IPCSS0_FW                   | 0x45028000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| CBASS_CENTRAL2_ISC                | 0x45804000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| DMASS0_PKTDMA_CRE D               | 0x45810000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| DMASS0_BCDMA_CRED                 | 0x45812000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |

<!-- image -->

Table 2-9. Memory Map Summary (continued)

| Memory Region Name       | Address used by A53 and other initiators   | How HSM access                    | How wkup R5FSS access   | How MCU MCUSS access   |
|--------------------------|--------------------------------------------|-----------------------------------|-------------------------|------------------------|
| WKUP_CBASS0_ISC          | 0x45814000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| MCU_CBASS0_ISC           | 0x45818000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| CBASS0_ISC               | 0x45820000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| MAIN_SEC_MMR0_CFG2       | 0x45900000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| WKUP_WKUP_SEC_MM R0_CFG2 | 0x45920000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| MAIN_SEC_MMR0_CFG0       | 0x45A00000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| WKUP_WKUP_SEC_MM R0_CFG0 | 0x45A20000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| CBASS_IPCSS0_GLB         | 0x45B01000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| MCU_CBASS0_GLB           | 0x45B02000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| WKUP_CBASS0_GLB          | 0x45B03000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| CBASS_CENTRAL2_GLB       | 0x45B04000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| CBASS0_GLB               | 0x45B08000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| PSC0_GLB                 | 0x45B09000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| CBASS_CENTRAL2_QO S      | 0x45D04000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| WKUP_CBASS0_QOS          | 0x45D14000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| MCU_CBASS0_QOS           | 0x45D18000                                 | No RAT configuration for HSM core | via RAT                 | via RAT                |
| CBASS0_QOS               | 0x45D20000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_INTAGGR_INT R     | 0x48000000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_INTAGGR_IMA P     | 0x48100000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_INTAGGR_CFG       | 0x48110000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_INTAGGR_L2G       | 0x48120000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_PSILCFG_PRO XY    | 0x48130000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_PSILSS_MMRS       | 0x48140000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_INTAGGR_UN MAP    | 0x48180000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_INTAGGR_MC AST    | 0x48210000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_INTAGGR_GC NTCFG  | 0x48220000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_ETLSW_MMRS        | 0x48230000                                 | via RAT                           | via RAT                 | via RAT                |
| DMASS0_RINGACC_GC FG     | 0x48240000                                 | via RAT                           | via RAT                 | via RAT                |

<!-- image -->

| Memory Region Name                | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access        | How MCU MCUSS access   |
|-----------------------------------|--------------------------------------------|------------------|------------------------------|------------------------|
| DMASS0_SEC_PROXY_ MMRS            | 0x48250000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_BCDMA_BCHA N               | 0x48420000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_PKTDMA_RFL OW              | 0x48430000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_PKTDMA_TCH AN              | 0x484A0000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_BCDMA_TCHA N               | 0x484A4000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_PKTDMA_RCH AN              | 0x484C0000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_BCDMA_RCHA N               | 0x484C2000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_PKTDMA_GCF G               | 0x485C0000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_BCDMA_GCFG                 | 0x485C0100                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_PKTDMA_RING                | 0x485E0000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_BCDMA_RING                 | 0x48600000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_RINGACC_RT                 | 0x49000000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_RINGACC_CF G               | 0x49800000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_INTAGGR_GC NTRTI           | 0x4A000000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_SEC_PROXY_ SCFG            | 0x4A400000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_SEC_PROXY_ RT              | 0x4A600000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_PKTDMA_RCH ANRT            | 0x4A800000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_BCDMA_RCHA NRT             | 0x4A820000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_PKTDMA_TCH ANRT            | 0x4AA00000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_BCDMA_TCHA NRT             | 0x4AA40000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_PKTDMA_RING RT             | 0x4B800000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_BCDMA_RING RT              | 0x4BC00000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_BCDMA_BCHA NRT             | 0x4C000000                                 | via RAT          | via RAT                      | via RAT                |
| DMASS0_SEC_PROXY_ SRC_TARGET_DATA | 0x4D000000                                 | via RAT          | via RAT                      | via RAT                |
| GPMC0_DATA                        | 0x50000000                                 | via RAT          | via RAT                      | via RAT                |
| FSS0_DAT_REG1                     | 0x60000000                                 | via RAT          | via RAT                      | via RAT                |
| PSRAMECC_16K0_RAM                 | 0x70000000                                 | via RAT          | via RAT                      | via RAT                |
| R5FSS0_CORE0_ICACH E              | 0x74000000                                 | via RAT          | Not accessible by wkup R5FSS | via RAT                |
| R5FSS0_CORE0_DCACH E              | 0x74800000                                 | via RAT          | Not accessible by wkup R5FSS | via RAT                |

## Table 2-9. Memory Map Summary (continued)

<!-- image -->

Table 2-9. Memory Map Summary (continued)

| Memory Region Name           | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access                                                                                                  | How MCU MCUSS access   |
|------------------------------|--------------------------------------------|------------------|------------------------------------------------------------------------------------------------------------------------|------------------------|
| R5FSS0_CORE0_ATCM            | 0x78000000                                 | via RAT          | No RAT config is needed. By default ATCM is located at 0x0. It can be remapped to a different memory location.         | via RAT                |
| R5FSS0_CORE0_BTCM            | 0x78100000                                 | via RAT          | No RAT config is needed. By default BTCM is located at 0x4101_0000. It can be remapped to a different memory location. | via RAT                |
| DDR16SS0_SDRAM               | 0x80000000                                 | via RAT          | via RAT                                                                                                                | via RAT                |
| FSS0_DAT_REG0                | 0x400000000                                | via RAT          | via RAT                                                                                                                | via RAT                |
| FSS0_DAT_REG3                | 0x500000000                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_ROM _TABLE_0_0 | 0x700000000                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_RES V0_0       | 0x700001000                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_CFG AP0        | 0x700002000                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_APB AP0        | 0x700002100                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_AXIA P0        | 0x700002200                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_PWR AP0        | 0x700002300                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_PVIE W0        | 0x700002400                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_JTA GAP0       | 0x700002500                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_SEC AP0        | 0x700002600                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_COR TEX0_CFG0  | 0x700002700                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_COR TEX1_CFG0  | 0x700002800                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_COR TEX2_CFG0  | 0x700002900                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_COR TEX3_CFG0  | 0x700002A00                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_COR TEX4_CFG0  | 0x700002B00                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_COR TEX5_CFG0  | 0x700002C00                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_COR TEX6_CFG0  | 0x700002D00                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_COR TEX7_CFG0  | 0x700002E00                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_COR TEX8_CFG0  | 0x700002F00                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_RES V1_0       | 0x700003000                                | via RAT          | via RAT                                                                                                                | via RAT                |
| DEBUGSS_WRAP0_RES V2_0       | 0x700004000                                | via RAT          | via RAT                                                                                                                | via RAT                |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Memory Region Name           | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|------------------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| DEBUGSS_WRAP0_ROM _TABLE_1_0 | 0x720000000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_CSC TI0        | 0x720001000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_DRM 0          | 0x720002000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_RES V3_0       | 0x720003000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_CST PIU0       | 0x720004000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_CTF 0          | 0x720005000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_RES V4_0       | 0x720006000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ SS_ROM     | 0x730000000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_EXT _APB0      | 0x730000000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE0_DBG  | 0x730010000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE0_CTI  | 0x730020000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE0_PMU  | 0x730030000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE0_ETM  | 0x730040000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE1_DBG  | 0x730110000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE1_PMU  | 0x730120000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE1_ETM  | 0x730130000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE1_CTI  | 0x730140000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE2_DBG  | 0x730210000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE2_PMU  | 0x730220000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE2_ETM  | 0x730230000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE2_CTI  | 0x730240000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE3_DBG  | 0x730310000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE3_PMU  | 0x730320000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE3_ETM  | 0x730330000                                | via RAT          | via RAT                 | via RAT                |
| COMPUTE_CLUSTER0_ CORE3_CTI  | 0x730340000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ROM                 | 0x73C020000                                | via RAT          | via RAT                 | via RAT                |

## Table 2-9. Memory Map Summary (continued)

<!-- image -->

Table 2-9. Memory Map Summary (continued)

| Memory Region Name                                | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|---------------------------------------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| DEBUGSS0_CTSET2_W RAP_CFG_CTSET2_CFG              | 0x73C022000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ATB_REPLI CATOR_CFG_CXATBRE PLICATOR_CFG | 0x73C024000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_TBR_VBUS P_WRAP_TBR_CFG_TB R_CFG         | 0x73C025000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ARM_CTI_0 _CFG_CSCTI_CFG                 | 0x73C026000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ARM_CTI_1 _CFG_CSCTI_CFG                 | 0x73C028000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ARM_CTI_2 _CFG_CSCTI_CFG                 | 0x73C029000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ARM_CTI_3 _CFG_CSCTI_CFG                 | 0x73C02A000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ARM_CTI_4 _CFG_CSCTI_CFG                 | 0x73C02B000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ARM_CTI_5 _CFG_CSCTI_CFG                 | 0x73C02C000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ARM_CTI_6 _CFG_CSCTI_CFG                 | 0x73C02D000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ARM_CTI_7 _CFG_CSCTI_CFG                 | 0x73C02E000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS0_ARM_CTI_8 _CFG_CSCTI_CFG                 | 0x73C02F000                                | via RAT          | via RAT                 | via RAT                |
| STM0_CXSTM                                        | 0x73D200000                                | via RAT          | via RAT                 | via RAT                |
| STM0_CTI_CSCTI                                    | 0x73D201000                                | via RAT          | via RAT                 | via RAT                |
| DBGSUSPENDROUTER0 _INTR_ROUTER_CFG                | 0x73D300000                                | via RAT          | via RAT                 | via RAT                |
| 0                                                 | 0x73D400000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MMR                                    | 0x73E100000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_STP2ATB _CFG                           | 0x73E100100                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM0                                   | 0x73E120000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM1                                   | 0x73E121000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM2                                   | 0x73E122000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM3                                   | 0x73E123000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM4                                   | 0x73E124000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM5                                   | 0x73E125000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM6                                   | 0x73E126000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM7                                   | 0x73E127000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM8                                   | 0x73E128000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM9                                   | 0x73E129000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM10                                  | 0x73E12A000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM11                                  | 0x73E12B000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM12                                  | 0x73E12C000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM13                                  | 0x73E12D000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM14                                  | 0x73E12E000                                | via RAT          | via RAT                 | via RAT                |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

Table 2-9. Memory Map Summary (continued)

| Memory Region Name                | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|-----------------------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| CPT2_AGGR0_MEM15                  | 0x73E12F000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM16                  | 0x73E130000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM17                  | 0x73E131000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM18                  | 0x73E132000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM19                  | 0x73E133000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM20                  | 0x73E134000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM21                  | 0x73E135000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM22                  | 0x73E136000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM23                  | 0x73E137000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM24                  | 0x73E138000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM25                  | 0x73E139000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM26                  | 0x73E13A000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM27                  | 0x73E13B000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM28                  | 0x73E13C000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM29                  | 0x73E13D000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM30                  | 0x73E13E000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR0_MEM31                  | 0x73E13F000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MMR                    | 0x73E140000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_STP2ATB _CFG           | 0x73E140100                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM0                   | 0x73E160000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM1                   | 0x73E161000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM2                   | 0x73E162000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM3                   | 0x73E163000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM4                   | 0x73E164000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM5                   | 0x73E165000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM6                   | 0x73E166000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM7                   | 0x73E167000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM8                   | 0x73E168000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM9                   | 0x73E169000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM10                  | 0x73E16A000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM11                  | 0x73E16B000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM12                  | 0x73E16C000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM13                  | 0x73E16D000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM14                  | 0x73E16E000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM15                  | 0x73E16F000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM16                  | 0x73E170000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM17                  | 0x73E171000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM18                  | 0x73E172000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM19                  | 0x73E173000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM20                  | 0x73E174000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM21                  | 0x73E175000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM22                  | 0x73E176000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM23 CPT2_AGGR1_MEM24 | 0x73E177000 0x73E178000                    | via RAT          | via RAT via RAT         | via RAT via            |
|                                   |                                            | via RAT          |                         | RAT                    |

<!-- image -->

Table 2-9. Memory Map Summary (continued)

| Memory Region Name           | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|------------------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| CPT2_AGGR1_MEM25             | 0x73E179000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM26             | 0x73E17A000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM27             | 0x73E17B000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM28             | 0x73E17C000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM29             | 0x73E17D000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM30             | 0x73E17E000                                | via RAT          | via RAT                 | via RAT                |
| CPT2_AGGR1_MEM31             | 0x73E17F000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_ROM _TABLE_0_1 | 0x740000000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_RES V0_1       | 0x740001000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_CFG AP1        | 0x740002000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_APB AP1        | 0x740002100                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_AXIA P1        | 0x740002200                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_PWR AP1        | 0x740002300                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_PVIE W1        | 0x740002400                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_JTA GAP1       | 0x740002500                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_SEC AP1        | 0x740002600                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_COR TEX0_CFG1  | 0x740002700                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_COR TEX1_CFG1  | 0x740002800                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_COR TEX2_CFG1  | 0x740002900                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_COR TEX3_CFG1  | 0x740002A00                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_COR TEX4_CFG1  | 0x740002B00                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_COR TEX5_CFG1  | 0x740002C00                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_COR TEX6_CFG1  | 0x740002D00                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_COR TEX7_CFG1  | 0x740002E00                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_COR TEX8_CFG1  | 0x740002F00                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_RES V1_1       | 0x740003000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_RES V2_1       | 0x740004000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_ROM _TABLE_1_1 | 0x760000000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_CSC TI1        | 0x760001000                                | via RAT          | via RAT                 | via RAT                |

<!-- image -->

| Memory Region Name      | Address used by A53 and other initiators   | How HSM access   | How wkup R5FSS access   | How MCU MCUSS access   |
|-------------------------|--------------------------------------------|------------------|-------------------------|------------------------|
| DEBUGSS_WRAP0_DRM 1     | 0x760002000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_RES V3_1  | 0x760003000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_CST PIU1  | 0x760004000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_CTF 1     | 0x760005000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_RES V4_1  | 0x760006000                                | via RAT          | via RAT                 | via RAT                |
| DEBUGSS_WRAP0_EXT _APB1 | 0x770000000                                | via RAT          | via RAT                 | via RAT                |
| DDR16SS0_SDRAM          | 0x880000000                                | via RAT          | via RAT                 | via RAT                |
| DDR16SS0_SDRAM          | 0x900000000                                | via RAT          | via RAT                 | via RAT                |

## 2.5 MMU Optimization Note

The SoC memory map is constructed to enable using a larger MMU page to be 64KB and above. The system resource which can be owned by each individual software process is put at 64KB aligned memory boundary to provide the isolation among processes through MMU. Most of the simple end point peripherals are put at 64KB boundary for this purpose. The following are a few exceptions.

The debugSS\_wrap contains multiple small mregions than 64KB. The main use case is to have a single SW process will own debug configuration.

GPIO modules are another exception. Each LVCMOS pin for SoC can be configured as a GPIO pin. Currently each GPIO module can provide up to 144 GPIO pins. The main domain and wkupmcu domain have separate LVCMOS IO control. In the main domain, it requires two GPIO modules to cover all the LVCMOS pins. These two GPIO modules are treated as a single entity from software point of view and these two GPIO modules are put at 4KB boundary instead of 64KB.

On the mcu domain, only one GPIO module needed to cover all the LVCMOS pins.

SoC also contains multiple DCC modules, and they are put at back to back on the memory map instead of spacing out at 64KB boundary. The reason is that DCC modules should be owned by a single safety processor.

Firewall and Initiator Secure Control(ISC) configurations are not on 64KB boundary. The configuration for those three items is at 1KB boundary, since the security initiator owns the configuration for them. QoS block is also put at 1KB boundary instead of 64KB, since the device manager owns the configuration of the QoS block.

Table 2-9. Memory Map Summary (continued)