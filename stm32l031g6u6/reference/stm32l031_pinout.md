# STM32L031 Pinout and Alternate Functions

This document summarizes the pin definitions and alternate functions for the STM32L031x4/6 family of microcontrollers.

## Pin Definitions

| Pin Name | Pin Type | I/O Structure | Alternate Functions | Additional Functions |
|----------|----------|---------------|---------------------|----------------------|
| PC13- ANTI_TAMP | I/O | FT | - | TAMP1/WKUP2 |
| PC14- OSC32_IN | I/O | TC | - | OSC32_IN |
| PC15- OSC32_OUT | I/O | TC | - | OSC32_OUT |
| PH0-OSC_IN | I/O | TC | - | - |
| PH1- OSC_OUT | I/O | TC | - | - |
| NRST | I/O | - | - | - |
| PC0 | I/O | FT | LPTIM1_IN1, EVENTOUT, LPUART1_RX | - |
| PA0 | I/O | TC | LPTIM1_IN1, TIM2_CH1, USART2_CTS, TIM2_ETR, COMP1_OUT | COMP1_INM6, ADC_IN0, RTC_TAMP2/WKUP1 |
| PA1 | I/O | FT | EVENTOUT, LPTIM1_IN2, TIM2_CH2, I2C1_SMBA, USART2_RTS, TIM21_ETR | COMP1_INP, ADC_IN1 |
| PA2 | I/O | TC | TIM21_CH1, TIM2_CH3, USART2_TX, LPUART1_TX, COMP2_OUT | COMP2_INM6, ADC_IN2, RTC_TAMP3/RTC_TS/ RTC_OUT/WKUP3 |
| PA3 | I/O | FT | TIM21_CH2, TIM2_CH4, USART2_RX, LPUART1_RX | COMP2_INP, ADC_IN3 |
| PA4 | I/O | TC | SPI1_NSS, LPTIM1_IN1, USART2_CK, TIM22_ETR | COMP1_INM4, COMP2_INM4, ADC_IN4 |
| PA5 | I/O | TC | SPI1_SCK, LPTIM1_IN2, TIM2_ETR, TIM2_CH1 | COMP1_INM5, COMP2_INM5, ADC_IN5 |
| PA6 | I/O | FT | SPI1_MISO, LPTIM1_ETR, LPUART1_CTS, TIM22_CH1, EVENTOUT, COMP1_OUT | ADC_IN6 |
| PA7 | I/O | FT | SPI1_MOSI, LPTIM1_OUT, USART2_CTS, TIM22_CH2, EVENTOUT, COMP2_OUT | ADC_IN7 |
| PB0 | I/O | FT | EVENTOUT, SPI1_MISO, USART2_RTS, TIM2_CH3 | ADC_IN8, VREF_OUT |
| PB1 | I/O | FT | USART2_CK, SPI1_MOSI, LPUART1_RTS, TIM2_CH4 | ADC_IN9, VREF_OUT |
| PB2 | I/O | FT | LPTIM1_OUT | - |
| PB10 | I/O | FT | TIM2_CH3, LPUART1_TX | - |
| PB11 | I/O | FT | EVENTOUT, TIM2_CH4, LPUART1_RX | - |
| PB12 | I/O | FT | SPI1_NSS, EVENTOUT | - |
| PB13 | I/O | FT | SPI1_SCK, MCO, TIM21_CH1, LPUART1_CTS | - |
| PB14 | I/O | FT | SPI1_MISO, RTC_OUT, TIM21_CH2, LPUART1_RTS | - |
| PB15 | I/O | FT | SPI1_MOSI, RTC_REFIN | - |
| PA8 | I/O | FT | MCO, LPTIM1_IN1, EVENTOUT, USART2_CK, TIM2_CH1 | - |
| PA9 | I/O | FTf | MCO, I2C1_SCL, USART2_TX, TIM22_CH1 | - |
| PA10 | I/O | FTf | I2C1_SDA, USART2_RX, TIM22_CH2 | - |
| PA11 | I/O | FT | SPI1_MISO, EVENTOUT, USART2_CTS, TIM21_CH2, COMP1_OUT | - |
| PA12 | I/O | FT | SPI1_MOSI, EVENTOUT, USART2_RTS, COMP2_OUT | - |
| PA13 | I/O | FT | SWDIO, LPTIM1_ETR, LPUART1_RX | - |
| PA14 | I/O | FT | SWCLK, LPTIM1_OUT, I2C1_SMBA, USART2_TX, LPUART1_TX | - |
| PA15 | I/O | FT | SPI1_NSS, TIM2_ETR, EVENTOUT, USART2_RX, TIM2_CH1 | - |
| PB3 | I/O | FT | SPI1_SCK, TIM2_CH2, EVENTOUT | COMP2_INN |
| PB4 | I/O | FT | SPI1_MISO, EVENTOUT, TIM22_CH1 | COMP2_INP |
| PB5 | I/O | FT | SPI1_MOSI, LPTIM1_IN1, I2C1_SMBA, TIM22_CH2 | COMP2_INP |
| PB6 | I/O | FTf | USART2_TX, I2C1_SCL, LPTIM1_ETR, TIM21_CH1 | COMP2_INP |
| PB7 | I/O | FTf | USART2_RX, I2C1_SDA, LPTIM1_IN2 | COMP2_INP, VREF_PVD_IN |
| BOOT0 | I | - | - | - |
| PB8 | I/O | FTf | I2C1_SCL | - |
| PB9 | I/O | FTf | EVENTOUT, I2C1_SDA | - |

