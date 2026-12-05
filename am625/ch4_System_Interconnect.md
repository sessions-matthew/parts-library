## 4.1 System Interconnect

## 4.1.1 cbass Integration

Table 4-1. CBASS Module Allocations

| Instance    | MAIN   | MCU   | WKUP   |
|-------------|--------|-------|--------|
| CBASS0      | ✓      |       |        |
| MCU_CBASS0  |        | ✓     |        |
| WKUP_CBASS0 |        |       | ✓      |

Table 4-2. Clock Integration for cbass

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| CBASS0            | CLK                  | MAIN_SYSCLK0/2 |                           | None          |
| CBASS0            | MAIN_SYSCLK0_2_C LK  | MAIN_SYSCLK0/2 |                           | None          |
| CBASS0            | MAIN_SYSCLK0_4_C LK  | MAIN_SYSCLK0/4 |                           | None          |
| MCU_CBASS0        | MCU_SYSCLK0_2_CL K   | MCU_SYSCLK0/2  |                           | None          |
| MCU_CBASS0        | MCU_SYSCLK0_4_CL K   | MCU_SYSCLK0/4  |                           | None          |
| MCU_CBASS0        | CLK                  | MCU_SYSCLK0/2  |                           | None          |
| WKUP_CBASS0       | DM_CLK_1_CLK         | DM_CLK         |                           | None          |
| WKUP_CBASS0       | DM_CLK_2_CLK         | DM_CLK/2       |                           | None          |
| WKUP_CBASS0       | DM_CLK_4_CLK         | DM_CLK/4       |                           | None          |
| WKUP_CBASS0       | DM_CLK_8_CLK         | DM_CLK/8       |                           | None          |
| WKUP_CBASS0       | MCU_SYSCLK0_2_CL K   | MCU_SYSCLK0/2  |                           | None          |
| WKUP_CBASS0       | MCU_SYSCLK0_4_CL K   | MCU_SYSCLK0/4  |                           | None          |
| WKUP_CBASS0       | CLK                  | DM_CLK         |                           | None          |
| WKUP_CBASS0       | MAIN_SYSCLK0_2_C LK  | DM_CLK/2       |                           | None          |
| WKUP_CBASS0       | MAIN_SYSCLK0_4_C LK  | DM_CLK/4       |                           | None          |

Table 4-3. Hardware Requests for cbass

| Module Instance   | Module Interrupt Signal         | Destination Interrupt Input   | Destination        | Description                   | Type   |
|-------------------|---------------------------------|-------------------------------|--------------------|-------------------------------|--------|
| CBASS0            | CBASS0_default_err_i ntr_0      | GICSS0_spi_133                | GICSS0             | CBASS0 interrupt request      | level  |
| CBASS0            | CBASS0_default_err_i ntr_0      | WKUP_R5FSS0_COR E0_intr_147   | WKUP_R5FSS0_COR E0 | CBASS0 interrupt request      | level  |
| MCU_CBASS0        | MCU_CBASS0_defaul t_err_intr_0  | GICSS0_spi_133                | GICSS0             | MCU_CBASS0 interrupt request  | level  |
| MCU_CBASS0        | MCU_CBASS0_defaul t_err_intr_0  | WKUP_R5FSS0_COR E0_intr_147   | WKUP_R5FSS0_COR E0 | MCU_CBASS0 interrupt request  | level  |
| MCU_CBASS0        | MCU_CBASS0_defaul t_err_intr_0  | MCU_M4FSS0_CORE 0_nvic_31     | MCU_M4FSS0_CORE 0  | MCU_CBASS0 interrupt request  | level  |
| MCU_CBASS0        | MCU_CBASS0_defaul t_err_intr_0  | WKUP_R5FSS0_COR E0_intr_148   | WKUP_R5FSS0_COR E0 | MCU_CBASS0 interrupt request  | level  |
| WKUP_CBASS0       | WKUP_CBASS0_defa ult_err_intr_0 | GICSS0_spi_133                | GICSS0             | WKUP_CBASS0 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-3. Hardware Requests for cbass (continued)

| Module Instance   | Module Interrupt Signal         | Destination Interrupt Input   | Destination        | Description                   | Type   |
|-------------------|---------------------------------|-------------------------------|--------------------|-------------------------------|--------|
| WKUP_CBASS0       | WKUP_CBASS0_defa ult_err_intr_0 | WKUP_R5FSS0_COR E0_intr_147   | WKUP_R5FSS0_COR E0 | WKUP_CBASS0 interrupt request | level  |

