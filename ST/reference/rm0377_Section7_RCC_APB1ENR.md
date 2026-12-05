Bit 6 Reserved, must be kept at reset value.

Bit 5 TIM22EN:

TIM22 timer clock enable bit

This bit is set and cleared by software.

0:TIM22 clock disabled

1: TIM22 clock enabled

Bits 4:3 Reserved, must be kept at reset value.

Bit 2 TIM21EN: TIM21 timer clock enable bit

This bit is set and cleared by software.

0: TIM21 clock disabled

1: TIM21 clock enabled

Bit 1 Reserved, must be kept at reset value.

Bit 0 SYSCFGEN: System configuration controller clock enable bit

This bit is set and cleared by software.

0: System configuration controller clock disabled

1: System configuration controller clock enabled

<!-- image -->

## 7.3.14 APB1 peripheral clock enable register (RCC\_APB1ENR)

Address: 0x38

Reset value: 0x0000 0000

Access: word, half-word and byte access

No wait state, except if the access occurs while an access to a peripheral on APB1 domain is on going. In this case, wait states are inserted until this access to APB1 peripheral is finished.

Note:

When the peripheral clock is not active, the peripheral register values may not be readable by software and the returned value is always 0x0.

| 31        | 30      | 29   | 28     | 27      | 26   | 25   | 24   | 23   | 22      | 21      | 20        | 19        | 18         | 17        | 16      |
|-----------|---------|------|--------|---------|------|------|------|------|---------|---------|-----------|-----------|------------|-----------|---------|
| LPTIM1 EN | I2C3E N | Res. | PWRE N | Res     | Res. | Res. | Res. | Res. | I2C2E N | I2C1E N | USART5 EN | USART4 EN | LPUART1 EN | USART2 EN | Res.    |
| rw        | rw      |      | rw     |         |      |      |      |      | rw      | rw      | rw        | rw        | rw         | rw        |         |
| 15        | 14      | 13   | 12     | 11      | 10   | 9    | 8    | 7    | 6       | 5       | 4         | 3         | 2          | 1         | 0       |
| Res.      | SPI2E N | Res. | Res.   | WWDG EN | Res. | Res. | Res. | Res. | Res.    | TIM7E N | TIM6EN    | Res.      | Res.       | TIM3EN    | TIM2E N |
|           | rw      |      |        | rw      |      |      |      |      |         | rw      | rw        |           |            | rw        | rw      |

## Bit 31 LPTIM1EN:

Low-power timer clock enable bit

This bit is set and cleared by software.

0: Low-power timer clock disabled

1: Low-power timer clock enabled

## Bit 30 I2C3EN: I2C3 clock enable bit

This bit is set and cleared by software.

0: I2C3 clock disabled

1: I2C3 clock enabled

Bit 28 PWREN:

Power interface clock enable bit

This bit is set and cleared by software.

0: Power interface clock disabled

1: Power interface clock enabled

Bit 27 Reserved, must be kept at reset value.

Bits 26:23 Reserved, must be kept at reset value.

Bit 22

I2C2EN:

I2C2 clock enable bit

This bit is set and cleared by software.

0: I2C2 clock disabled

1: I2C2 clock enabled

## Bit 21 I2C1EN: I2C1 clock enable bit

This bit is set and cleared by software.

0: I2C1 clock disabled

1: I2C1 clock enabled

Bit 20 USART5EN:

USART5 clock enable bit

This bit is set and cleared by software.

0: USART5 clock disabled

1: USART5 clock enabled

<!-- image -->

215

Bit 19 USART4EN: USART4 clock enable bit

This bit is set and cleared by software.

0: USART4 clock disabled

1: USART4 clock enabled

Bit 18 LPUART1EN: LPUART1 clock enable bit

This bit is set and cleared by software.

0: LPUART1 clock disabled

1: LPUART1 clock enabled

Bit 17 USART2EN:

USART2 clock enable bit

This bit is set and cleared by software.

0: USART2 clock disabled

1: USART2 clock enabled

Bits 16:15 Reserved, must be kept at reset value.

Bit 14 SPI2EN:

SPI2 clock enable bit

This bit is set and cleared by software.

0: SPI2 clock disabled

1: SPI2 clock enabled

Bits 13:12 Reserved, must be kept at reset value.

Bit 11 WWDGEN:

Window watchdog clock enable bit

This bit is set and cleared by software.

0: Window watchdog clock disabled

1: Window watchdog clock enabled

Bits 10:9 Reserved, must be kept at reset value.

Bits 8:6 Reserved, must be kept at reset value.

Bit 5 TIM7EN:

Timer 7 clock enable bit

Set and cleared by software.

0: Timer 7 clock disabled

1: Timer 7 clock enabled

Bit 4 TIM6EN:

