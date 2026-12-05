<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.14 Timer Modules

## 4.14.1 Global Timebase Counter (GTC)

This section contains the integration details for the GTC module on this device. For Further information, see the Global Timebase Counter (GTC) section of the Peripherals chapter

## 4.14.1.1 GTC Unsupported Features

The following features are not supported on this family of devices:

- There are no unsupported features

## 4.14.1.2 GTC Integration

## Table 4-231. GTC Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| WKUP_GTC0  |        |       | ✓      |

## Table 4-232. Clock Integration for GTC

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                     | Description   |
|-------------------|----------------------|--------------------------|---------------------------------------------|---------------|
| WKUP_GTC0         | FCLK                 | MAIN_PLL2_HSDIV5_ CLKOUT | WKUP_CTRL_MMR_C FG0_WKUP_GTC_CL KSEL[2:0]=0 | None          |
| WKUP_GTC0         | FCLK                 | MAIN_PLL0_HSDIV6_ CLKOUT | WKUP_CTRL_MMR_C FG0_WKUP_GTC_CL KSEL[2:0]=1 | None          |
| WKUP_GTC0         | FCLK                 | CP_GEMAC_CPTS_R EF_CLK   | WKUP_CTRL_MMR_C FG0_WKUP_GTC_CL KSEL[2:0]=2 | None          |
| WKUP_GTC0         | FCLK                 | MCU_EXT_REFCLK0          | WKUP_CTRL_MMR_C FG0_WKUP_GTC_CL KSEL[2:0]=4 | None          |
| WKUP_GTC0         | FCLK                 | EXT_REFCLK1              | WKUP_CTRL_MMR_C FG0_WKUP_GTC_CL KSEL[2:0]=5 | None          |
| WKUP_GTC0         | FCLK                 | MCU_SYSCLK0              | WKUP_CTRL_MMR_C FG0_WKUP_GTC_CL KSEL[2:0]=6 | None          |
| WKUP_GTC0         | FCLK                 | MAIN_SYSCLK0             | WKUP_CTRL_MMR_C FG0_WKUP_GTC_CL KSEL[2:0]=7 | None          |
| WKUP_GTC0         | ICLK                 | DM_CLK/4                 |                                             | None          |

## Table 4-233. Hardware Requests for GTC

| Module Instance   | Module Interrupt Signal     | Destination Interrupt Input   | Destination             | Description                 | Type   |
|-------------------|-----------------------------|-------------------------------|-------------------------|-----------------------------|--------|
| WKUP_GTC0         | WKUP_GTC0_gtc_pu sh_event_0 | TIMESYNC_EVENT_ ROUTER0_in_11 | TIMESYNC_EVENT_ ROUTER0 | WKUP_GTC0 interrupt request | pulse  |

## 4.14.2 Real Time Interrupt (RTI)

This section contains the integration details for the RTI module on this device. For Further information, see the Real Time Interrupt (RTI) section of the Peripherals chapter

## 4.14.2.1 RTI Unsupported Features

The following features are not supported on this family of devices:

- Analog watchdog timer
- External clock supervision
- Periodic Interrupt
- Timestamp (Capture Registers)

## 4.14.2.2 Module Allocations

Table 4-234. RTI Modules Allocation within Device Domains

| Instance   | Domain   | Domain   | Domain   |
|------------|----------|----------|----------|
| Instance   | WKUP     | MCU      | Main     |
| RTI4       |          |          | ✓        |
| RTI0       |          |          | ✓        |
| RTI1       |          |          | ✓        |
| RTI2       |          |          | ✓        |
| RTI3       |          |          | ✓        |
| MCU_RTI0   |          | ✓        |          |
| WKUP_RTI0  | ✓        |          |          |

## 4.14.2.3 Resets, Interrupts, and Clocks

## Table 4-235. RTI Integration Attributes

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controllable   | dependences         |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|----------------|---------------------|
| MCU_RTI0          | WKUP_PSC0                | PD_M4F         | LPSC_MCU_M 4F   |       6 | OFF       | YES            | LPSC_MCU_C OMMON    |
| RTI0              | PSC0_PSC_0               | PD_A53_0       | LPSC_A53_0      |      45 | OFF       | YES            | LPSC_A53_CL USTER_0 |
| RTI1              | PSC0_PSC_0               | PD_A53_1       | LPSC_A53_1      |      46 | OFF       | YES            | LPSC_A53_CL USTER_0 |
| RTI15             | PSC0_PSC_0               | PD_GPU         | LPSC_GPU        |      49 | OFF       | YES            | LPSC_MAIN_IP        |
| RTI2              | PSC0_PSC_0               | PD_A53_2       | LPSC_A53_2      |      47 | OFF       | YES            | LPSC_A53_CL USTER_0 |
| RTI3              | PSC0_PSC_0               | PD_A53_3       | LPSC_A53_3      |      48 | OFF       | YES            | LPSC_A53_CL USTER_0 |
| WKUP_RTI0         | PSC0_PSC_0               | GP_CORE_CT L   | LPSC_MAIN_D M   |       1 | OFF       | YES            | LPSC_MAIN_A LWAYSON |

## Table 4-236. RTI Resets

| Module Instance   | Source     | Description    |
|-------------------|------------|----------------|
| MCU_RTI0          | WKUP_PSC0  | MCU_RTI0 reset |
| RTI0              | PSC0_PSC_0 | RTI0 reset     |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Source     | Description     |
|-------------------|------------|-----------------|
| RTI1              | PSC0_PSC_0 | RTI1 reset      |
| RTI15             | PSC0_PSC_0 | RTI15 reset     |
| RTI2              | PSC0_PSC_0 | RTI2 reset      |
| RTI3              | PSC0_PSC_0 | RTI3 reset      |
| WKUP_RTI0         | PSC0_PSC_0 | WKUP_RTI0 reset |

## Table 4-236. RTI Resets (continued)

Table 4-237. RTI Hardware Requests

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input     | Destination       | Description                | Type   |
|-------------------|---------------------------|---------------------------------|-------------------|----------------------------|--------|
| MCU_RTI0          | MCU_RTI0_intr_wwd _0      | MCU_M4FSS0_COR E0_nvic_IN_19    | MCU_M4FSS0_COR E0 | MCU_RTI0 interrupt request | pulse  |
| MCU_RTI0          | MCU_RTI0_intr_wwd _0      | WKUP_ESM0_esm_p ls_event0_IN_85 | WKUP_ESM0         | MCU_RTI0 interrupt request | pulse  |
| MCU_RTI0          | MCU_RTI0_intr_wwd _0      | WKUP_ESM0_esm_p ls_event1_IN_85 | WKUP_ESM0         | MCU_RTI0 interrupt request | pulse  |
| MCU_RTI0          | MCU_RTI0_intr_wwd _0      | WKUP_ESM0_esm_p ls_event2_IN_85 | WKUP_ESM0         | MCU_RTI0 interrupt request | pulse  |
| RTI0              | RTI0_intr_wwd_0           | ESM0_esm_pls_even t0_IN_160     | ESM0              | RTI0 interrupt request     | pulse  |
| RTI0              | RTI0_intr_wwd_0           | ESM0_esm_pls_even t1_IN_160     | ESM0              | RTI0 interrupt request     | pulse  |
| RTI0              | RTI0_intr_wwd_0           | ESM0_esm_pls_even t2_IN_160     | ESM0              | RTI0 interrupt request     | pulse  |
| RTI0              | RTI0_intr_wwd_0           | GICSS0_spi_IN_252               | GICSS0            | RTI0 interrupt request     | pulse  |
| RTI1              | RTI1_intr_wwd_0           | ESM0_esm_pls_even t0_IN_161     | ESM0              | RTI1 interrupt request     | pulse  |
| RTI1              | RTI1_intr_wwd_0           | ESM0_esm_pls_even t1_IN_161     | ESM0              | RTI1 interrupt request     | pulse  |
| RTI1              | RTI1_intr_wwd_0           | ESM0_esm_pls_even t2_IN_161     | ESM0              | RTI1 interrupt request     | pulse  |
| RTI1              | RTI1_intr_wwd_0           | GICSS0_spi_IN_253               | GICSS0            | RTI1 interrupt request     | pulse  |
| RTI15             | RTI15_intr_wwd_0          | ESM0_esm_pls_even t0_IN_162     | ESM0              | RTI15 interrupt request    | pulse  |
| RTI15             | RTI15_intr_wwd_0          | ESM0_esm_pls_even t1_IN_162     | ESM0              | RTI15 interrupt request    | pulse  |
| RTI15             | RTI15_intr_wwd_0          | ESM0_esm_pls_even t2_IN_162     | ESM0              | RTI15 interrupt request    | pulse  |
| RTI15             | RTI15_intr_wwd_0          | GICSS0_spi_IN_178               | GICSS0            | RTI15 interrupt request    | pulse  |
| RTI2              | RTI2_intr_wwd_0           | ESM0_esm_pls_even t0_IN_177     | ESM0              | RTI2 interrupt request     | pulse  |
| RTI2              | RTI2_intr_wwd_0           | ESM0_esm_pls_even t1_IN_177     | ESM0              | RTI2 interrupt request     | pulse  |