## 4.1.2 cbass\_central Integration

## Table 4-4. CBASS\_CENTRAL Module Allocations

| Instance       | MAIN   | MCU   | WKUP   |
|----------------|--------|-------|--------|
| CBASS_CENTRAL2 | ✓      |       |        |

## Table 4-5. Clock Integration for cbass\_central

| Module Instance   | Module Clock Input   | Source Clock                | Source Control Register   | Description   |
|-------------------|----------------------|-----------------------------|---------------------------|---------------|
| CBASS_CENTRAL2    | HSM_CLK_1_CLK        | MAIN_PLL15_HSDIV0 _CLKOUT   |                           | None          |
| CBASS_CENTRAL2    | HSM_CLK_2_CLK        | MAIN_PLL15_HSDIV0 _CLKOUT/2 |                           | None          |
| CBASS_CENTRAL2    | HSM_CLK_4_CLK        | MAIN_PLL15_HSDIV0 _CLKOUT/4 |                           | None          |
| CBASS_CENTRAL2    | MCU_SYSCLK0_2_CL K   | MCU_SYSCLK0/2               |                           | None          |
| CBASS_CENTRAL2    | CLK                  | MAIN_PLL15_HSDIV0 _CLKOUT   |                           | None          |
| CBASS_CENTRAL2    | MAIN_SYSCLK0_2_C LK  | MAIN_SYSCLK0/2              |                           | None          |

## Table 4-6. Hardware Requests for cbass\_central

| Module Instance   | Module Interrupt Signal            | Destination Interrupt Input   | Destination        | Description                      | Type   |
|-------------------|------------------------------------|-------------------------------|--------------------|----------------------------------|--------|
| CBASS_CENTRAL2    | CBASS_CENTRAL2_ default_err_intr_0 | GICSS0_spi_133                | GICSS0             | CBASS_CENTRAL2 interrupt request | level  |
| CBASS_CENTRAL2    | CBASS_CENTRAL2_ default_err_intr_0 | WKUP_R5FSS0_COR E0_intr_147   | WKUP_R5FSS0_COR E0 | CBASS_CENTRAL2 interrupt request | level  |

## 4.1.3 cbass\_dbg Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| CBASS_DBG0 | ✓      |       |        |

## Table 4-7. CBASS\_DBG Module Allocations

## Table 4-8. Clock Integration for cbass\_dbg

| Module Instance   | Module Clock Input   | Source Clock              | Source Control Register   | Description   |
|-------------------|----------------------|---------------------------|---------------------------|---------------|
| CBASS_DBG0        | HSM_CLK_1_CLK        | MAIN_PLL15_HSDIV0 _CLKOUT |                           | None          |
| CBASS_DBG0        | CLK                  | MAIN_SYSCLK0/4            |                           | None          |
| CBASS_DBG0        | MAIN_SYSCLK0_2_C LK  | MAIN_SYSCLK0/2            |                           | None          |
| CBASS_DBG0        | MAIN_SYSCLK0_4_C LK  | MAIN_SYSCLK0/4            |                           | None          |

## Table 4-9. Hardware Requests for cbass\_dbg

| Module Instance   | Module Interrupt Signal        | Destination Interrupt Input   | Destination        | Description                  | Type   |
|-------------------|--------------------------------|-------------------------------|--------------------|------------------------------|--------|
| CBASS_DBG0        | CBASS_DBG0_defaul t_err_intr_0 | GICSS0_spi_133                | GICSS0             | CBASS_DBG0 interrupt request | level  |
| CBASS_DBG0        | CBASS_DBG0_defaul t_err_intr_0 | WKUP_R5FSS0_COR E0_intr_147   | WKUP_R5FSS0_COR E0 | CBASS_DBG0 interrupt request | level  |

## 4.1.4 cbass\_fw Integration

## Table 4-10. CBASS\_FW Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| CBASS_FW0  | ✓      |       |        |

## Table 4-11. Clock Integration for cbass\_fw