Timer 6 clock enable bit

Set and cleared by software.

0: Timer 6 clock disabled

1: Timer 6 clock enabled

Bits 3:2 Reserved, must be kept at reset value.

Bit 1 TIM3EN: Timer3 clock enable bit

Set and cleared by software.

0: Timer3 clock disabled

1: Timer3 clock enabled

Bit 0 TIM2EN:

Timer2 clock enable bit

Set and cleared by software.

0: Timer2 clock disabled

1: Timer2 clock enabled

<!-- image -->

## 7.3.15 GPIO clock enable in Sleep mode register (RCC\_IOPSMENR)

Address: 0x3C

Reset value: the bits corresponding to the available GPIO ports are set

Access: no wait state, word, half-word and byte access

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   | 23        | 22   | 21   | 20        | 19        | 18        | 17        | 16        |
|------|------|------|------|------|------|------|------|-----------|------|------|-----------|-----------|-----------|-----------|-----------|
| Res. | Res. | Res. | Res. | Res. | Res. | Res. | Res. | Res.      | Res. | Res. | Res.      | Res.      | Res.      | Res.      | Res.      |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    | 7         | 6    | 5    | 4         | 3         | 2         | 1         | 0         |
| Res. | Res. | Res. | Res. | Res. | Res. | Res. | Res. | IOPHS MEN | Res. | Res. | IOPES MEN | IOPDS MEN | IOPCS MEN | IOPBS MEN | IOPAS MEN |
|      |      |      |      |      |      |      |      | rw        |      |      | rw        | rw        | rw        | rw        | rw        |

Bits 31: 8 Reserved, must be kept at reset value.

Bit 7 IOPHSMEN: Port H clock enable during Sleep mode bit

This bit is set and cleared by software.

0: Port H clock is disabled in Sleep mode

1: Port H clock is enabled in Sleep mode (if enabled by IOPHEN)

Bits 6:5 Reserved, must be kept at reset value.

Bit 4 IOPESMEN:

Port E clock enable during Sleep mode bit

This bit is set and cleared by software.

0: Port E clock is disabled in Sleep mode

1: Port E clock is enabled in Sleep mode (if enabled by IOPDEN)

Bit 3 IOPDSMEN: Port D clock enable during Sleep mode bit

This bit is set and cleared by software.

0: Port D clock is disabled in Sleep mode

1: Port D clock is enabled in Sleep mode (if enabled by IOPDEN)

- Bit 2 IOPCSMEN: Port C clock enable during Sleep mode bit

This bit is set and cleared by software.

0: Port C clock is disabled in Sleep mode

1: Port C clock is enabled in Sleep mode (if enabled by IOPCEN)

- Bit 1 IOPBSMEN:

Port B clock enable during Sleep mode bit

This bit is set and cleared by software.

0: Port B clock is disabled in Sleep mode

1: Port B clock is enabled in Sleep mode (if enabled by IOPBEN)

## Bit 0 IOPASMEN: Port A clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: Port A clock is disabled in Sleep mode

1: Port A clock is enabled in Sleep mode (if enabled by IOPAEN)

<!-- image -->

215

## 7.3.16 AHB peripheral clock enable in Sleep mode register (RCC\_AHBSMENR)

Address: 0x40

Reset value: the bits corresponding to the available peripherals are set

Access: no wait state, word, half-word and byte access

<!-- image -->

| 31   | 30   | 29   | 28       | 27   | 26   | 25        | 24        | 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16       |
|------|------|------|----------|------|------|-----------|-----------|------|------|------|------|------|------|------|----------|
| Res. | Res. | Res. | Res.     | Res. | Res. | Res.      | CRYP SMEN | Res. | Res. | Res. | Res. | Res. | Res. | Res. | Res.     |
| 15   | 14   | 13   | 12       | 11   | 10   | 9         | 8         | 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0        |
| Res. | Res. | Res. | CRC SMEN | Res. | Res. | SRAM SMEN | MIF SMEN  | Res. | Res. | Res. | Res. | Res. | Res. | Res. | DMA SMEN |
|      |      |      | rw       |      |      | rw        | rw        |      |      |      |      |      |      |      | rw       |

Bits 31:25 Reserved, must be kept at reset value.

Bit 24 CRYPSMEN: Crypto clock enable during Sleep mode bit

This bit is set and reset by software.

- 0: Crypto clock disabled in Sleep mode
- 1: Crypto clock enabled in Sleep mode

Bits 23:20 Reserved, must be kept at reset value.

Bits 19:16 Reserved, must be kept at reset value.

Bits 15: 13 Reserved, must be kept at reset value.

Bit 12 CRCSMEN: CRC clock enable during Sleep mode bit

This bit is set and reset by software.