## Table 4-237. RTI Hardware Requests (continued)

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination   | Description                 | Type   |
|-------------------|---------------------------|-------------------------------|---------------|-----------------------------|--------|
| RTI2              | RTI2_intr_wwd_0           | ESM0_esm_pls_even t2_IN_177   | ESM0          | RTI2 interrupt request      | pulse  |
| RTI2              | RTI2_intr_wwd_0           | GICSS0_spi_IN_254             | GICSS0        | RTI2 interrupt request      | pulse  |
| RTI3              | RTI3_intr_wwd_0           | ESM0_esm_pls_even t0_IN_178   | ESM0          | RTI3 interrupt request      | pulse  |
| RTI3              | RTI3_intr_wwd_0           | ESM0_esm_pls_even t1_IN_178   | ESM0          | RTI3 interrupt request      | pulse  |
| RTI3              | RTI3_intr_wwd_0           | ESM0_esm_pls_even t2_IN_178   | ESM0          | RTI3 interrupt request      | pulse  |
| RTI3              | RTI3_intr_wwd_0           | GICSS0_spi_IN_255             | GICSS0        | RTI3 interrupt request      | pulse  |
| WKUP_RTI0         | WKUP_RTI0_intr_ww d_0     | ESM0_esm_pls_even t0_IN_163   | ESM0          | WKUP_RTI0 interrupt request | pulse  |
| WKUP_RTI0         | WKUP_RTI0_intr_ww d_0     | ESM0_esm_pls_even t1_IN_163   | ESM0          | WKUP_RTI0 interrupt request | pulse  |
| WKUP_RTI0         | WKUP_RTI0_intr_ww d_0     | ESM0_esm_pls_even t2_IN_163   | ESM0          | WKUP_RTI0 interrupt request | pulse  |
| WKUP_RTI0         | WKUP_RTI0_intr_ww d_0     | R5FSS0_CORE0_intr _IN_30      | R5FSS0_CORE0  | WKUP_RTI0 interrupt request | pulse  |

## Table 4-238. RTI Clocks

| Module Instance   | Module Clock Input   | Source Clock      | Source Control Register      | Description               |
|-------------------|----------------------|-------------------|------------------------------|---------------------------|
| MCU_RTI0          | FCLK                 | HFOSC0_CLKOUT     | MCU_WWD0_CLKSEL[1: 0]        | MCU_RTI0 Functional Clock |
| MCU_RTI0          | FCLK                 | DEVICE_CLKOUT_32K | MCU_WWD0_CLKSEL[1: 0]        | MCU_RTI0 Functional Clock |
| MCU_RTI0          | FCLK                 | DEVICE_CLKOUT_32K | DEVICE_CLKOUT_32K_ CTRL[1:0] | MCU_RTI0 Functional Clock |
| MCU_RTI0          | FCLK                 | CLK_12M_RC        | MCU_WWD0_CLKSEL[1: 0]        | MCU_RTI0 Functional Clock |
| MCU_RTI0          | FCLK                 | CLK_32K_RC        | MCU_WWD0_CLKSEL[1: 0]        | MCU_RTI0 Functional Clock |
| MCU_RTI0          | ICLK                 | MCU_SYSCLK0/4     |                              | MCU_RTI0 Interface Clock  |
| RTI0              | FCLK                 | HFOSC0_CLKOUT     | WWD0_CLKSEL[1:0]             | RTI0 Functional Clock     |
| RTI0              | FCLK                 | DEVICE_CLKOUT_32K | WWD0_CLKSEL[1:0]             | RTI0 Functional Clock     |
| RTI0              | FCLK                 | DEVICE_CLKOUT_32K | DEVICE_CLKOUT_32K_ CTRL[1:0] | RTI0 Functional Clock     |
| RTI0              | FCLK                 | CLK_12M_RC        | WWD0_CLKSEL[1:0]             | RTI0 Functional Clock     |
| RTI0              | FCLK                 | CLK_32K_RC        | WWD0_CLKSEL[1:0]             | RTI0 Functional Clock     |
| RTI0              | ICLK                 | MAIN_SYSCLK0/4    |                              | RTI0 Interface Clock      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-238. RTI Clocks (continued)

| Module Instance   | Module Clock Input   | Source Clock              | Source Control Register      | Description                |
|-------------------|----------------------|---------------------------|------------------------------|----------------------------|
| RTI1              |                      | HFOSC0_CLKOUT             | WWD1_CLKSEL[1:0]             | RTI1 Functional Clock      |
| RTI1              |                      |                           | WWD1_CLKSEL[1:0]             | RTI1 Functional Clock      |
| RTI1              | FCLK                 | DEVICE_CLKOUT_32K         | DEVICE_CLKOUT_32K_ CTRL[1:0] | RTI1 Functional Clock      |
| RTI1              |                      | CLK_12M_RC                | WWD1_CLKSEL[1:0]             | RTI1 Functional Clock      |
| RTI1              |                      | CLK_32K_RC                | WWD1_CLKSEL[1:0]             | RTI1 Functional Clock      |
| RTI1              | ICLK                 | MAIN_SYSCLK0/4            |                              | RTI1 Interface Clock       |
| RTI15             | FCLK                 | HFOSC0_CLKOUT             | WWD15_CLKSEL[1:0]            | RTI15 Functional Clock     |
| RTI15             | FCLK                 | DEVICE_CLKOUT_32K         | WWD15_CLKSEL[1:0]            | RTI15 Functional Clock     |
| RTI15             | FCLK                 |                           | DEVICE_CLKOUT_32K_ CTRL[1:0] | RTI15 Functional Clock     |
| RTI15             | FCLK                 | CLK_12M_RC                | WWD15_CLKSEL[1:0]            | RTI15 Functional Clock     |
| RTI15             | FCLK                 | CLK_32K_RC                | WWD15_CLKSEL[1:0]            | RTI15 Functional Clock     |
| RTI15             | ICLK                 | MAIN_SYSCLK0/4            |                              | RTI15 Interface Clock      |
| RTI2              | FCLK                 | HFOSC0_CLKOUT             | WWD2_CLKSEL[1:0]             | RTI2 Functional Clock      |
| RTI2              | FCLK                 |                           | WWD2_CLKSEL[1:0]             | RTI2 Functional Clock      |
| RTI2              | FCLK                 | DEVICE_CLKOUT_32K         | DEVICE_CLKOUT_32K_ CTRL[1:0] | RTI2 Functional Clock      |
| RTI2              | FCLK                 | CLK_12M_RC                | WWD2_CLKSEL[1:0]             | RTI2 Functional Clock      |
| RTI2              | FCLK                 | CLK_32K_RC                | WWD2_CLKSEL[1:0]             | RTI2 Functional Clock      |
| RTI2              | ICLK                 | MAIN_SYSCLK0/4            |                              | RTI2 Interface Clock       |
| RTI3              | FCLK                 | HFOSC0_CLKOUT             | WWD3_CLKSEL[1:0]             | RTI3 Functional Clock      |
| RTI3              | FCLK                 |                           | WWD3_CLKSEL[1:0]             | RTI3 Functional Clock      |
| RTI3              | FCLK                 | DEVICE_CLKOUT_32K         | DEVICE_CLKOUT_32K_           | RTI3 Functional Clock      |
| RTI3              | FCLK                 |                           | WWD3_CLKSEL[1:0]             | RTI3 Functional Clock      |
| RTI3              | ICLK                 | CLK_32K_RC MAIN_SYSCLK0/4 |                              | RTI3 Interface Clock       |
| WKUP_RTI0         | FCLK                 | HFOSC0_CLKOUT             | WKUP_WWD0_CLKSEL[ 1:0]       | WKUP_RTI0 Functional Clock |
| WKUP_RTI0         | FCLK                 | DEVICE_CLKOUT_32K         | WKUP_WWD0_CLKSEL[ 1:0]       |                            |
| WKUP_RTI0         | FCLK                 | DEVICE_CLKOUT_32K         | DEVICE_CLKOUT_32K_ CTRL[1:0] |                            |
| WKUP_RTI0         | FCLK                 | CLK_12M_RC                | WKUP_WWD0_CLKSEL[ 1:0]       |                            |
| WKUP_RTI0         | FCLK                 | CLK_32K_RC                | WKUP_WWD0_CLKSEL[ 1:0]       |                            |
| WKUP_RTI0         | ICLK                 | DM_CLK/4                  | WKUP_CLKSEL[0:0]             | WKUP_RTI0 Interface Clock  |