| Module Instance   | Module Clock Input   | Source Clock                | Source Control Register   | Description   |
|-------------------|----------------------|-----------------------------|---------------------------|---------------|
| CBASS_FW0         | DM_CLK_1_CLK         | DM_CLK                      |                           | None          |
| CBASS_FW0         | DM_CLK_4_CLK         | DM_CLK/4                    |                           | None          |
| CBASS_FW0         | HSM_CLK_1_CLK        | MAIN_PLL15_HSDIV0 _CLKOUT   |                           | None          |
| CBASS_FW0         | HSM_CLK_2_CLK        | MAIN_PLL15_HSDIV0 _CLKOUT/2 |                           | None          |
| CBASS_FW0         | HSM_CLK_4_CLK        | MAIN_PLL15_HSDIV0 _CLKOUT/4 |                           | None          |
| CBASS_FW0         | MCU_SYSCLK0_2_CL K   | MCU_SYSCLK0/2               |                           | None          |
| CBASS_FW0         | CLK                  | MAIN_PLL15_HSDIV0 _CLKOUT/2 |                           | None          |
| CBASS_FW0         | MAIN_SYSCLK0_2_C LK  | MAIN_SYSCLK0/2              |                           | None          |
| CBASS_FW0         | MAIN_SYSCLK0_4_C LK  | MAIN_SYSCLK0/4              |                           | None          |

## 4.1.5 cbass\_infra Integration

## Table 4-12. CBASS\_INFRA Module Allocations

| Instance     | MAIN   | MCU   | WKUP   |
|--------------|--------|-------|--------|
| CBASS_INFRA1 | ✓      |       |        |

## Table 4-13. Clock Integration for cbass\_infra

| Module Instance   | Module Clock Input   | Source Clock    | Source Control Register   | Description   |
|-------------------|----------------------|-----------------|---------------------------|---------------|
| CBASS_INFRA1      | CLK                  | MAIN_SYSCLK0/4  |                           | None          |
| CBASS_INFRA1      | MAIN_SYSCLK0_16_ CLK | MAIN_SYSCLK0/16 |                           | None          |
| CBASS_INFRA1      | MAIN_SYSCLK0_4_C LK  | MAIN_SYSCLK0/4  |                           | None          |

## Table 4-14. Hardware Requests for cbass\_infra

| Module Instance   | Module Interrupt Signal          | Destination Interrupt Input   | Destination   | Description                    | Type   |
|-------------------|----------------------------------|-------------------------------|---------------|--------------------------------|--------|
| CBASS_INFRA1      | CBASS_INFRA1_defa ult_err_intr_0 | GICSS0_spi_133                | GICSS0        | CBASS_INFRA1 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-14. Hardware Requests for cbass\_infra (continued)

| Module Instance   | Module Interrupt Signal          | Destination Interrupt Input   | Destination        | Description                    | Type   |
|-------------------|----------------------------------|-------------------------------|--------------------|--------------------------------|--------|
| CBASS_INFRA1      | CBASS_INFRA1_defa ult_err_intr_0 | WKUP_R5FSS0_COR E0_intr_147   | WKUP_R5FSS0_COR E0 | CBASS_INFRA1 interrupt request | level  |

## 4.1.6 cbass\_ipcss Integration

## Table 4-15. CBASS\_IPCSS Module Allocations

| Instance     | MAIN   | MCU   | WKUP   |
|--------------|--------|-------|--------|
| CBASS_IPCSS0 | ✓      |       |        |

## Table 4-16. Clock Integration for cbass\_ipcss

| Module Instance   | Module Clock Input   | Source Clock                | Source Control Register   | Description   |
|-------------------|----------------------|-----------------------------|---------------------------|---------------|
| CBASS_IPCSS0      | DM_CLK_1_CLK         | DM_CLK                      |                           | None          |
| CBASS_IPCSS0      | HSM_CLK_1_CLK        | MAIN_PLL15_HSDIV0 _CLKOUT   |                           | None          |
| CBASS_IPCSS0      | HSM_CLK_2_CLK        | MAIN_PLL15_HSDIV0 _CLKOUT/2 |                           | None          |
| CBASS_IPCSS0      | CLK                  | MAIN_PLL15_HSDIV0 _CLKOUT/2 |                           | None          |
| CBASS_IPCSS0      | MAIN_SYSCLK0_2_C LK  | MAIN_SYSCLK0/2              |                           | None          |

## Table 4-17. Hardware Requests for cbass\_ipcss

| Module Instance   | Module Interrupt Signal          | Destination Interrupt Input   | Destination        | Description                    | Type   |
|-------------------|----------------------------------|-------------------------------|--------------------|--------------------------------|--------|
| CBASS_IPCSS0      | CBASS_IPCSS0_defa ult_err_intr_0 | GICSS0_spi_133                | GICSS0             | CBASS_IPCSS0 interrupt request | level  |
| CBASS_IPCSS0      | CBASS_IPCSS0_defa ult_err_intr_0 | WKUP_R5FSS0_COR E0_intr_147   | WKUP_R5FSS0_COR E0 | CBASS_IPCSS0 interrupt request | level  |