- 0: Test integration module clock disabled in Sleep mode
- 1: Test integration module clock enabled in Sleep mode (if enabled by CRCEN)

Bits 11:10 Reserved, must be kept at reset value.

Bit 9 SRAMSMEN: SRAM interface clock enable during Sleep mode bit

This bit is set and reset by software.

0: NVM interface clock disabled in Sleep mode

1: NVM interface clock enabled in Sleep mode

Bit 8 MIFSMEN: NVM interface clock enable during Sleep mode bit

This bit is set and reset by software.

- 0: NVM interface clock disabled in Sleep mode
- 1: NVM interface clock enabled in Sleep mode

Bits 7:1 Reserved, must be kept at reset value.

Bit 0 DMASMEN:

DMA clock enable during Sleep mode bit

This bit is set and reset by software.

0: DMA clock disabled in Sleep mode

1: DMA clock enabled in Sleep mode

<!-- image -->

## 7.3.17 APB2 peripheral clock enable in Sleep mode register (RCC\_APB2SMENR)

Address: 0x44

Reset value: the bits corresponding to the available peripherals are set.

Access: no wait state, word, half-word and byte access

<!-- image -->

| 31   | 30          | 29   | 28        | 27   | 26   | 25       | 24   | 23   | 22       | 21         | 20   | 19   | 18         | 17   | 16         |
|------|-------------|------|-----------|------|------|----------|------|------|----------|------------|------|------|------------|------|------------|
| Res. | Res.        | Res. | Res.      | Res. | Res. | Res.     | Res. | Res. | DBG SMEN | Res.       | Res. | Res. | Res.       | Res. | Res.       |
|      |             |      |           |      |      |          |      |      | rw       |            |      |      |            |      |            |
| 15   | 14          | 13   | 12        | 11   | 10   | 9        | 8    | 7    | 6        | 5          | 4    | 3    | 2          | 1    | 0          |
| Res. | USART1 SMEN | Res. | SPI1 SMEN | Res. | Res. | ADC SMEN | Res. | Res. | Res.     | TIM22 SMEN | Res. | Res. | TIM21 SMEN | Res. | SYSCF SMEN |
|      | rw          |      | rw        |      |      | rw       |      |      |          | rw         |      |      | rw         |      | rw         |

Bits 31:23 Reserved, must be kept at reset value.

Bit 22 DBGSMEN:

DBG clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: DBG clock disabled in Sleep mode

1: DBG clock enabled in Sleep mode (if enabled by DBGEN)

Bits 21:15 Reserved, must be kept at reset value.

Bit 14 USART1SMEN:

USART1 clock enable during Sleep mode bit

This bit is set and cleared by software.

0: USART1 clock disabled in Sleep mode

1: USART1 clock enabled in Sleep mode (if enabled by USART1EN)

- Bit 13 Reserved, must be kept at reset value.

Bit 12 SPI1SMEN: SPI1 clock enable during Sleep mode bit

This bit is set and cleared by software.

0: SPI1 clock disabled in Sleep mode

1: SPI1 clock enabled in Sleep mode (if enabled by SPI1EN)

Bits 11:10 Reserved, must be kept at reset value.

Bit 9 ADCSMEN: ADC clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: ADC clock disabled in Sleep mode
- 1: ADC clock enabled in Sleep mode (if enabled by ADCEN)

Bits 8:6 Reserved, must be kept at reset value.

Bit 5 TIM22SMEN: TIM22 timer clock enable during Sleep mode bit

This bit is set and cleared by software.

0:TIM22 clock disabled in Sleep mode

1: TIM22 clock enabled in Sleep mode (if enabled by TIM22EN)

Bits 4:3 Reserved, must be kept at reset value.

<!-- image -->

215

Bit 2 TIM21SMEN: TIM21 timer clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: TIM21 clock disabled in Sleep mode

1: TIM21 clock enabled in Sleep mode (if enabled by TIM21EN)

Bit 1 Reserved, must be kept at reset value.

Bit 0 SYSCFGSMEN: System configuration controller clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: System configuration controller clock disabled in Sleep mode
- 1: System configuration controller clock enabled in Sleep mode

## 7.3.18 APB1 peripheral clock enable in Sleep mode register (RCC\_APB1SMENR)

Note:

Address: 0x48

Reset value: the bits corresponding to the available peripherals are set

Access: no wait state, word, half-word and byte access