## 4.14.2.4 RTI\_CFG1 Integration

## Table 4-239. RTI\_CFG1 Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| RTI0       | ✓      |       |        |
| RTI1       | ✓      |       |        |
| RTI2       | ✓      |       |        |
| RTI3       | ✓      |       |        |
| RTI15      | ✓      |       |        |
| MCU_RTI0   |        | ✓     |        |
| WKUP_RTI0  |        |       | ✓      |

Table 4-240. Integration Attributes for RTI\_CFG1

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain   |   Index | Default   | Controlla ble   | Dependencies        |
|-------------------|--------------------------|----------------|-----------------|---------|-----------|-----------------|---------------------|
| RTI0              | PSC0                     | PD_A53_0       | LPSC_A53_0      |      45 | OFF       | YES             | LPSC_A53_cluster_ 0 |
| RTI1              | PSC0                     | PD_A53_1       | LPSC_A53_1      |      46 | OFF       | YES             | LPSC_A53_cluster_ 0 |
| RTI2              | PSC0                     | PD_A53_2       | LPSC_A53_2      |      47 | OFF       | YES             | LPSC_A53_cluster_ 0 |
| RTI3              | PSC0                     | PD_A53_3       | LPSC_A53_3      |      48 | OFF       | YES             | LPSC_A53_cluster_ 0 |
| RTI15             | PSC0                     | PD_GPU         | LPSC_GPU        |      49 | OFF       | YES             | LPSC_main_IP        |
| MCU_RTI0          | WKUP_PSC0                | PD_M4F         | LPSC_mcu_m4f    |       6 | OFF       | YES             | LPSC_MCU_commo n    |
| WKUP_RTI0         | PSC0                     | GP_Core_CTL    | LPSC_main_dm    |       1 | OFF       | YES             | LPSC_main_alwayso n |

## Table 4-241. Clock Integration for RTI\_CFG1

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                   | Description      |
|-------------------|----------------------|--------------------------------|-------------------------------------------------------------------------------------------|------------------|
| RTI0              | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_WWD0_CLKSEL[ 1:0]=0                                                   | functional clock |
| RTI0              | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_WWD0_CLKSEL[ 1:0]=0                                                   | functional clock |
| RTI0              | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_WWD0_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| RTI0              | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_WWD0_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| RTI0              | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_WWD0_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                   | Description      |
|-------------------|----------------------|--------------------------------|-------------------------------------------------------------------------------------------|------------------|
| RTI0              | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_WWD0_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| RTI0              | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_WWD0_CLKSEL[ 1:0]=2                                                   | functional clock |
| RTI0              | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_WWD0_CLKSEL[ 1:0]=3                                                   | functional clock |
| RTI0              | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                           | interface clock  |
| RTI1              | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_WWD1_CLKSEL[ 1:0]=0                                                   | functional clock |
| RTI1              | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_WWD1_CLKSEL[ 1:0]=0                                                   | functional clock |
| RTI1              | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_WWD1_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| RTI1              | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_WWD1_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| RTI1              | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_WWD1_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| RTI1              | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_WWD1_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| RTI1              | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_WWD1_CLKSEL[ 1:0]=2                                                   | functional clock |
| RTI1              | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_WWD1_CLKSEL[ 1:0]=3                                                   | functional clock |
| RTI1              | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                           | interface clock  |
| RTI2              | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_WWD2_CLKSEL[ 1:0]=0                                                   | functional clock |
| RTI2              | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_WWD2_CLKSEL[ 1:0]=0                                                   | functional clock |

## Table 4-241. Clock Integration for RTI\_CFG1 (continued)