## 4.1.7 cbass\_mcasp Integration

## Table 4-18. CBASS\_MCASP Module Allocations

| Instance     | MAIN   | MCU   | WKUP   |
|--------------|--------|-------|--------|
| CBASS_MCASP0 | ✓      |       |        |

## Table 4-19. Clock Integration for cbass\_mcasp

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| CBASS_MCASP0      | CLK                  | MAIN_SYSCLK0/2 |                           | None          |
| CBASS_MCASP0      | MAIN_SYSCLK0_2_C LK  | MAIN_SYSCLK0/2 |                           | None          |

## Table 4-20. Hardware Requests for cbass\_mcasp

| Module Instance   | Module Interrupt Signal          | Destination Interrupt Input   | Destination        | Description                    | Type   |
|-------------------|----------------------------------|-------------------------------|--------------------|--------------------------------|--------|
| CBASS_MCASP0      | CBASS_MCASP0_def ault_err_intr_0 | GICSS0_spi_133                | GICSS0             | CBASS_MCASP0 interrupt request | level  |
| CBASS_MCASP0      | CBASS_MCASP0_def ault_err_intr_0 | WKUP_R5FSS0_COR E0_intr_147   | WKUP_R5FSS0_COR E0 | CBASS_MCASP0 interrupt request | level  |

## 4.1.8 cbass\_misc\_peri Integration

## Table 4-21. CBASS\_MISC\_PERI Module Allocations

| Instance         | MAIN   | MCU   | WKUP   |
|------------------|--------|-------|--------|
| CBASS_MISC_PERI0 | ✓      |       |        |

## Table 4-22. Clock Integration for cbass\_misc\_peri

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| CBASS_MISC_PERI0  | CLK                  | MAIN_SYSCLK0/4 |                           | None          |
| CBASS_MISC_PERI0  | MAIN_SYSCLK0_2_C LK  | MAIN_SYSCLK0/2 |                           | None          |
| CBASS_MISC_PERI0  | MAIN_SYSCLK0_4_C LK  | MAIN_SYSCLK0/4 |                           | None          |

## Table 4-23. Hardware Requests for cbass\_misc\_peri

| Module Instance   | Module Interrupt Signal              | Destination Interrupt Input   | Destination        | Description                        | Type   |
|-------------------|--------------------------------------|-------------------------------|--------------------|------------------------------------|--------|
| CBASS_MISC_PERI0  | CBASS_MISC_PERI0 _default_err_intr_0 | GICSS0_spi_133                | GICSS0             | CBASS_MISC_PERI0 interrupt request | level  |
| CBASS_MISC_PERI0  | CBASS_MISC_PERI0 _default_err_intr_0 | WKUP_R5FSS0_COR E0_intr_147   | WKUP_R5FSS0_COR E0 | CBASS_MISC_PERI0 interrupt request | level  |

## 4.1.9 cbass\_safe Integration

| Instance         | MAIN   | MCU   | WKUP   |
|------------------|--------|-------|--------|
| WKUP_CBASS_SAFE1 |        |       | ✓      |

## Table 4-24. CBASS\_SAFE Module Allocations

## Table 4-25. Clock Integration for cbass\_safe

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register   | Description   |
|-------------------|----------------------|----------------|---------------------------|---------------|
| WKUP_CBASS_SAFE 1 | MCU_SYSCLK0_4_CL K   | MCU_SYSCLK0/4  |                           | None          |
| WKUP_CBASS_SAFE 1 | CLK                  | MCU_SYSCLK0/4  |                           | None          |

## Table 4-26. Hardware Requests for cbass\_safe

| Module Instance   | Module Interrupt Signal              | Destination Interrupt Input   | Destination        | Description                        | Type   |
|-------------------|--------------------------------------|-------------------------------|--------------------|------------------------------------|--------|
| WKUP_CBASS_SAFE 1 | WKUP_CBASS_SAFE 1_default_err_intr_0 | MCU_M4FSS0_CORE 0_nvic_31     | MCU_M4FSS0_CORE 0  | WKUP_CBASS_SAFE1 interrupt request | level  |
| WKUP_CBASS_SAFE 1 | WKUP_CBASS_SAFE 1_default_err_intr_0 | WKUP_R5FSS0_COR E0_intr_148   | WKUP_R5FSS0_COR E0 | WKUP_CBASS_SAFE1 interrupt request | level  |

<!-- image -->