| 31          | 30        | 29   | 28       | 27        | 26   | 25   | 24   | 23   | 22        | 21        | 20          | 19          | 18           | 17          | 16        |
|-------------|-----------|------|----------|-----------|------|------|------|------|-----------|-----------|-------------|-------------|--------------|-------------|-----------|
| LPTIM1 SMEN | I2C3S MEN | Res. | PWRS MEN | Res.      | Res. | Res. | Res. | Res. | I2C2S MEN | I2C1S MEN | USART5 SMEN | USART4 SMEN | LPUART1 SMEN | USART2 SMEN | Res.      |
| rw          | rw        |      | rw       |           |      |      |      |      | rw        | rw        | rw          | rw          | rw           | rw          |           |
| 15          | 14        | 13   | 12       | 11        | 10   | 9    | 8    | 7    | 6         | 5         | 4           | 3           | 2            | 1           | 0         |
| Res.        | SPI2S MEN | Res. | Res.     | WWDG SMEN | Res. | Res. | Res. | Res. |           | TIM7S MEN | TIM6SM EN   | Res.        | Res.         | TIM3SM EN   | TIM2S MEN |
|             | rw        |      |          | rw        |      |      |      |      |           | rw        | rw          |             |              | rw          | rw        |

Bit 31 LPTIM1SMEN:

Low-power timer clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: Low-power timer clock disabled in Sleep mode

- 1: Low-power timer clock enabled in Sleep mode (if enabled by LPTIM1EN)

Bit 30 I2C3SMEN: I2C3 clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: I2C3 clock disabled in Sleep mode

1: I2C3 clock enabled in Sleep mode (if enabled by I2C3EN)

Bit 29 Reserved, must be kept at reset value.

Bit 28 PWRSMEN:

Power interface clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: Power interface clock disabled in Sleep mode

- 1: Power interface clock enabled in Sleep mode (if enabled by PWREN)

Bit 27 Reserved, must be kept at reset value.

Bits 26:23 Reserved, must be kept at reset value.

Bit 22 I2C2SMEN: I2C2 clock enable during Sleep mode bit

This bit is set and cleared by software.

0: I2C2 clock disabled in Sleep mode

1: I2C2 clock enabled in Sleep mode (if enabled by I2C2EN)

<!-- image -->

<!-- image -->

Bit 21 I2C1SMEN: I2C1 clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: I2C1 clock disabled in Sleep mode
- 1: I2C1 clock enabled in Sleep mode (if enabled by I2C1EN)

Bit 20 USART5SMEN: USART5 clock enable during Sleep mode bit

This bit is set and cleared by software.

0: USART5 clock disabled in Sleep mode

1: USART5 clock enabled in Sleep mode (if enabled by USART5EN)

Bit 19 USART4SMEN: USART4 clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: USART4 clock disabled in Sleep mode
- 1: USART4 clock enabled in Sleep mode (if enabled by USART4EN)

Bit 18 LPUART1SMEN: LPUART1 clock enable during Sleep mode bit

This bit is set and cleared by software.

0: LPUART1 clock disabled in Sleep mode

1: LPUART1 clock enabled in Sleep mode (if enabled by LPUART1EN)

Bit 17 USART2SMEN: USART2 clock enable during Sleep mode bit

This bit is set and cleared by software.

0: USART2 clock disabled in Sleep mode

1: USART2 clock enabled in Sleep mode (if enabled by USART2EN)

Bits 16:15 Reserved, must be kept at reset value.

Bit 14

SPI2SMEN:

SPI2 clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: SPI2 clock disabled in Sleep mode
- 1: SPI2 clock enabled in Sleep mode (if enabled by SPI2SEN)

Bits 13:12 Reserved, must be kept at reset value.

Bit 11 WWDGSMEN: Window watchdog clock enable during Sleep mode bit

This bit is set and cleared by software.

- 0: Window watchdog clock disabled in Sleep mode

1: Window watchdog clock enabled in Sleep mode (if enabled by WWDGEN)

Bits 10:9 Reserved, must be kept at reset value.

Bits 8:6 Reserved, must be kept at reset value.

Bit 5 TIM7SMEN: Timer 7 clock enable during Sleep mode bit

Set and cleared by software.

- 0: Timer 7 clock disabled in Sleep mode

1: Timer 7 clock enabled in Sleep mode (if enabled by TIM7EN)

Bit 4 TIM6SMEN: Timer 6 clock enable during Sleep mode bit

Set and cleared by software.

- 0: Timer 6 clock disabled in Sleep mode

1: Timer 6 clock enabled in Sleep mode (if enabled by TIM6EN)

215

Bits 3:2 Reserved, must be kept at reset value.

Bit 1 TIM3SMEN:

Timer3 clock enable during Sleep mode bit

Set and cleared by software.

0: Timer3 clock disabled in Sleep mode

1: Timer3 clock enabled in Sleep mode (if enabled by TIM3EN)

Bit 0 TIM2SMEN: Timer2 clock enable during Sleep mode bit

Set and cleared by software.

0: Timer2 clock disabled in Sleep mode