## Alternate Functions Table

| Port | AF0 | AF1 | AF2 | AF3 | AF4 | AF5 | AF6 | AF7 |
|------|-----|-----|-----|-----|-----|-----|-----|-----|
| PA0 | - | LPTIM1_IN1 | TIM2_CH1 | - | USART2_CTS | TIM2_ETR | - | COMP1_OUT |
| PA1 | EVENTOUT | LPTIM1_IN2 | TIM2_CH2 | I2C1_SMBA | USART2_RTS | TIM21_ETR | - | - |
| PA2 | TIM21_CH1 | - | TIM2_CH3 | - | USART2_TX | - | LPUART1_TX | COMP2_OUT |
| PA3 | TIM21_CH2 | - | TIM2_CH4 | - | USART2_RX | - | LPUART1_RX | - |
| PA4 | SPI1_NSS | LPTIM1_IN1 | - | - | USART2_CK | TIM22_ETR | - | - |
| PA5 | SPI1_SCK | LPTIM1_IN2 | TIM2_ETR | - | - | TIM2_CH1 | - | - |
| PA6 | SPI1_MISO | LPTIM1_ETR | - | - | LPUART1_CTS | TIM22_CH1 | EVENTOUT | COMP1_OUT |
| PA7 | SPI1_MOSI | LPTIM1_OUT | - | - | USART2_CTS | TIM22_CH2 | EVENTOUT | COMP2_OUT |
| PA8 | MCO | - | LPTIM1_IN1 | EVENTOUT | USART2_CK | TIM2_CH1 | - | - |
| PA9 | MCO | I2C1_SCL | - | - | USART2_TX | TIM22_CH1 | - | - |
| PA10 | - | I2C1_SDA | - | - | USART2_RX | TIM22_CH2 | - | - |
| PA11 | SPI1_MISO | - | EVENTOUT | - | USART2_CTS | TIM21_CH2 | - | COMP1_OUT |
| PA12 | SPI1_MOSI | - | EVENTOUT | - | USART2_RTS | - | - | COMP2_OUT |
| PA13 | SWDIO | LPTIM1_ETR | - | - | - | - | LPUART1_RX | - |
| PA14 | SWCLK | LPTIM1_OUT | - | I2C1_SMBA | USART2_TX | - | LPUART1_TX | - |
| PA15 | SPI1_NSS | - | TIM2_ETR | EVENTOUT | USART2_RX | TIM2_CH1 | - | - |
| PB0 | EVENTOUT | SPI1_MISO | - | - | USART2_RTS | TIM2_CH3 | - | - |
| PB1 | USART2_CK | SPI1_MOSI | - | - | LPUART1_RTS | TIM2_CH4 | - | - |
| PB2 | - | - | LPTIM1_OUT | - | - | - | - | - |
| PB3 | SPI1_SCK | - | TIM2_CH2 | - | EVENTOUT | - | - | - |
| PB4 | SPI1_MISO | - | EVENTOUT | - | TIM22_CH1 | - | - | - |
| PB5 | SPI1_MOSI | - | LPTIM1_IN1 | I2C1_SMBA | TIM22_CH2 | - | - | - |
| PB6 | USART2_TX | I2C1_SCL | LPTIM1_ETR | - | - | TIM21_CH1 | - | - |
| PB7 | USART2_RX | I2C1_SDA | LPTIM1_IN2 | - | - | - | - | - |
| PB8 | - | - | - | - | I2C1_SCL | - | - | - |
| PB9 | - | - | EVENTOUT | - | I2C1_SDA | - | - | - |
| PB10 | - | - | TIM2_CH3 | - | - | - | LPUART1_TX | - |
| PB11 | EVENTOUT | - | TIM2_CH4 | - | - | - | LPUART1_RX | - |
| PB12 | SPI1_NSS | - | - | - | - | - | EVENTOUT | - |
| PB13 | SPI1_SCK | - | MCO | - | - | TIM21_CH1 | LPUART1_CTS | - |
| PB14 | SPI1_MISO | - | RTC_OUT | - | - | TIM21_CH2 | LPUART1_RTS | - |
| PB15 | SPI1_MOSI | - | RTC_REFIN | - | - | - | - | - |
| PC0 | LPTIM1_IN1 | - | EVENTOUT | - | - | - | LPUART1_RX | - |