## Table 4-241. Clock Integration for RTI\_CFG1 (continued)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                   | Description      |
|-------------------|----------------------|--------------------------------|-------------------------------------------------------------------------------------------|------------------|
| RTI2              | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_WWD2_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| RTI2              | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_WWD2_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| RTI2              | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_WWD2_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| RTI2              | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_WWD2_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| RTI2              | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_WWD2_CLKSEL[ 1:0]=2                                                   | functional clock |
| RTI2              | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_WWD2_CLKSEL[ 1:0]=3                                                   | functional clock |
| RTI2              | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                           | interface clock  |
| RTI3              | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_WWD3_CLKSEL[ 1:0]=0                                                   | functional clock |
| RTI3              | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_WWD3_CLKSEL[ 1:0]=0                                                   | functional clock |
| RTI3              | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_WWD3_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| RTI3              | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_WWD3_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| RTI3              | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_WWD3_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                    | Description      |
|-------------------|----------------------|--------------------------------|--------------------------------------------------------------------------------------------|------------------|
| RTI3              | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_WWD3_CLKSEL[ 1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3  | functional clock |
| RTI3              | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_WWD3_CLKSEL[ 1:0]=2                                                    | functional clock |
| RTI3              | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_WWD3_CLKSEL[ 1:0]=3                                                    | functional clock |
| RTI3              | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                            | interface clock  |
| RTI15             | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_WWD15_CLKSE L[1:0]=0                                                   | functional clock |
| RTI15             | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_WWD15_CLKSE L[1:0]=0                                                   | functional clock |
| RTI15             | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_WWD15_CLKSE L[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| RTI15             | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_WWD15_CLKSE L[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| RTI15             | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_WWD15_CLKSE L[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| RTI15             | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_WWD15_CLKSE L[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| RTI15             | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_WWD15_CLKSE L[1:0]=2                                                   | functional clock |
| RTI15             | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_WWD15_CLKSE L[1:0]=3                                                   | functional clock |
| RTI15             | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                            | interface clock  |
| MCU_RTI0          | FCLK                 | CLK_12M_RC                     | MCU_CTRL_MMR_CF G0_MCU_WWD0_CLK SEL[1:0]=0                                                 | functional clock |
| MCU_RTI0          | FCLK                 | HFOSC0 (INSTANCE)              | MCU_CTRL_MMR_CF G0_MCU_WWD0_CLK SEL[1:0]=0                                                 | functional clock |

## Table 4-241. Clock Integration for RTI\_CFG1 (continued)

## Table 4-241. Clock Integration for RTI\_CFG1 (continued)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                        | Description      |
|-------------------|----------------------|--------------------------------|------------------------------------------------------------------------------------------------|------------------|
| MCU_RTI0          | FCLK                 | CLK_32K                        | MCU_CTRL_MMR_CF G0_MCU_WWD0_CLK SEL[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0   | functional clock |
| MCU_RTI0          | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MCU_CTRL_MMR_CF G0_MCU_WWD0_CLK SEL[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1   | functional clock |
| MCU_RTI0          | FCLK                 | CLK_32K_RC                     | MCU_CTRL_MMR_CF G0_MCU_WWD0_CLK SEL[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2   | functional clock |
| MCU_RTI0          | FCLK                 | LFOSC0 (INSTANCE)              | MCU_CTRL_MMR_CF G0_MCU_WWD0_CLK SEL[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3   | functional clock |
| MCU_RTI0          | FCLK                 | CLK_12M_RC                     | MCU_CTRL_MMR_CF G0_MCU_WWD0_CLK SEL[1:0]=2                                                     | functional clock |
| MCU_RTI0          | FCLK                 | CLK_32K_RC                     | MCU_CTRL_MMR_CF G0_MCU_WWD0_CLK SEL[1:0]=3                                                     | functional clock |
| MCU_RTI0          | ICLK                 | MCU_SYSCLK0/4                  |                                                                                                | interface clock  |
| WKUP_RTI0         | FCLK                 | CLK_12M_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_WWD0_ CLKSEL[1:0]=0                                                   | functional clock |
| WKUP_RTI0         | FCLK                 | HFOSC0 (INSTANCE)              | WKUP_CTRL_MMR_C FG0_WKUP_WWD0_ CLKSEL[1:0]=0                                                   | functional clock |
| WKUP_RTI0         | FCLK                 | CLK_32K                        | WKUP_CTRL_MMR_C FG0_WKUP_WWD0_ CLKSEL[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| WKUP_RTI0         | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | WKUP_CTRL_MMR_C FG0_WKUP_WWD0_ CLKSEL[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| WKUP_RTI0         | FCLK                 | CLK_32K_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_WWD0_ CLKSEL[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-241. Clock Integration for RTI\_CFG1 (continued)

| Module Instance   | Module Clock Input   | Source Clock      | Source Control Register                                                                        | Description      |
|-------------------|----------------------|-------------------|------------------------------------------------------------------------------------------------|------------------|
| WKUP_RTI0         | FCLK                 | LFOSC0 (INSTANCE) | WKUP_CTRL_MMR_C FG0_WKUP_WWD0_ CLKSEL[1:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| WKUP_RTI0         | FCLK                 | CLK_12M_RC        | WKUP_CTRL_MMR_C FG0_WKUP_WWD0_ CLKSEL[1:0]=2                                                   | functional clock |
| WKUP_RTI0         | FCLK                 | CLK_32K_RC        | WKUP_CTRL_MMR_C FG0_WKUP_WWD0_ CLKSEL[1:0]=3                                                   | functional clock |
| WKUP_RTI0         | ICLK                 | DM_CLK/4          |                                                                                                | interface clock  |

## Table 4-242. Reset Integration for RTI\_CFG1

| Module Instance   | Source    | Description     |
|-------------------|-----------|-----------------|
| RTI0              | PSC0      | RTI0 reset      |
| RTI1              | PSC0      | RTI1 reset      |
| RTI2              | PSC0      | RTI2 reset      |
| RTI3              | PSC0      | RTI3 reset      |
| RTI15             | PSC0      | RTI15 reset     |
| MCU_RTI0          | WKUP_PSC0 | MCU_RTI0 reset  |
| WKUP_RTI0         | PSC0      | WKUP_RTI0 reset |

## Table 4-243. Hardware Requests for RTI\_CFG1

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination   | Description            | Type   |
|-------------------|---------------------------|-------------------------------|---------------|------------------------|--------|
| RTI0              | RTI0_intr_wwd_0           | ESM0_esm_pls_event 0_160      | ESM0          | RTI0 interrupt request | pulse  |
| RTI0              | RTI0_intr_wwd_0           | ESM0_esm_pls_event 1_160      | ESM0          | RTI0 interrupt request | pulse  |
| RTI0              | RTI0_intr_wwd_0           | ESM0_esm_pls_event 2_160      | ESM0          | RTI0 interrupt request | pulse  |
| RTI0              | RTI0_intr_wwd_0           | GICSS0_spi_252                | GICSS0        | RTI0 interrupt request | pulse  |
| RTI1              | RTI1_intr_wwd_0           | ESM0_esm_pls_event 0_161      | ESM0          | RTI1 interrupt request | pulse  |
| RTI1              | RTI1_intr_wwd_0           | ESM0_esm_pls_event 1_161      | ESM0          | RTI1 interrupt request | pulse  |
| RTI1              | RTI1_intr_wwd_0           | ESM0_esm_pls_event 2_161      | ESM0          | RTI1 interrupt request | pulse  |
| RTI1              | RTI1_intr_wwd_0           | GICSS0_spi_253                | GICSS0        | RTI1 interrupt request | pulse  |
| RTI2              | RTI2_intr_wwd_0           | ESM0_esm_pls_event 0_177      | ESM0          | RTI2 interrupt request | pulse  |
| RTI2              | RTI2_intr_wwd_0           | ESM0_esm_pls_event 1_177      | ESM0          | RTI2 interrupt request | pulse  |
| RTI2              | RTI2_intr_wwd_0           | ESM0_esm_pls_event 2_177      | ESM0          | RTI2 interrupt request | pulse  |
| RTI2              | RTI2_intr_wwd_0           | GICSS0_spi_254                | GICSS0        | RTI2 interrupt request | pulse  |
| RTI3              | RTI3_intr_wwd_0           | ESM0_esm_pls_event 0_178      | ESM0          | RTI3 interrupt request | pulse  |
| RTI3              | RTI3_intr_wwd_0           | ESM0_esm_pls_event 1_178      | ESM0          | RTI3 interrupt request | pulse  |

<!-- image -->

Table 4-243. Hardware Requests for RTI\_CFG1 (continued)

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination        | Description                 | Type   |
|-------------------|---------------------------|-------------------------------|--------------------|-----------------------------|--------|
| RTI3              | RTI3_intr_wwd_0           | ESM0_esm_pls_event 2_178      | ESM0               | RTI3 interrupt request      | pulse  |
| RTI3              | RTI3_intr_wwd_0           | GICSS0_spi_255                | GICSS0             | RTI3 interrupt request      | pulse  |
| RTI15             | RTI15_intr_wwd_0          | ESM0_esm_pls_event 0_162      | ESM0               | RTI15 interrupt request     | pulse  |
| RTI15             | RTI15_intr_wwd_0          | ESM0_esm_pls_event 1_162      | ESM0               | RTI15 interrupt request     | pulse  |
| RTI15             | RTI15_intr_wwd_0          | ESM0_esm_pls_event 2_162      | ESM0               | RTI15 interrupt request     | pulse  |
| RTI15             | RTI15_intr_wwd_0          | GICSS0_spi_178                | GICSS0             | RTI15 interrupt request     | pulse  |
| MCU_RTI0          | MCU_RTI0_intr_wwd_ 0      | MCU_M4FSS0_CORE 0_nvic_19     | MCU_M4FSS0_CORE 0  | MCU_RTI0 interrupt request  | pulse  |
| MCU_RTI0          | MCU_RTI0_intr_wwd_ 0      | WKUP_ESM0_esm_pl s_event0_85  | WKUP_ESM0          | MCU_RTI0 interrupt request  | pulse  |
| MCU_RTI0          | MCU_RTI0_intr_wwd_ 0      | WKUP_ESM0_esm_pl s_event1_85  | WKUP_ESM0          | MCU_RTI0 interrupt request  | pulse  |
| MCU_RTI0          | MCU_RTI0_intr_wwd_ 0      | WKUP_ESM0_esm_pl s_event2_85  | WKUP_ESM0          | MCU_RTI0 interrupt request  | pulse  |
| WKUP_RTI0         | WKUP_RTI0_intr_ww d_0     | ESM0_esm_pls_event 0_163      | ESM0               | WKUP_RTI0 interrupt request | pulse  |
| WKUP_RTI0         | WKUP_RTI0_intr_ww d_0     | ESM0_esm_pls_event 1_163      | ESM0               | WKUP_RTI0 interrupt request | pulse  |
| WKUP_RTI0         | WKUP_RTI0_intr_ww d_0     | ESM0_esm_pls_event 2_163      | ESM0               | WKUP_RTI0 interrupt request | pulse  |
| WKUP_RTI0         | WKUP_RTI0_intr_ww d_0     | WKUP_R5FSS0_COR E0_intr_30    | WKUP_R5FSS0_COR E0 | WKUP_RTI0 interrupt request | pulse  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.14.3 Real-Time Clock (RTC)

This section contains the integration details for the RTC module on this device. For Further information, see the Real-Time Clock (RTC) section of the Peripherals chapter

## 4.14.3.1 RTC Unsupported Features

The following features are not supported on this family of devices:

- PMIC enable support
- Analog IP support
- External IO
- Two digital voltage domains

## 4.14.3.2 rtcss Integration

## Table 4-244. RTCSS Module Allocations

| Instance    | MAIN   | MCU   | WKUP   |
|-------------|--------|-------|--------|
| WKUP_rtcss0 |        |       | ✓      |

## Table 4-245. Integration Attributes for rtcss

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain       |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|----------------|---------------------|---------|-----------|-----------------|----------------|
| WKUP_rtcss0       | PSC0                     | GP_Core_CTL    | LPSC_main_alwayso n |       0 | ON        | NO              |                |

## Table 4-246. Clock Integration for rtcss

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                       | Description   |
|-------------------|----------------------|--------------------------------|-----------------------------------------------------------------------------------------------|---------------|
| WKUP_rtcss0       | ANA_OSC32K           | CLK_32K                        | WKUP_CTRL_MMR_C FG0_WKUP_RTC_CL KSEL[0:0]=0 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | None          |
| WKUP_rtcss0       | ANA_OSC32K           | MCU_HSDIV0_16FFT 32 (INSTANCE) | WKUP_CTRL_MMR_C FG0_WKUP_RTC_CL KSEL[0:0]=0 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | None          |
| WKUP_rtcss0       | ANA_OSC32K           | CLK_32K_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_RTC_CL KSEL[0:0]=0 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | None          |
| WKUP_rtcss0       | ANA_OSC32K           | LFOSC0 (INSTANCE)              | WKUP_CTRL_MMR_C FG0_WKUP_RTC_CL KSEL[0:0]=0 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | None          |
| WKUP_rtcss0       | ANA_OSC32K           | CLK_32K_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_RTC_CL KSEL[0:0]=1                                                   | None          |
| WKUP_rtcss0       | ICLK                 | DM_CLK/8                       |                                                                                               | None          |

## Table 4-247. Reset Integration for rtcss

| Module Instance   | Source   | Description       |
|-------------------|----------|-------------------|
| WKUP_rtcss0       | PSC0     | WKUP_rtcss0 reset |

## Table 4-248. Hardware Requests for rtcss

| Module Instance   | Module Interrupt Signal       | Destination Interrupt Input                                     | Destination              | Description                   | Type   |
|-------------------|-------------------------------|-----------------------------------------------------------------|--------------------------|-------------------------------|--------|
| WKUP_rtcss0       | WKUP_rtcss0_rtc_eve nt_pend_0 | GICSS0_spi_132                                                  | GICSS0                   | WKUP_rtcss0 interrupt request | level  |
| WKUP_rtcss0       | WKUP_rtcss0_rtc_eve nt_pend_0 | WKUP_R5FSS0_COR E0_intr_97                                      | WKUP_R5FSS0_COR E0       | WKUP_rtcss0 interrupt request | level  |
| WKUP_rtcss0       | WKUP_rtcss0_rtc_eve nt_pend_0 | WKUP_DEEPSLEEP_ SOURCES0_Isam62_ dm_wakeup_deepslee p_sources_7 | WKUP_DEEPSLEEP_ SOURCES0 | WKUP_rtcss0 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.14.4 Timer

This section contains the integration details for the Timer module on this device. For Further information, see the Timer section of the Peripherals chapter

## 4.14.4.1 Timer Unsupported Features

The following features are not supported on this family of devices:

- Cascading of timer instances is not supported.

## 4.14.4.2 TIMER Integration

Table 4-249. TIMER Module Allocations

| Instance    | MAIN   | MCU   | WKUP   |
|-------------|--------|-------|--------|
| TIMER0      | ✓      |       |        |
| TIMER1      | ✓      |       |        |
| TIMER2      | ✓      |       |        |
| TIMER3      | ✓      |       |        |
| TIMER4      | ✓      |       |        |
| TIMER5      | ✓      |       |        |
| TIMER6      | ✓      |       |        |
| TIMER7      | ✓      |       |        |
| MCU_TIMER0  |        | ✓     |        |
| MCU_TIMER1  |        | ✓     |        |
| MCU_TIMER2  |        | ✓     |        |
| MCU_TIMER3  |        | ✓     |        |
| WKUP_TIMER0 |        |       | ✓      |
| WKUP_TIMER1 |        |       | ✓      |

Table 4-250. Integration Attributes for TIMER

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain    |   Index | Default   | Controlla ble   | Dependencies            |
|-------------------|--------------------------|----------------|------------------|---------|-----------|-----------------|-------------------------|
| TIMER0            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| TIMER1            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| TIMER2            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| TIMER3            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| TIMER4            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| TIMER5            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| TIMER6            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| TIMER7            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| MCU_TIMER0        | WKUP_PSC0                | PD_M4F         | LPSC_MCU_commo n |       9 | ON        | YES             | LPSC_DM2safe_ISO        |
| MCU_TIMER1        | WKUP_PSC0                | PD_M4F         | LPSC_MCU_commo n |       9 | ON        | YES             | LPSC_DM2safe_ISO        |
| MCU_TIMER2        | WKUP_PSC0                | PD_M4F         | LPSC_MCU_commo n |       9 | ON        | YES             | LPSC_DM2safe_ISO        |

## Table 4-250. Integration Attributes for TIMER (continued)

<!-- image -->

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain       |   Index | Default   | Controlla ble   | Dependencies     |
|-------------------|--------------------------|----------------|---------------------|---------|-----------|-----------------|------------------|
| MCU_TIMER3        | WKUP_PSC0                | PD_M4F         | LPSC_MCU_commo n    |       9 | ON        | YES             | LPSC_DM2safe_ISO |
| WKUP_TIMER0       | PSC0                     | GP_Core_CTL    | LPSC_main_alwayso n |       0 | ON        | NO              |                  |
| WKUP_TIMER1       | PSC0                     | GP_Core_CTL    | LPSC_main_alwayso n |       0 | ON        | NO              |                  |

## Table 4-251. Clock Integration for TIMER

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                     | Description      |
|-------------------|----------------------|--------------------------------|---------------------------------------------------------------------------------------------|------------------|
| TIMER0            | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                             | interface clock  |
| TIMER0            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER0            | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER0            | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| TIMER0            | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| TIMER0            | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| TIMER0            | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| TIMER0            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=10                                                  | functional clock |
| TIMER0            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=11                                                  | functional clock |
| TIMER0            | FCLK                 | MAIN_PLL0_HSDIV7_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=2                                                   | functional clock |
| TIMER0            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=3                                                   | functional clock |
| TIMER0            | FCLK                 | MCU_EXT_REFCLK0                | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=4                                                   | functional clock |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                     | Description      |
|-------------------|----------------------|--------------------------------|---------------------------------------------------------------------------------------------|------------------|
| TIMER0            | FCLK                 | EXT_REFCLK1                    | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=5                                                   | functional clock |
| TIMER0            | FCLK                 | CP_GEMAC_CPTS_R EF_CLK         | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=7                                                   | functional clock |
| TIMER0            | FCLK                 | MAIN_PLL1_HSDIV3_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=8                                                   | functional clock |
| TIMER0            | FCLK                 | MAIN_PLL2_HSDIV6_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER0_CLKSE L[3:0]=9                                                   | functional clock |
| TIMER1            | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                             | interface clock  |
| TIMER1            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER1            | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER1            | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| TIMER1            | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| TIMER1            | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| TIMER1            | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| TIMER1            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=10                                                  | functional clock |
| TIMER1            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=11                                                  | functional clock |
| TIMER1            | FCLK                 | MAIN_PLL0_HSDIV7_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=2                                                   | functional clock |
| TIMER1            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=3                                                   | functional clock |

## Table 4-251. Clock Integration for TIMER (continued)

## Table 4-251. Clock Integration for TIMER (continued)

<!-- image -->

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                     | Description      |
|-------------------|----------------------|--------------------------------|---------------------------------------------------------------------------------------------|------------------|
| TIMER1            | FCLK                 | MCU_EXT_REFCLK0                | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=4                                                   | functional clock |
| TIMER1            | FCLK                 | EXT_REFCLK1                    | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=5                                                   | functional clock |
| TIMER1            | FCLK                 | CP_GEMAC_CPTS_R EF_CLK         | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=7                                                   | functional clock |
| TIMER1            | FCLK                 | MAIN_PLL1_HSDIV3_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=8                                                   | functional clock |
| TIMER1            | FCLK                 | MAIN_PLL2_HSDIV6_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER1_CLKSE L[3:0]=9                                                   | functional clock |
| TIMER2            | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                             | interface clock  |
| TIMER2            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER2            | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER2            | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| TIMER2            | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| TIMER2            | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| TIMER2            | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| TIMER2            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=10                                                  | functional clock |
| TIMER2            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=11                                                  | functional clock |
| TIMER2            | FCLK                 | MAIN_PLL0_HSDIV7_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=2                                                   | functional clock |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                     | Description      |
|-------------------|----------------------|--------------------------------|---------------------------------------------------------------------------------------------|------------------|
| TIMER2            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=3                                                   | functional clock |
| TIMER2            | FCLK                 | MCU_EXT_REFCLK0                | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=4                                                   | functional clock |
| TIMER2            | FCLK                 | EXT_REFCLK1                    | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=5                                                   | functional clock |
| TIMER2            | FCLK                 | CP_GEMAC_CPTS_R EF_CLK         | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=7                                                   | functional clock |
| TIMER2            | FCLK                 | MAIN_PLL1_HSDIV3_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=8                                                   | functional clock |
| TIMER2            | FCLK                 | MAIN_PLL2_HSDIV6_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER2_CLKSE L[3:0]=9                                                   | functional clock |
| TIMER3            | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                             | interface clock  |
| TIMER3            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER3            | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER3            | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| TIMER3            | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| TIMER3            | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| TIMER3            | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| TIMER3            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=10                                                  | functional clock |
| TIMER3            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=11                                                  | functional clock |

## Table 4-251. Clock Integration for TIMER (continued)

## Table 4-251. Clock Integration for TIMER (continued)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                     | Description      |
|-------------------|----------------------|--------------------------------|---------------------------------------------------------------------------------------------|------------------|
| TIMER3            | FCLK                 | MAIN_PLL0_HSDIV7_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=2                                                   | functional clock |
| TIMER3            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=3                                                   | functional clock |
| TIMER3            | FCLK                 | MCU_EXT_REFCLK0                | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=4                                                   | functional clock |
| TIMER3            | FCLK                 | EXT_REFCLK1                    | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=5                                                   | functional clock |
| TIMER3            | FCLK                 | CP_GEMAC_CPTS_R EF_CLK         | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=7                                                   | functional clock |
| TIMER3            | FCLK                 | MAIN_PLL1_HSDIV3_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=8                                                   | functional clock |
| TIMER3            | FCLK                 | MAIN_PLL2_HSDIV6_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER3_CLKSE L[3:0]=9                                                   | functional clock |
| TIMER4            | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                             | interface clock  |
| TIMER4            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER4            | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER4            | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| TIMER4            | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| TIMER4            | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| TIMER4            | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| TIMER4            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=10                                                  | functional clock |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                     | Description      |
|-------------------|----------------------|--------------------------------|---------------------------------------------------------------------------------------------|------------------|
| TIMER4            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=11                                                  | functional clock |
| TIMER4            | FCLK                 | MAIN_PLL0_HSDIV7_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=2                                                   | functional clock |
| TIMER4            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=3                                                   | functional clock |
| TIMER4            | FCLK                 | MCU_EXT_REFCLK0                | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=4                                                   | functional clock |
| TIMER4            | FCLK                 | EXT_REFCLK1                    | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=5                                                   | functional clock |
| TIMER4            | FCLK                 | CP_GEMAC_CPTS_R EF_CLK         | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=7                                                   | functional clock |
| TIMER4            | FCLK                 | MAIN_PLL1_HSDIV3_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=8                                                   | functional clock |
| TIMER4            | FCLK                 | MAIN_PLL2_HSDIV6_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER4_CLKSE L[3:0]=9                                                   | functional clock |
| TIMER5            | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                             | interface clock  |
| TIMER5            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER5            | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER5            | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| TIMER5            | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| TIMER5            | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| TIMER5            | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |

## Table 4-251. Clock Integration for TIMER (continued)

## Table 4-251. Clock Integration for TIMER (continued)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                     | Description      |
|-------------------|----------------------|--------------------------------|---------------------------------------------------------------------------------------------|------------------|
| TIMER5            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=10                                                  | functional clock |
| TIMER5            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=11                                                  | functional clock |
| TIMER5            | FCLK                 | MAIN_PLL0_HSDIV7_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=2                                                   | functional clock |
| TIMER5            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=3                                                   | functional clock |
| TIMER5            | FCLK                 | MCU_EXT_REFCLK0                | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=4                                                   | functional clock |
| TIMER5            | FCLK                 | EXT_REFCLK1                    | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=5                                                   | functional clock |
| TIMER5            | FCLK                 | CP_GEMAC_CPTS_R EF_CLK         | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=7                                                   | functional clock |
| TIMER5            | FCLK                 | MAIN_PLL1_HSDIV3_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=8                                                   | functional clock |
| TIMER5            | FCLK                 | MAIN_PLL2_HSDIV6_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER5_CLKSE L[3:0]=9                                                   | functional clock |
| TIMER6            | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                             | interface clock  |
| TIMER6            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER6            | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER6            | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| TIMER6            | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| TIMER6            | FCLK                 | CLK_32K_RC                     | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-251. Clock Integration for TIMER (continued)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                     | Description      |
|-------------------|----------------------|--------------------------------|---------------------------------------------------------------------------------------------|------------------|
| TIMER6            | FCLK                 | LFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| TIMER6            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=10                                                  | functional clock |
| TIMER6            | FCLK                 | CPSW0 (INSTANCE)               | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=11                                                  | functional clock |
| TIMER6            | FCLK                 | MAIN_PLL0_HSDIV7_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=2                                                   | functional clock |
| TIMER6            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=3                                                   | functional clock |
| TIMER6            | FCLK                 | MCU_EXT_REFCLK0                | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=4                                                   | functional clock |
| TIMER6            | FCLK                 | EXT_REFCLK1                    | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=5                                                   | functional clock |
| TIMER6            | FCLK                 | CP_GEMAC_CPTS_R EF_CLK         | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=7                                                   | functional clock |
| TIMER6            | FCLK                 | MAIN_PLL1_HSDIV3_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=8                                                   | functional clock |
| TIMER6            | FCLK                 | MAIN_PLL2_HSDIV6_ CLKOUT       | MAIN_CTRL_MMR_C FG0_TIMER6_CLKSE L[3:0]=9                                                   | functional clock |
| TIMER7            | ICLK                 | MAIN_SYSCLK0/4                 |                                                                                             | interface clock  |
| TIMER7            | FCLK                 | CLK_12M_RC                     | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER7            | FCLK                 | HFOSC0 (INSTANCE)              | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=0                                                   | functional clock |
| TIMER7            | FCLK                 | CLK_32K                        | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| TIMER7            | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |

## Table 4-251. Clock Integration for TIMER (continued)

<!-- image -->

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                                                                     | Description      |
|-------------------|----------------------|--------------------------|---------------------------------------------------------------------------------------------|------------------|
| TIMER7            | FCLK                 | CLK_32K_RC               | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| TIMER7            | FCLK                 | LFOSC0 (INSTANCE)        | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=1 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| TIMER7            | FCLK                 | CPSW0 (INSTANCE)         | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=10                                                  | functional clock |
| TIMER7            | FCLK                 | CPSW0 (INSTANCE)         | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=11                                                  | functional clock |
| TIMER7            | FCLK                 | MAIN_PLL0_HSDIV7_ CLKOUT | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=2                                                   | functional clock |
| TIMER7            | FCLK                 | CLK_12M_RC               | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=3                                                   | functional clock |
| TIMER7            | FCLK                 | MCU_EXT_REFCLK0          | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=4                                                   | functional clock |
| TIMER7            | FCLK                 | EXT_REFCLK1              | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=5                                                   | functional clock |
| TIMER7            | FCLK                 | CP_GEMAC_CPTS_R EF_CLK   | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=7                                                   | functional clock |
| TIMER7            | FCLK                 | MAIN_PLL1_HSDIV3_ CLKOUT | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=8                                                   | functional clock |
| TIMER7            | FCLK                 | MAIN_PLL2_HSDIV6_ CLKOUT | MAIN_CTRL_MMR_C FG0_TIMER7_CLKSE L[3:0]=9                                                   | functional clock |
| MCU_TIMER0        | ICLK                 | MCU_SYSCLK0/4            |                                                                                             | interface clock  |
| MCU_TIMER0        | FCLK                 | CLK_12M_RC               | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=0                                                | functional clock |
| MCU_TIMER0        | FCLK                 | HFOSC0 (INSTANCE)        | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=0                                                | functional clock |
| MCU_TIMER0        | FCLK                 | MCU_SYSCLK0              | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=1                                                | functional clock |
| MCU_TIMER0        | FCLK                 | CLK_12M_RC               | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=2                                                | functional clock |
| MCU_TIMER0        | FCLK                 | MCU_PLL0_HSDIV3_ CLKOUT  | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=3                                                | functional clock |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                        | Description      |
|-------------------|----------------------|--------------------------------|------------------------------------------------------------------------------------------------|------------------|
| MCU_TIMER0        | FCLK                 | MCU_EXT_REFCLK0                | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=4                                                   | functional clock |
| MCU_TIMER0        | FCLK                 | CLK_32K                        | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| MCU_TIMER0        | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| MCU_TIMER0        | FCLK                 | CLK_32K_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| MCU_TIMER0        | FCLK                 | LFOSC0 (INSTANCE)              | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| MCU_TIMER0        | FCLK                 | CPSW0 (INSTANCE)               | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=6                                                   | functional clock |
| MCU_TIMER0        | FCLK                 | CLK_32K_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER0_CL KSEL[2:0]=7                                                   | functional clock |
| MCU_TIMER1        | ICLK                 | MCU_SYSCLK0/4                  |                                                                                                | interface clock  |
| MCU_TIMER1        | FCLK                 | CLK_12M_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=0                                                   | functional clock |
| MCU_TIMER1        | FCLK                 | HFOSC0 (INSTANCE)              | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=0                                                   | functional clock |
| MCU_TIMER1        | FCLK                 | MCU_SYSCLK0                    | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=1                                                   | functional clock |
| MCU_TIMER1        | FCLK                 | CLK_12M_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=2                                                   | functional clock |
| MCU_TIMER1        | FCLK                 | MCU_PLL0_HSDIV3_ CLKOUT        | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=3                                                   | functional clock |
| MCU_TIMER1        | FCLK                 | MCU_EXT_REFCLK0                | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=4                                                   | functional clock |
| MCU_TIMER1        | FCLK                 | CLK_32K                        | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |

## Table 4-251. Clock Integration for TIMER (continued)

## Table 4-251. Clock Integration for TIMER (continued)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                        | Description      |
|-------------------|----------------------|--------------------------------|------------------------------------------------------------------------------------------------|------------------|
| MCU_TIMER1        | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| MCU_TIMER1        | FCLK                 | CLK_32K_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| MCU_TIMER1        | FCLK                 | LFOSC0 (INSTANCE)              | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| MCU_TIMER1        | FCLK                 | CPSW0 (INSTANCE)               | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=6                                                   | functional clock |
| MCU_TIMER1        | FCLK                 | CLK_32K_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER1_CL KSEL[2:0]=7                                                   | functional clock |
| MCU_TIMER2        | ICLK                 | MCU_SYSCLK0/4                  |                                                                                                | interface clock  |
| MCU_TIMER2        | FCLK                 | CLK_12M_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=0                                                   | functional clock |
| MCU_TIMER2        | FCLK                 | HFOSC0 (INSTANCE)              | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=0                                                   | functional clock |
| MCU_TIMER2        | FCLK                 | MCU_SYSCLK0                    | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=1                                                   | functional clock |
| MCU_TIMER2        | FCLK                 | CLK_12M_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=2                                                   | functional clock |
| MCU_TIMER2        | FCLK                 | MCU_PLL0_HSDIV3_ CLKOUT        | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=3                                                   | functional clock |
| MCU_TIMER2        | FCLK                 | MCU_EXT_REFCLK0                | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=4                                                   | functional clock |
| MCU_TIMER2        | FCLK                 | CLK_32K                        | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| MCU_TIMER2        | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                        | Description      |
|-------------------|----------------------|--------------------------------|------------------------------------------------------------------------------------------------|------------------|
| MCU_TIMER2        | FCLK                 | CLK_32K_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| MCU_TIMER2        | FCLK                 | LFOSC0 (INSTANCE)              | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| MCU_TIMER2        | FCLK                 | CPSW0 (INSTANCE)               | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=6                                                   | functional clock |
| MCU_TIMER2        | FCLK                 | CLK_32K_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER2_CL KSEL[2:0]=7                                                   | functional clock |
| MCU_TIMER3        | ICLK                 | MCU_SYSCLK0/4                  |                                                                                                | interface clock  |
| MCU_TIMER3        | FCLK                 | CLK_12M_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=0                                                   | functional clock |
| MCU_TIMER3        | FCLK                 | HFOSC0 (INSTANCE)              | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=0                                                   | functional clock |
| MCU_TIMER3        | FCLK                 | MCU_SYSCLK0                    | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL                                                               | functional clock |
| MCU_TIMER3        | FCLK                 | CLK_12M_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=2                                                   | functional clock |
| MCU_TIMER3        | FCLK                 | MCU_PLL0_HSDIV3_ CLKOUT        | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=3                                                   | functional clock |
| MCU_TIMER3        | FCLK                 | MCU_EXT_REFCLK0                | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=4                                                   | functional clock |
| MCU_TIMER3        | FCLK                 | CLK_32K                        | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| MCU_TIMER3        | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| MCU_TIMER3        | FCLK                 | CLK_32K_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |

## Table 4-251. Clock Integration for TIMER (continued)

## Table 4-251. Clock Integration for TIMER (continued)

<!-- image -->

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                          | Description      |
|-------------------|----------------------|--------------------------------|--------------------------------------------------------------------------------------------------|------------------|
| MCU_TIMER3        | FCLK                 | LFOSC0 (INSTANCE)              | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3   | functional clock |
| MCU_TIMER3        | FCLK                 | CPSW0 (INSTANCE)               | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=6                                                     | functional clock |
| MCU_TIMER3        | FCLK                 | CLK_32K_RC                     | MCU_CTRL_MMR_CF G0_MCU_TIMER3_CL KSEL[2:0]=7                                                     | functional clock |
| WKUP_TIMER0       | ICLK                 | DM_CLK/2                       |                                                                                                  | interface clock  |
| WKUP_TIMER0       | FCLK                 | CLK_12M_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=0                                                   | functional clock |
| WKUP_TIMER0       | FCLK                 | HFOSC0 (INSTANCE)              | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=0                                                   | functional clock |
| WKUP_TIMER0       | FCLK                 | DM_CLK                         | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=1                                                   | functional clock |
| WKUP_TIMER0       | FCLK                 | CLK_12M_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=2                                                   | functional clock |
| WKUP_TIMER0       | FCLK                 | MCU_PLL0_HSDIV3_ CLKOUT        | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=3                                                   | functional clock |
| WKUP_TIMER0       | FCLK                 | MCU_EXT_REFCLK0                | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=4                                                   | functional clock |
| WKUP_TIMER0       | FCLK                 | CLK_32K                        | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| WKUP_TIMER0       | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| WKUP_TIMER0       | FCLK                 | CLK_32K_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| WKUP_TIMER0       | FCLK                 | LFOSC0 (INSTANCE)              | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| WKUP_TIMER0       | FCLK                 | CPSW0 (INSTANCE)               | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=6                                                   | functional clock |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-251. Clock Integration for TIMER (continued)

| Module Instance   | Module Clock Input   | Source Clock                   | Source Control Register                                                                          | Description      |
|-------------------|----------------------|--------------------------------|--------------------------------------------------------------------------------------------------|------------------|
| WKUP_TIMER0       | FCLK                 | CLK_32K_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_TIMER0_ CLKSEL[2:0]=7                                                   | functional clock |
| WKUP_TIMER1       | ICLK                 | DM_CLK/2                       |                                                                                                  | interface clock  |
| WKUP_TIMER1       | FCLK                 | CLK_12M_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=0                                                   | functional clock |
| WKUP_TIMER1       | FCLK                 | HFOSC0 (INSTANCE)              | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=0                                                   | functional clock |
| WKUP_TIMER1       | FCLK                 | DM_CLK                         | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=1                                                   | functional clock |
| WKUP_TIMER1       | FCLK                 | CLK_12M_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=2                                                   | functional clock |
| WKUP_TIMER1       | FCLK                 | MCU_PLL0_HSDIV3_ CLKOUT        | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=3                                                   | functional clock |
| WKUP_TIMER1       | FCLK                 | MCU_EXT_REFCLK0                | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=4                                                   | functional clock |
| WKUP_TIMER1       | FCLK                 | CLK_32K                        | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=0 | functional clock |
| WKUP_TIMER1       | FCLK                 | MCU_HSDIV0_16FFT 32 (INSTANCE) | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=1 | functional clock |
| WKUP_TIMER1       | FCLK                 | CLK_32K_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=2 | functional clock |
| WKUP_TIMER1       | FCLK                 | LFOSC0 (INSTANCE)              | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=5 MCU_CTRL_MMR_CF G0_DEVICE_CLKOUT _32K_CTRL[1:0]=3 | functional clock |
| WKUP_TIMER1       | FCLK                 | CPSW0 (INSTANCE)               | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=6                                                   | functional clock |
| WKUP_TIMER1       | FCLK                 | CLK_32K_RC                     | WKUP_CTRL_MMR_C FG0_WKUP_TIMER1_ CLKSEL[2:0]=7                                                   | functional clock |

## Table 4-252. Reset Integration for TIMER

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| TIMER0            | PSC0     | TIMER0 reset  |
| TIMER1            | PSC0     | TIMER1 reset  |

## Table 4-252. Reset Integration for TIMER (continued)

| Module Instance   | Source    | Description       |
|-------------------|-----------|-------------------|
| TIMER2            | PSC0      | TIMER2 reset      |
| TIMER3            | PSC0      | TIMER3 reset      |
| TIMER4            | PSC0      | TIMER4 reset      |
| TIMER5            | PSC0      | TIMER5 reset      |
| TIMER6            | PSC0      | TIMER6 reset      |
| TIMER7            | PSC0      | TIMER7 reset      |
| MCU_TIMER0        | WKUP_PSC0 | MCU_TIMER0 reset  |
| MCU_TIMER1        | WKUP_PSC0 | MCU_TIMER1 reset  |
| MCU_TIMER2        | WKUP_PSC0 | MCU_TIMER2 reset  |
| MCU_TIMER3        | WKUP_PSC0 | MCU_TIMER3 reset  |
| WKUP_TIMER0       | PSC0      | WKUP_TIMER0 reset |
| WKUP_TIMER1       | PSC0      | WKUP_TIMER1 reset |

## Table 4-253. Hardware Requests for TIMER

| Module Instance   | Module Interrupt Signal             | Destination Interrupt Input                                     | Destination              | Description                   | Type   |
|-------------------|-------------------------------------|-----------------------------------------------------------------|--------------------------|-------------------------------|--------|
| TIMER0            | TIMER0_intr_pend_0                  | GICSS0_spi_152                                                  | GICSS0                   | TIMER0 interrupt request      | level  |
| TIMER0            | TIMER0_timer_pwm_ 0                 | TIMESYNC_EVENT_ ROUTER0_in_0                                    | TIMESYNC_EVENT_ ROUTER0  | TIMER0 interrupt request      | pulse  |
| TIMER1            | TIMER1_intr_pend_0                  | GICSS0_spi_153                                                  | GICSS0                   | TIMER1 interrupt request      | level  |
| TIMER1            | TIMER1_timer_pwm_ 0                 | TIMESYNC_EVENT_ ROUTER0_in_1                                    | TIMESYNC_EVENT_ ROUTER0  | TIMER1 interrupt request      | pulse  |
| TIMER2            | TIMER2_intr_pend_0                  | GICSS0_spi_154                                                  | GICSS0                   | TIMER2 interrupt request      | level  |
| TIMER2            | TIMER2_timer_pwm_ 0                 | TIMESYNC_EVENT_ ROUTER0_in_2                                    | TIMESYNC_EVENT_ ROUTER0  | TIMER2 interrupt request      | pulse  |
| TIMER3            | TIMER3_intr_pend_0                  | GICSS0_spi_155                                                  | GICSS0                   | TIMER3 interrupt request      | level  |
| TIMER3            | TIMER3_timer_pwm_ 0                 | TIMESYNC_EVENT_ ROUTER0_in_3                                    | TIMESYNC_EVENT_ ROUTER0  | TIMER3 interrupt request      | pulse  |
| TIMER4            | TIMER4_intr_pend_0                  | GICSS0_spi_156                                                  | GICSS0                   | TIMER4 interrupt request      | level  |
| TIMER5            | TIMER5_intr_pend_0                  | GICSS0_spi_157                                                  | GICSS0                   | TIMER5 interrupt request      | level  |
| TIMER6            | TIMER6_intr_pend_0                  | GICSS0_spi_158                                                  | GICSS0                   | TIMER6 interrupt request      | level  |
| TIMER7            | TIMER7_intr_pend_0                  | GICSS0_spi_159                                                  | GICSS0                   | TIMER7 interrupt request      | level  |
| MCU_TIMER0        | MCU_TIMER0_intr_pe nd_0             | MCU_M4FSS0_CORE 0_nvic_4                                        | MCU_M4FSS0_CORE 0        | MCU_TIMER0 interrupt request  | level  |
| MCU_TIMER1        | MCU_TIMER1_intr_pe nd_0             | MCU_M4FSS0_CORE 0_nvic_5                                        | MCU_M4FSS0_CORE 0        | MCU_TIMER1 interrupt request  | level  |
| MCU_TIMER2        | MCU_TIMER2_intr_pe nd_0             | MCU_M4FSS0_CORE 0_nvic_6                                        | MCU_M4FSS0_CORE 0        | MCU_TIMER2 interrupt request  | level  |
| MCU_TIMER3        | MCU_TIMER3_intr_pe nd_0             | MCU_M4FSS0_CORE 0_nvic_7                                        | MCU_M4FSS0_CORE 0        | MCU_TIMER3 interrupt request  | level  |
| WKUP_TIMER0       | WKUP_TIMER0_intr_ pend_0            | WKUP_R5FSS0_COR E0_intr_138                                     | WKUP_R5FSS0_COR E0       | WKUP_TIMER0 interrupt request | level  |
| WKUP_TIMER0       | WKUP_TIMER0_timer _clkstop_wakeup_0 | WKUP_R5FSS0_COR E0_intr_28                                      | WKUP_R5FSS0_COR E0       | WKUP_TIMER0 interrupt request | level  |
| WKUP_TIMER0       | WKUP_TIMER0_timer _clkstop_wakeup_0 | WKUP_DEEPSLEEP_ SOURCES0_Isam62_ dm_wakeup_deepslee p_sources_5 | WKUP_DEEPSLEEP_ SOURCES0 | WKUP_TIMER0 interrupt request | level  |
| WKUP_TIMER1       | WKUP_TIMER1_intr_ pend_0            | WKUP_R5FSS0_COR E0_intr_139                                     | WKUP_R5FSS0_COR E0       | WKUP_TIMER1 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-253. Hardware Requests for TIMER (continued)

| Module Instance   | Module Interrupt Signal             | Destination Interrupt Input                                     | Destination              | Description                   | Type   |
|-------------------|-------------------------------------|-----------------------------------------------------------------|--------------------------|-------------------------------|--------|
| WKUP_TIMER1       | WKUP_TIMER1_timer _clkstop_wakeup_0 | WKUP_R5FSS0_COR E0_intr_29                                      | WKUP_R5FSS0_COR E0       | WKUP_TIMER1 interrupt request | level  |
| WKUP_TIMER1       | WKUP_TIMER1_timer _clkstop_wakeup_0 | WKUP_DEEPSLEEP_ SOURCES0_Isam62_ dm_wakeup_deepslee p_sources_6 | WKUP_DEEPSLEEP_ SOURCES0 | WKUP_TIMER1 interrupt request | level  |