1: Timer2 clock enabled in Sleep mode (if enabled by TIM2EN)

## 7.3.19 Clock configuration register (RCC\_CCIPR)

Address: 0x4C

Reset value: 0x0000 0000

Access: no wait state, word, half-word and byte access

| 31   | 30   | 29        | 28        | 27           | 26           | 25   | 24   | 23   | 22   | 21   | 20   | 19          | 18          | 17          | 16          |
|------|------|-----------|-----------|--------------|--------------|------|------|------|------|------|------|-------------|-------------|-------------|-------------|
| Res. | Res. | Res.      | Res.      | Res.         | Res.         | Res. | Res. | Res. | Res. | Res. | Res. | LPTIM1 SEL1 | LPTIM1S EL0 | I2C3SE L1   | I2C3SE L0   |
|      |      |           |           |              |              |      |      |      |      |      |      | rw          | rw          | rw          | rw          |
| 15   | 14   | 13        | 12        | 11           | 10           | 9    | 8    | 7    | 6    | 5    | 4    | 3           | 2           | 1           | 0           |
| Res. | Res. | I2C1 SEL1 | I2C1 SEL0 | LPUART1 SEL1 | LPUART1 SEL0 | Res. | Res. | Res. | Res. | Res. | Res. | USART2 SEL1 | USART2 SEL0 | USART1 SEL1 | USART1 SEL0 |
|      |      | rw        | rw        | rw           | rw           |      |      |      |      |      |      | rw          | rw          | rw          | rw          |

Bits 31:26 Reserved, must be kept at reset value.

Bits 25:20

Reserved, must be kept at reset value.

Bits 19:18 LPTIM1SEL: Low-power Timer clock source selection bits

This bit is set and cleared by software.

00: APB clock selected as LP Timer clock

01: LSI clock selected as LP Timer clock

10: HSI16 clock selected as LP Timer clock

11: LSE clock selected as LP Timer clock

Bits 17:16 I2C3SEL: I2C3 clock source selection bits

This bit is set and cleared by software.

00: APB clock selected as I2C3 clock

01: System clock selected as I2C3 clock

10: HSI16 clock selected as I2C3 clock

11: not used

Bits 15:14 Reserved, must be kept at reset value.

Bits 13:12

I2C1SEL:

I2C1 clock source selection bits

This bit is set and cleared by software.

00: APB clock selected as I2C1 clock

01: System clock selected as I2C1 clock

10: HSI16 clock selected as I2C1 clock

11: not used

<!-- image -->

Note:

## Bits 11:10 LPUART1SEL: LPUART1 clock source selection bits

This bit is set and cleared by software.

00: APB clock selected as LPUART1 clock

01: System clock selected as LPUART1 clock

10: HSI16 clock selected as LPUART1 clock

11: LSE clock selected as LPUART1 clock

Bits 9:4 Reserved, must be kept at reset value.

Bits 3:2 USART2SEL: USART2 clock source selection bits

This bit is set and cleared by software.

00: APB clock selected as USART2 clock

01: System clock selected as USART2 clock

10: HSI16 clock selected as USART2 clock

11: LSE clock selected as USART2 clock

## Bits 1:0 USART1SEL: USART1 clock source selection bits

This bit is set and cleared by software.

00: APB clock selected as USART1 clock

01: System clock selected as USART1 clock

10: HSI16 clock selected as USART1 clock

11: LSE clock selected as USART1 clock

## 7.3.20 Control/status register (RCC\_CSR)

Address: 0x50

Power-on reset value: 0x0C00 0004

Access: 0 ≤ wait state ≤ 3, word, half-word and byte access

Wait states are inserted in case of successive accesses to this register.

The LSEON, LSEBYP, RTCSEL,LSEDRV and RTCEN bits in the RCC control and status register (RCC\_CSR) are in the RTC domain. As these bits are write protected after reset, the DBP bit in the Power control register (PWR\_CR) has to be set to be able to modify them. Refer to Section 6.1.2: RTC and RTC backup registers for further information. These bits are only reset after a RTC domain reset (see Section 6.1.2). Any internal or external reset does not have any effect on them.

| 31        | 30        | 29        | 28          | 27       | 26       | 25        | 24      | 23   | 22   | 21   | 20   | 19       | 18     | 17          | 16          |
|-----------|-----------|-----------|-------------|----------|----------|-----------|---------|------|------|------|------|----------|--------|-------------|-------------|
| LPWR RSTF | WWDG RSTF | IWDG RSTF | SFT RSTF    | POR RSTF | PIN RSTF | OBL RS TF | FW RSTF | RMVF | Res. | Res. | Res. | RTC RST. | RTC EN | RTCSEL[1:0] | RTCSEL[1:0] |
| r         | r         | r         | r           | r        | r        | r         | r       | rt_w |      |      |      | rw       | rw     | rw          | rw          |
| 15        | 14        | 13        | 12          | 11       | 10       | 9         | 8       | 7    | 6    | 5    | 4    | 3        | 2      | 1           | 0           |
| Res.      | CSSLS ED  | CSSLS EON | LSEDRV[1:0] |          | LSE BYP  | LSERDY    | LSEON   | Res. | Res. | Res. | Res. | Res.     | Res.   | LSI RDY     | LSION       |
|           | r         | rw        | rw          |          | rw       | r         | rw      |      |      |      |      |          |        | r           | rw          |

<!-- image -->

215

## Bit 31 LPWRRSTF: Low-power reset flag

This bit is set by hardware when a Low-power management reset occurs.

It is cleared by writing to the RMVF bit, or by a POR.

- 0: No Low-power management reset occurred
- 1: Low-power management reset occurred

For further information on Low-power management reset, refer to Section : Low-power management reset .

WWDGRSTF:

Window watchdog reset flag

This bit is set by hardware when a window watchdog reset occurs.

It is cleared by writing to the RMVF bit, or by a POR.

- 0: No window watchdog reset occurred
- 1: Window watchdog reset occurred

## Bit 29 IWDGRSTF : Independent watchdog reset flag

This bit is set by hardware when an independent watchdog reset from V DD  domain occurs. It is cleared by writing to the RMVF bit, or by a POR.

- 0: No watchdog reset occurred
- 1: Watchdog reset occurred

SFTRSTF:

Software reset flag

This bit is set by hardware when a software reset occurs.

It is cleared by writing to the RMVF bit, or by a POR.

- 0: No software reset occurred
- 1: Software reset occurred

## Bit 27 PORRSTF: POR/PDR reset flag

This bit is set by hardware when a POR/PDR reset occurs.

It is cleared by writing to the RMVF bit.

- 0: No POR/PDR reset occurred
- 1: POR/PDR reset occurred

## Bit 26 PINRSTF: PIN reset flag

This bit is set by hardware when a reset from the NRST pin occurs.

It is cleared by writing to the RMVF bit, or by a POR.

- 0: No reset from NRST pin occurred
- 1: Reset from NRST pin occurred

## Bit 25 OBLRSTF Options bytes loading reset flag

This bit is set by hardware when an OBL reset occurs.

- It is cleared by writing to the RMVF bit, or by a POR.
- 0: No OBL reset occurred
- 1: OBL reset occurred

## Bit 24 FWRSTF : Firewall reset flag

This bit is set by hardware when the firewall has generated a reset. It is cleared by writing to the RMVF bit, or by a power-on reset.

- 0: No firewall reset occurred
- 1: firewall reset occurred

## Bit 23 RMVF: Remove reset flag

This bit is set by software to clear the reset flags.

- 0: No effect
- 1: Clear the reset flags

Bits 22:20 Reserved, must be kept at reset value.

Bit 30

Bit 28

<!-- image -->

<!-- image -->

## Bit 19 RTCRST: RTC software reset bit

This bit is set and cleared by software.

- 0: Reset not activated
- 1: Resets the RTC peripheral, its clock source selection and the backup registers.

## Bit 18 RTCEN: RTC clock enable bit

This bit is set and cleared by software.

It is reset by setting the RTCRST bit or by a POR.

0: RTC clock disabled

1: RTC clock enabled

## Bits 17:16 RTCSEL[1:0]: RTC clock source selection bits

These bits are set by software to select the clock source for the RTC.

Once the RTC clock source has been selected it cannot be switched until RTCRST is set or a Power On Reset occurred. The only exception is if the LSE oscillator clock was selected, if the LSE clock stops and it is detected by the CSSLSE, in that case the clock can be switched.

- 00: No clock

01: LSE oscillator clock used as RTC clock

10: LSI oscillator clock used as RTC clock

11: HSE oscillator clock divided by a programmable prescaler (selection through the

RTCPRE[1:0] bits in the RCC clock control register (RCC\_CR)) used as the RTC clock

If the LSE or LSI is used as RTC clock source, the RTC continues to work in Stop and Standby low-power modes, and can be used as wake-up source. However, when the HSE clock is used as RTC clock source, the RTC cannot be used in Stop and Standby low-power modes.

Bit 15 Reserved, must be kept at reset value.

## Bit 14 CSSLSED: CSS on LSE failure detection flag

This bit is set by hardware to indicate when a failure has been detected by the clock security system on the external 32 kHz oscillator (LSE).

It is cleared by a power-on reset or by an RTC software reset (RTCRST bit).

- 0: No failure detected on LSE (32 kHz oscillator)

1: Failure detected on LSE (32 kHz oscillator)

## Bit 13 CSSLSEON CSS on LSE enable bit

This bit is set by software to enable the Clock Security System on LSE (32 kHz oscillator). CSSLSEON must be enabled after the LSE and LSI oscillators are enabled (LSEON and LSION bits enabled) and ready (LSERDY and LSIRDY flags set by hardware), and after the RTCSEL bit is selected.

Once enabled this bit cannot be disabled, except after an LSE failure detection (CSSLSED =1). In that case the software MUST disable the CSSLSEON bit.

Reset by power on reset and RTC software reset (RTCRST bit).

- 0: CSS on LSE (32 kHz oscillator) OFF
- 1: CSS on LSE (32 kHz oscillator) ON

## LSEDRV; LSE oscillator Driving capability bits

These bits are set by software to select the driving capability of the LSE oscillator.

They are cleared by a power-on reset or an RTC reset. Once '00' has been written, the content of LSEDRV cannot be changed by software.

00: Lowest drive

- 01: Medium low drive

- 10: Medium high drive

- 11: Highest drive

Bits 12-11

215

## Bit 10 LSEBYP: External low-speed oscillator bypass bit

This bit is set and cleared by software to bypass oscillator in debug mode. This bit can be written only when the LSE oscillator is disabled.

It is reset by setting the RTCRST bit or by a POR.

0: LSE oscillator not bypassed

1: LSE oscillator bypassed

## Bit 9 LSERDY: External low-speed oscillator ready bit

This bit is set and cleared by hardware to indicate when the LSE oscillator is stable. After the LSEON bit is cleared, LSERDY goes low after 6 LSE oscillator clock cycles.

It is reset by setting the RTCRST bit or by a POR.

0: External 32 kHz oscillator not ready

- 1: External 32 kHz oscillator ready
- Bit 8 LSEON: External low-speed oscillator enable bit

This bit is set and cleared by software.

It is reset by setting the RTCRST bit or by a POR.

0: LSE oscillator OFF

1:LSE oscillator ON

## Bits 7:3 Reserved, must be kept at reset value.

- Bit 1 LSIRDY: Internal low-speed oscillator ready bit

This bit is set and cleared by hardware to indicate when the LSI oscillator is stable. After the LSION bit is cleared, LSIRDY goes low after 3 LSI oscillator clock cycles.

This bit is reset by system reset.

0: LSI oscillator not ready

1: LSI oscillator ready

## Bit 0 LSION: Internal low-speed oscillator enable bit

This bit is set and cleared by software.

It is reset by system reset.

0: LSI oscillator OFF

1: LSI oscillator ON

<!-- image -->

## 7.3.21 RCC register map

The following table gives the RCC register map and the reset values.

Table 44. RCC register map and reset values

| Off- set         | Register 27              | 31               | 30   | 29   | 28             | 26 25     | 24         | 23 22              | 21        | 20 19           | 18        |           | 17 16                                        | 15 14     | 11             | 13 12        | 10 9                           | 8 7 6                | 3 2               | 1                  | 0        |            | 4                 | 5    |           |                 |                 |         |    |             |
|------------------|--------------------------|------------------|------|------|----------------|-----------|------------|--------------------|-----------|-----------------|-----------|-----------|----------------------------------------------|-----------|----------------|--------------|--------------------------------|----------------------|-------------------|--------------------|----------|------------|-------------------|------|-----------|-----------------|-----------------|---------|----|-------------|
| 0x00             | RCC_CR                   | Res. Res.        | Res. |      | Res. Res. Res. | PLL RDY   | PLLON Res. | Res. RTC PRE [1:0] |           | CSSLSEON HSEBYP | HSERDY    |           | HSEON Res.                                   | Res. Res. | Res. Res. Res. | MSIRDY MSION | Res. Res. HSI16OUTEN HSI16DIVF | HSI16DIVEN HSI16RDYF |                   | HSI16KERON HSI16ON |          |            |                   |      |           |                 |                 |         |    |             |
|                  | Reset value              |                  |      |      |                | 0         | 0          | X                  | X 0       |                 | X         | 0         | 0                                            |           |                | 1            | 1                              | 0 0                  | 0                 |                    | 0        |            |                   | 0    |           |                 |                 |         |    | 0           |
| 0x04 RCC_ICSCR   | MSITRIM[7:0] MSICAL[7:0] |                  |      |      |                |           |            |                    |           |                 |           |           | MSIRAN GE[2:0] HSI16TRIM[4:0 ] HSI16CAL[7:0] |           |                |              |                                |                      |                   |                    |          |            |                   |      |           |                 |                 |         |    |             |
|                  | Reset value              | 0                | 0    | 0    | 0 0            | 0 0       | 0 x        | x                  | x x       | x               | x         | x         | x                                            | 1 0 1     | 1              |              | 0                              | 0 0 x                |                   | 0 x                |          | x x        | x                 |      |           | x               |                 |         |    | x x         |
| 0x08             |                          |                  |      | E    | Res.           |           | [3:0]      | [1:0]              |           | Reserved 0]     |           | Res.      | PLLSRC                                       | Res.      |                | PPRE2 [2:0]  | [2:0]                          |                      |                   |                    |          | SWS [1:0]  |                   |      |           |                 |                 |         |    |             |
| 0x0C             | RCC_CFGR                 | Res. MCOPR [2:0] |      |      | MCOSE L        |           | PLL DIV    |                    |           | PLLMUL[3:       |           |           | STOPWUCK                                     |           |                |              | PPRE1 HPRE[3:0] [1:0]          |                      |                   |                    |          |            |                   |      |           |                 |                 |         |    | SW          |
| Reset            | value                    |                  | 0    | 0    | 0 0            | 0         | 0          | 0 0                | 0         | 0               | 0 0       |           | 0 0                                          | 0 0       |                | 0 0          | 0 0                            | 0 0                  | 0 0               | 0                  | 0 0      |            |                   | 0    |           |                 |                 |         |    |             |
| 0x10             | RCC_CIER                 | Res.             | Res. | Res. | Res. Res.      | Res. Res. | Res. Res.  | Res. Res.          | Res.      | Res.            | Res.      | Res.      | Res. Res.                                    | Res.      | Res. Res.      | Res.         | Res. Res.                      | Res. CSSLSE Res.     | MSIRDYIE PLLRDYIE |                    | HSERDYIE | HSI16RDYIE | LSERDYIE LSIRDYIE |      |           |                 |                 |         |    |             |
|                  | Reset value              |                  |      |      |                |           |            |                    |           |                 |           |           |                                              |           |                |              |                                | 0 0                  | 0 0               | 0                  |          | 0          |                   |      |           |                 |                 |         |    | 0 0         |
| 0x14 RCC_CIFR    |                          | Res.             | Res. | Res. | Res. Res.      | Res. Res. | Res. Res.  | Res.               | Res.      | Res.            | Res. Res. | Res.      | Res.                                         | Res. Res. | Res.           | Res.         | Res. Res.                      | Res. CSSHSEF.        | Res. MSIRDYF      | PLLRDYF            | HSERDYF  | HSI16RDYF  |                   |      |           |                 |                 | LSERDYF |    | LSIRDYF     |
| Reset            | value                    |                  |      |      |                |           |            |                    |           |                 |           |           |                                              |           |                |              |                                | CSSLSEF. 0 0 0       | 0 0               | 0                  |          | 0          |                   |      |           |                 |                 |         |    | 0 0         |
| 0x18             | RCC_CICR                 | Res.             | Res. | Res. | Res. Res.      | Res. Res. |            | Res. Res.          | Res.      | Res. Res.       | Res.      | Res. Res. | Res.                                         | Res. Res. |                | Res.         | Res. Res. Res.                 | CSSLSEC. 0 0         | Res. CSSHSEC.     | Res.               | MSIRDYC  | PLLRDYC    | HSERDYC           |      | HSI16RDYC | LSERDYC LSIRDYC |                 |         |    |             |
| Reset value 0x1C | RCC_IOPRSTR              | Res.             | Res. | Res. | Res. Res.      | Res. Res. |            | Res. Res.          | Res. Res. | Res.            | Res.      | Res. Res. | Res.                                         | Res. Res. | Res.           | Res. Res.    | Res. Res.                      | 0 Res. IOPHRS        | Res. IOPERST      | 0                  | IOPDRS   | 0 IOPCRS   | Res.              | 0    |           | 0               | IOPBRST IOPARST |         |    | 0 0         |
|                  | Reset value              |                  |      |      |                |           |            |                    |           |                 |           |           |                                              |           |                |              |                                | 0                    | 0                 | 0                  |          | 0          |                   |      |           |                 |                 | 0       | 0  |             |
| 0x20             | RCC_AHBRSTR              | Res.             | Res. | Res. | Res. Res.      | Res. Res. | CRYPRST    | Res.               | Res.      | Res. Res.       | Res.      | Res.      | Res. Res. Res.                               | Res. Res. | Res.           | Res. Res.    | CRCRST                         | MIFRST Res.          | Res.              |                    | Res.     | Res.       |                   | Res. | Res.      |                 |                 |         |    | Res. DMARST |
| Reset value      |                          |                  |      |      |                |           | 0          |                    |           | 0               |           |           | 0                                            |           | 0              |              |                                | 0                    |                   |                    |          |            |                   |      |           |                 |                 |         | 0  |             |

<!-- image -->

215