<!-- image -->

## STM32L431xx

Ultra-low-power Arm ®  Cortex ® -M4 32-bit MCU+FPU, 100DMIPS, up to 256KB Flash, 64KB SRAM, analog, audio

Datasheet -production data

<!-- image -->

- Up to 83 fast I/Os, most 5 V-tolerant
- RTC with HW calendar, alarms and calibration
- Up to 21 capacitive sensing channels: support touchkey, linear and rotary touch sensors
- 11x timers: 1x 16-bit advanced motor-control, 1x 32-bit and 2x 16-bit general purpose, 2x 16bit basic, 2x low-power 16-bit timers (available in Stop mode), 2x watchdogs, SysTick timer
- Memories
- -Up to 256 KB single bank Flash, proprietary code readout protection
- -64 KB of SRAM including 16 KB with hardware parity check
- -Quad SPI memory interface
- Rich analog peripherals (independent supply)
- -1x 12-bit ADC 5 Msps, up to 16-bit with hardware oversampling, 200 µA/Msps
- -2x 12-bit DAC output channels, low-power sample and hold
- -1x operational amplifier with built-in PGA
- -2x ultra-low-power comparators
- 16x communication interfaces
- -1x SAI (serial audio interface)
- -3x I2C FM+(1 Mbit/s), SMBus/PMBus
- -4x USARTs (ISO 7816, LIN, IrDA, modem)
- -1x LPUART (Stop 2 wake-up)
- -3x SPIs (and 1x Quad SPI)
- -CAN (2.0B Active) and SDMMC interface
- -SWPMI single wire protocol master I/F
- -IRTIM (Infrared interface)
- 14-channel DMA controller
- True random number generator
- CRC calculation unit, 96-bit unique ID

DS11453 Rev 3

## Features

- Ultra-low-power with FlexPowerControl
- -1.71 V to 3.6 V power supply
- --40 °C to 85/105/125 °C temperature range
- -200 nA in V BAT  mode: supply for RTC and 32x32-bit backup registers
- -8 nA Shutdown mode (5 wakeup pins)
- -28 nA Standby mode (5 wakeup pins)
- -280 nA Standby mode with RTC
- -1.0 µA Stop 2 mode, 1.28 µA with RTC
- -84 µA/MHz run mode
- -Batch acquisition mode (BAM)
- -4 µs wakeup from Stop mode
- -Brown out reset (BOR)
- -Interconnect matrix
- Core: Arm ®  32-bit Cortex ® -M4 CPU with FPU, Adaptive real-time accelerator (ART Accelerator™) allowing 0-wait-state execution from Flash memory, frequency up to 80 MHz, MPU, 100DMIPS and DSP instructions
- Performance benchmark
- -1.25 DMIPS/MHz (Drystone 2.1)
- -273.55 CoreMark ®  (3.42 CoreMark/MHz @ 80 MHz)
- Energy benchmark
- -176.7 ULPBench ®  score
- Clock Sources
- -4 to 48 MHz crystal oscillator
- -32 kHz crystal oscillator for RTC (LSE)
- -Internal 16 MHz factory-trimmed RC (±1%)
- -Internal low-power 32 kHz RC (±5%)
- -Internal multispeed 100 kHz to 48 MHz oscillator, auto-trimmed by LSE (better than ±0.25 % accuracy)
- -Internal 48 MHz with clock recovery
- -2 PLLs for system clock, audio, ADC

- Development support: serial wire debug (SWD), JTAG, Embedded Trace Macrocell™
- All packages are ECOPACK2 ®  compliant

## Table 1. Device summary

| Reference   | Part numbers                                                                              |
|-------------|-------------------------------------------------------------------------------------------|
| STM32L431xx | STM32L431CC, STM32L431KC, STM32L431RC, STM32L431VC, STM32L431CB, STM32L431KB, STM32L431RB |

<!-- image -->

## Contents

| 1    | Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . 12   |
|------|-------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|--------|
| 2    | Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 13   |
| 3    | Functional overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                   | Functional overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                   | . 17   |
| 3.1  | Arm ® Cortex ® -M4 core with FPU . . . . . . . . . . .                                          | . . .                                                                                           | . 17   |
| 3.2  | Adaptive real-time memory accelerator (ART Accelerator™) . . .                                  | Adaptive real-time memory accelerator (ART Accelerator™) . . .                                  | . 17   |
| 3.3  | Memory protection unit . . . . . .                                                              | . . . . . . . . . . . . . . . .                                                                 | . 17   |
| 3.4  | Embedded Flash memory . . . . . . . . . . . . . .                                               | . . . . .                                                                                       | . 18   |
| 3.5  | Embedded SRAM . . . . . . . .                                                                   | . . . . . . . . . . . . . . . . . .                                                             | . 19   |
| 3.6  | Firewall . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | Firewall . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . 19   |
| 3.7  | Boot modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | Boot modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . 20   |
| 3.8  | Cyclic redundancy check calculation unit (CRC) . . . . . . . . . . . .                          | Cyclic redundancy check calculation unit (CRC) . . . . . . . . . . . .                          | . 20   |
| 3.9  | Power supply management . . . . . . . . . . . . . . . . . . . . . . . . .                       | Power supply management . . . . . . . . . . . . . . . . . . . . . . . . .                       | . 20   |
|      | 3.9.1                                                                                           | Power supply schemes . . . . . . . . . . . . . . . . .                                          | . 20   |
|      | 3.9.2                                                                                           | Power supply supervisor . . . . . . . . . . . . . . . .                                         | . 22   |
|      | 3.9.3                                                                                           | Voltage regulator . . . . . . . . . . . . . . . . . . . . . .                                   | . 23   |
|      | 3.9.4                                                                                           | Low-power modes . . . . . . . . . . . . . . . . . . . . .                                       | . 23   |
|      | 3.9.5                                                                                           | Reset mode . . . . . . . . . . . . . . . . . . . . . . . . . .                                  | . 31   |
|      | 3.9.6                                                                                           | VBAT operation . . . . . . . . . . . . . . . . . . . . . . .                                    | . 31   |
| 3.10 | Interconnect matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . .                     | Interconnect matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . .                     | . 31   |
| 3.11 | Clocks and startup . . . . . . . . . . .                                                        | . . . . . . . . . . . . . .                                                                     | . 33   |
| 3.12 | General-purpose inputs/outputs (GPIOs) . . . . . . . . . . . . . . . .                          | General-purpose inputs/outputs (GPIOs) . . . . . . . . . . . . . . . .                          | . 36   |
| 3.13 | Direct memory access controller (DMA) . . . . . . . . . . . . . .                               | Direct memory access controller (DMA) . . . . . . . . . . . . . .                               | . 36   |
| 3.14 | Interrupts and events . . . . . . . . .                                                         | . . . . . . . . . . . . . .                                                                     | . 37   |
|      | 3.14.1                                                                                          | Nested vectored interrupt controller (NVIC) . .                                                 | . 37   |
|      | 3.14.2                                                                                          | Extended interrupt/event controller (EXTI) . .                                                  | . 37   |
| 3.15 | Analog to digital converter (ADC) .                                                             | . . . . . . . . . . . . .                                                                       | . 38   |
|      | 3.15.1                                                                                          | Temperature sensor . . . . . . . . . . . . . . . . . . . .                                      | . 38   |
|      | 3.15.2                                                                                          | Internal voltage reference (VREFINT) . . . . . .                                                | . 39   |
|      | 3.15.3                                                                                          | VBAT battery voltage monitoring . . . . . . . . . .                                             | . 39   |
| 3.16 | Digital to analog converter (DAC) .                                                             | . . . . . . . . . . . . .                                                                       | . 39   |

<!-- image -->

6

|    | 3.17                                                                                                    | Voltage reference buffer (VREFBUF) . . . . . . . . . . . . . . . . .                                    | Voltage reference buffer (VREFBUF) . . . . . . . . . . . . . . . . .                     | . 40      |
|----|---------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|-----------|
|    | 3.18                                                                                                    | Comparators (COMP) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                      | Comparators (COMP) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . 41      |
|    | 3.19                                                                                                    | Operational amplifier (OPAMP) . . . . . . . . . . . . . . . .                                           | .                                                                                        | . 41      |
|    | 3.20                                                                                                    | Touch sensing controller (TSC) . . . . . . . . . . . . .                                                | . . . .                                                                                  | . 41      |
|    | 3.21                                                                                                    | Random number generator (RNG) . . . . .                                                                 | . . . . . . . . . .                                                                      | . 42      |
|    | 3.22                                                                                                    | Timers and watchdogs . . . .                                                                            | . . . . . . . . . . . . . . . . . . . .                                                  | . 42      |
|    |                                                                                                         | 3.22.1                                                                                                  | Advanced-control timer (TIM1) . . . . . . . . . . . . . .                                | . 43      |
|    |                                                                                                         | 3.22.2                                                                                                  | General-purpose timers (TIM2, TIM15, TIM16) . .                                          | . 44      |
|    |                                                                                                         | 3.22.3                                                                                                  | Basic timers (TIM6 and TIM7) . . . . . . . . . . . . . . .                               | . 44      |
|    |                                                                                                         | 3.22.4                                                                                                  | Low-power timer (LPTIM1 and LPTIM2) . . . . . . .                                        | . 44      |
|    |                                                                                                         | 3.22.5                                                                                                  | Infrared interface (IRTIM) . . . . . . . . . . . . . . . . . .                           | . 45      |
|    |                                                                                                         | 3.22.6                                                                                                  | Independent watchdog (IWDG) . . . . . . . . . . . . . .                                  | . 45      |
|    |                                                                                                         | 3.22.7                                                                                                  | System window watchdog (WWDG) . . . . . . . . . .                                        | . 45      |
|    |                                                                                                         | 3.22.8                                                                                                  | SysTick timer . . . . . . . . . . . . . . . . . . . . . . . . . . . .                    | . 45      |
|    | 3.23                                                                                                    | Real-time clock (RTC) and backup registers . . . . . . . .                                              | Real-time clock (RTC) and backup registers . . . . . . . .                               | . 46      |
|    | 3.24                                                                                                    | Inter-integrated circuit interface (I 2 C) .                                                            | . . . . . . . . . . . .                                                                  | . 47      |
|    | 3.25                                                                                                    | Universal synchronous/asynchronous receiver transmitter (USART)                                         | Universal synchronous/asynchronous receiver transmitter (USART)                          | . 48      |
|    | 3.26                                                                                                    | Low-power universal asynchronous receiver transmitter (LPUART)                                          | Low-power universal asynchronous receiver transmitter (LPUART)                           | . 49      |
|    | 3.27                                                                                                    | Serial peripheral interface (SPI) . . . . . . . . . . . . . . . . . . . . . .                           | Serial peripheral interface (SPI) . . . . . . . . . . . . . . . . . . . . . .            | . 50      |
|    | 3.28                                                                                                    | Serial audio interfaces (SAI) . . . . . . . .                                                           | . . . . . . . . . . . .                                                                  | . 50      |
|    | 3.29                                                                                                    | Single wire protocol master interface (SWPMI) . . . . . . . . . .                                       | Single wire protocol master interface (SWPMI) . . . . . . . . . .                        | . 51      |
|    | 3.30                                                                                                    | Controller area network (CAN) . . . . . .                                                               | . . . . . . . . . . . .                                                                  | . 51      |
|    | 3.31                                                                                                    | Secure digital input/output and MultiMediaCards Interface (SDMMC)                                       | Secure digital input/output and MultiMediaCards Interface (SDMMC)                        | . 52      |
|    | 3.32                                                                                                    | Clock recovery system (CRS)                                                                             | . . . . . . . . . . . . . . . . . .                                                      | . 52      |
|    | 3.33                                                                                                    | Quad SPI memory interface (QUADSPI) . . . . . . .                                                       | . . .                                                                                    | . 53      |
|    | 3.34                                                                                                    | Development support                                                                                     | . . . . . . . . . . . . . . . . . . . . . . . . .                                        | . 54      |
|    |                                                                                                         | 3.34.1                                                                                                  | Serial wire JTAG debug port (SWJ-DP) . . . . . . . .                                     | . 54      |
| 4  | Pinouts and pin description . . . . . . . . . . . . . . . . . . .                                       | Pinouts and pin description . . . . . . . . . . . . . . . . . . .                                       | .                                                                                        | . 55      |
| 5  | Memory mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | Memory mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | Memory mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 80      |
| 6  | Electrical characteristics . . . . . . . . . . . . 6.1 Parameter conditions . . . . . . . . . . . . . . | Electrical characteristics . . . . . . . . . . . . 6.1 Parameter conditions . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . .                                                | . 84 . 84 |

<!-- image -->

<!-- image -->

| 6.1.1                              | Minimum and maximum values . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                      | . . 84   |
|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| 6.1.2                              | Typical values . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                        | . . 84   |
| 6.1.3                              | Typical curves . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                        | . . 84   |
| 6.1.4                              | Loading capacitor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                           | . . 84   |
| 6.1.5                              | Pin input voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                         | . . 84   |
| 6.1.6                              | Power supply scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                               | . . 85   |
| 6.1.7                              | Current consumption measurement . . . . . . . . . . . . . . . . . . . . . .                                                                         | . . 86   |
| Absolute maximum ratings . .       | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | . 86     |
| Operating conditions . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . 88     |
| 6.3.1                              | General operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                | . . 88   |
| 6.3.2                              | Operating conditions at power-up / power-down . . . . . . . . . . . . .                                                                             | . . 89   |
| 6.3.3                              | Embedded reset and power control block characteristics . . . . . .                                                                                  | . . 89   |
| 6.3.4                              | Embedded voltage reference . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                  | . . 91   |
| 6.3.5                              | Supply current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                | . . 93   |
| 6.3.6                              | Wakeup time from low-power modes and voltage scaling transition times . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 111    |
| 6.3.7                              | External clock source characteristics . . . . . . . . . . . . . . . . . . . . . .                                                                   | . 114    |
| 6.3.8                              | Internal clock source characteristics . . . . . . . . . . . . . . . . . . . . . .                                                                   | . 119    |
| 6.3.9                              | PLL characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                         | . 125    |
| 6.3.10                             | Flash memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                  | . 127    |
| 6.3.11                             | EMC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                           | . 128    |
| 6.3.12                             | Electrical sensitivity characteristics . . . . . . . . . . . . . . . . . . . . . . .                                                                | . 129    |
| 6.3.13                             | I/O current injection characteristics . . . . . . . . . . . . . . . . . . . . . . .                                                                 | . 130    |
| 6.3.14                             | I/O port characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                          | . 131    |
| 6.3.15                             | NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                              | . 136    |
| 6.3.16                             | Extended interrupt and event controller input (EXTI) characteristics                                                                                | . 137    |
| 6.3.17                             | Analog switches booster . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                               | . 137    |
| 6.3.18                             | Analog-to-Digital converter characteristics . . . . . . . . . . . . . . . . .                                                                       | . 138    |
| 6.3.19                             | Digital-to-Analog converter characteristics . . . . . . . . . . . . . . . . .                                                                       | . 151    |
| 6.3.20                             | Voltage reference buffer characteristics . . . . . . . . . . . . . . . . . . .                                                                      | . 156    |
| 6.3.21                             | Comparator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                | . 158    |
| 6.3.22                             | Operational amplifiers characteristics . . . . . . . . . . . . . . . . . . . . .                                                                    | . 159    |
| 6.3.23                             | Temperature sensor characteristics . . . . . . . . . . . . . . . . . . . . . . .                                                                    | . 162    |
| 6.3.24                             | V BAT monitoring characteristics . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                | . 163    |
| 6.3.25                             | Timer characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                           | . 163    |
| 6.3.26                             | Communication interfaces characteristics . . . . . . . . . . . . . . . . . .                                                                        | . 164    |

6

| 7   | Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | Package information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . 177   |
|-----|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|---------|
|     | 7.1                                                                               | LQFP100 package information . . . . . . . . . . .                                 | .                                                                                 | . 177   |
|     | 7.2                                                                               | UFBGA100 package information . . . . . . .                                        | . . .                                                                             | . 180   |
|     | 7.3                                                                               | LQFP64 package information . . .                                                  | . . . . . . . . . .                                                               | . 183   |
|     | 7.4                                                                               | UFBGA64 package information . . . . . . . . . .                                   | .                                                                                 | . 185   |
|     | 7.5                                                                               | WLCSP64 package information . . . . . . . .                                       | . . .                                                                             | . 188   |
|     | 7.6                                                                               | WLCSP49 package information . .                                                   | . . . . . . . . .                                                                 | . 191   |
|     | 7.7                                                                               | LQFP48 package information . . . . .                                              | . . . . . . . .                                                                   | . 194   |
|     | 7.8                                                                               | UFQFPN48 package information . . . .                                              | . . . . . .                                                                       | . 197   |
|     | 7.9                                                                               | UFQFPN32 package information . . . . . .                                          | . . . .                                                                           | . 199   |
|     | 7.10                                                                              | Thermal characteristics                                                           | . . . . . . . . . . . . . . . . .                                                 | . 203   |
|     |                                                                                   | 7.10.1                                                                            | Reference document . . . . . . . . . . . . . . .                                  | . . 203 |
|     |                                                                                   | 7.10.2                                                                            | Selecting the product temperature range                                           | . . 204 |
| 8   | Ordering information . . . . . . .                                                | Ordering information . . . . . . .                                                | . . . . . . . . . . . . .                                                         | . 206   |
| 9   | Revision history . . . . . . . . . . . . .                                        | Revision history . . . . . . . . . . . . .                                        | . . . . . . . . . . .                                                             | . 207   |

<!-- image -->

## List of tables

| Table 1.   | Device summary. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                               | . . . 2   |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| Table 2.   | STM32L431xx family device features and peripheral counts . . . . . . . . . . . . . . . . . .                                                                                                        | . . 13    |
| Table 3.   | Access status versus readout protection level and execution modes. . . . . . . . . . . . .                                                                                                          | . . 18    |
| Table 4.   | STM32L431xx modes overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . . 24    |
| Table 5.   | Functionalities depending on the working mode. . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                | . . 29    |
| Table 6.   | STM32L431xx peripherals interconnect matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                 | . . 32 .  |
| Table 7.   | DMA implementation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . 36      |
| Table 8.   | Temperature sensor calibration values. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . . 39 .  |
| Table 9.   | Internal voltage reference calibration values . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . 39      |
| Table 10.  | Timer feature comparison. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . 42    |
| Table 11.  | I2C implementation. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                               | . . 47    |
| Table 12.  | STM32L431xx USART/LPUART features . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                 | . . 48    |
| Table 13.  | SAI implementation. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                               | . . 51    |
| Table 14.  | Legend/abbreviations used in the pinout table . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                             | . . 59    |
| Table 15.  | STM32L431xx pin definitions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . 60    |
| Table 16.  | Alternate function AF0 to AF7. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . 70    |
| Table 17.  | Alternate function AF8 to AF15. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . . 75    |
| Table 18.  | STM32L431xx memory map and peripheral register boundary addresses . . . . . . . .                                                                                                                   | . . 81    |
| Table 19.  | Voltage characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                               | . . 86    |
| Table 20.  | Current characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                               | . . 87    |
| Table 21.  | Thermal characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . . 87    |
| Table 22.  | General operating conditions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . . 88    |
| Table 23.  | Operating conditions at power-up / power-down . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                               | . . 89    |
| Table 24.  | Embedded reset and power control block characteristics. . . . . . . . . . . . . . . . . . . . .                                                                                                     | . . 89    |
| Table 25.  | Embedded internal voltage reference. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . . 91    |
| Table 26.  | Current consumption in Run and Low-power run modes, code with data processing running from Flash, ART enable (Cache ON Prefetch OFF) . . . . . . . . . . . . . . . . . .                            | . . 94    |
| Table 27.  | Current consumption in Run and Low-power run modes, code with data processing running from Flash, ART disable . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . 95    |
| Table 28.  | Current consumption in Run and Low-power run modes, code with data processing running from SRAM1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . 96    |
| Table 29.  | Typical current consumption in Run and Low-power run modes, with different codes running from Flash, ART enable (Cache ON Prefetch OFF) . . . . . . . . . . . . . . . . . .                         | . . 97    |
| Table 30.  | Typical current consumption in Run and Low-power run modes, with different codes running from Flash, ART disable . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . 98    |
| Table 31.  | Typical current consumption in Run and Low-power run modes, with different codes running from SRAM1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . 98    |
| Table 32.  | Current consumption in Sleep and Low-power sleep modes, Flash ON . . . . . . . . .                                                                                                                  | . . 99    |
| Table 33.  | Current consumption in Low-power sleep modes, Flash in power-down . . . . . . . . . .                                                                                                               | . 100     |
| Table 34.  | Current consumption in Stop 2 mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . 100     |
| Table 35.  | Current consumption in Stop 1 mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . 102     |
| Table 36.  | Current consumption in Stop 0 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . 103     |
| Table 37.  | Current consumption in Standby mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . 104     |
| Table 38.  | Current consumption in Shutdown mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                              | . 105     |
| Table 39.  | Current consumption in VBAT mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                            | . 107     |
| Table 40.  | Peripheral current consumption . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | . 109     |
| Table 41.  | Low-power mode wakeup timings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . 111     |
| Table 42.  | Regulator modes transition times . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | . 113     |

<!-- image -->

9

| Table 43.           | Wakeup time using USART/LPUART. . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 113     |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Table 44.           | High-speed external user clock characteristics. . . . . . . . . . . . . . . . . . .                                                                                                      | . 114   |
| Table 45.           | Low-speed external user clock characteristics . . . . . . . . . . . . . . . . . . .                                                                                                      | . 115   |
| Table 46.           | HSE oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | 116     |
| Table 47.           | LSE oscillator characteristics (f LSE = 32.768 kHz) . . . . . . . . . . . . . . . .                                                                                                      | 117     |
| Table 48.           | HSI16 oscillator characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                            | 119     |
| Table 49.           | MSI oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | .121    |
| Table 50.           | HSI48 oscillator characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                            | 124     |
| Table 51.           | LSI oscillator characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | 125     |
| Table 52.           | PLL, PLLSAI1 characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                             | 125     |
| Table 53.           | Flash memory characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | 127     |
| Table 54.           | Flash memory endurance and data retention . . . . . . . . . . . . . . . . . . . .                                                                                                        | 127     |
| Table 55.           | EMS characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | 128     |
| Table 56.           | EMI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | 129     |
| Table 57.           | ESD absolute maximum ratings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                 | . 129   |
| Table 58.           | Electrical sensitivities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | 130     |
| Table 59.           | I/O current injection susceptibility . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | 130     |
| Table 60.           | I/O static characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | 131     |
| Table 61.           | Output voltage characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | 133     |
| Table 62.           | I/O AC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | 134     |
| Table 63.           | NRST pin characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | 136     |
| Table 64.           | EXTI Input Characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | 137     |
| Table 65.           | Analog switches booster characteristics. . . . . . . . . . . . . . . . . . . . . . . .                                                                                                   | . 137   |
| Table 66.           | ADC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | 138     |
| Table 67.           | Maximum ADC RAIN . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                             | 140     |
| Table 68.           | ADC accuracy - limited test conditions 1 . . . . . . . . . . . . . . . . . . . . . . .                                                                                                   | 142     |
| Table 69.           | ADC accuracy - limited test conditions 2 . . . . . . . . . . . . . . . . . . . . . . .                                                                                                   | 144     |
| Table 70.           | ADC accuracy - limited test conditions 3 . . . . . . . . . . . . . . . . . . . . . . .                                                                                                   | 146     |
| Table 71.           | ADC accuracy - limited test conditions 4 . . . . . . . . . . . . . . . . . . . . . . . DAC characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 148 151 |
| Table 72.           | DAC                                                                                                                                                                                      |         |
| Table 73.           | accuracy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | 154     |
| Table 74.           | VREFBUF characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                            | 156     |
| Table 75.           | COMP characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | 158     |
| Table 76.           | OPAMP characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                            | 159     |
| Table 77.           | TS characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | 162     |
| Table 78.           | V BAT monitoring characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                             | 163     |
| Table 79.           | V BAT charging characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | 163     |
| Table 81.           | IWDG min/max timeout period at 32 kHz (LSI). . . . . . . . . . . . . . . . . . .                                                                                                         | . 164   |
| Table 82.           | WWDGmin/max timeout value at 80 MHz (PCLK). . . . . . . . . . . . . . . .                                                                                                                | . 164   |
| Table 83.           | I2C analog filter characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | 165     |
| Table 84.           | SPI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | 166     |
| Table 85.           | Quad SPI characteristics in SDR mode . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                   | 169     |
| Table 86.           | QUADSPI characteristics in DDR mode. . . . . . . . . . . . . . . . . . . . . . . .                                                                                                       | 170     |
| Table 87.           | SAI characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | 172     |
| Table 88.           | SD / MMC dynamic characteristics, VDD=2.7 V to 3.6 V . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | 174 175 |
| Table 89. Table 90. | eMMC dynamic characteristics, VDD = 1.71 V to 1.9 V SWPMI electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                         | 176     |
| Table 91.           | LQPF100 - 100-pin, 14 x 14 mm low-profile quad flat package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                    | 177     |
| Table 92.           | . . . . . UFBGA100 - 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             | . 180   |

<!-- image -->

| Table 93.   | UFBGA100 recommended PCB design rules (0.5 mm pitch BGA) . . . . . . . . . . .                                                                                                                   | . 181   |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Table 94.   | LQFP64 - 64-pin, 10 x 10 mm low-profile quad flat package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                  | . 183   |
| Table 95.   | UFBGA64 - 64-ball, 5 x 5 mm, 0.5 mm pitch ultra profile fine pitch ball grid array package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 186   |
| Table 96.   | UFBGA64 recommended PCB design rules (0.5 mm pitch BGA) . . . . . . . . . . . .                                                                                                                  | . 186   |
| Table 97.   | WLCSP64 - 64-ball, 3.141 x 3.127 mm, 0.35 mm pitch wafer level chip scale package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . 188   |
| Table 98.   | WLCSP64 recommended PCB design rules (0.35 mm pitch) . . . . . . . . . . . . . . .                                                                                                               | . 189   |
| Table 99.   | WLCSP49 - 49-ball, 3.141 x 3.127 mm, 0.4 mm pitch wafer level chip scale package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . 192   |
| Table 100.  | WLCSP49 recommended PCB design rules (0.4 mm pitch) . . . . . . . . . . . . . . . .                                                                                                              | . 193   |
| Table 101.  | LQFP48 - 48-pin, 7 x 7 mm low-profile quad flat package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                      | . 195   |
| Table 102.  | UFQFPN48 - 48-lead, 7x7 mm, 0.5 mm pitch, ultra thin fine pitch quad flat package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . 198   |
| Table 103.  | UFQFPN32 - 32-pin, 5x5 mm, 0.5 mm pitch ultra thin fine pitch quad flat package mechanical data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . 201   |
| Table 104.  | Package thermal characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 203   |
| Table 105.  | STM32L431xx ordering information scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                  | . 206   |
| Table 106.  | Document revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . 207   |

<!-- image -->

9

## List of figures

| Figure 1.   | STM32L431xx block diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . . 16   |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| Figure 2.   | Power supply overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                            | . . 21   |
| Figure 3.   | Power-up/down sequence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                 | . . 22   |
| Figure 4.   | Clock tree . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | . . 35   |
| Figure 5.   | Voltage reference buffer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                           | . . 40   |
| Figure 6.   | STM32L431Vx LQFP100 pinout (1) . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . . 55 . |
| Figure 7.   | STM32L431Vx UFBGA100 ballout (1) . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 56     |
| Figure 8.   | STM32L431Rx LQFP64 pinout (1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . 56   |
| Figure 9.   | STM32L431Rx UFBGA64 ballout (1) . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | . . 57   |
| Figure 10.  | STM32L431Rx WLCSP64 pinout (1) . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . 57   |
| Figure 11.  | STM32L431Cx WLCSP49 pinout (1) . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . . 57   |
| Figure 12.  | STM32L431Cx LQFP48 pinout (1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . 58   |
| Figure 13.  | STM32L431Cx UFQFPN48 pinout (1) . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . . 58   |
| Figure 14.  | STM32L431Kx UFQFPN32 pinout (1) . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . . 59   |
| Figure 15.  | STM32L431xx memory map. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . . 80   |
| Figure 16.  | Pin loading conditions. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                          | . . 84   |
| Figure 17.  | Pin input voltage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                      | . . 84   |
| Figure 18.  | Power supply scheme. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                             | . . 85   |
| Figure 19.  | Current consumption measurement scheme . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . . 86   |
| Figure 20.  | VREFINT versus temperature . . . . . . . . . . . . . . . . . . . .                                                                                                         | . . 92   |
| Figure 21.  | High-speed external clock source AC timing diagram . . . . . . . . . . . . .                                                                                               | . 114    |
| Figure 22.  | Low-speed external clock source AC timing diagram. . . . . . . . . . . . . .                                                                                               | . 115    |
| Figure 23.  | Typical application with an 8 MHz crystal . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . 117    |
| Figure 24.  | Typical application with a 32.768 kHz crystal . . . . . . . . . . . . . . . . . . . .                                                                                      | . 118    |
| Figure 25.  | HSI16 frequency versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . 120    |
| Figure 26.  | Typical current consumption versus MSI frequency . . . . . . . . . . . . . . .                                                                                             | . 123    |
| Figure 27.  | HSI48 frequency versus temperature . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . 125    |
| Figure 28.  | I/O input characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                          | . 132    |
| Figure 29.  | I/O AC characteristics definition (1) . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                              | . 136    |
| Figure 30.  | Recommended NRST pin protection . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . 137    |
| Figure 31.  | ADC accuracy characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . 149    |
| Figure 32.  | Typical connection diagram using the ADC . . . . . . . . . . . . . . . . . . . . .                                                                                         | . 150    |
| Figure 33.  | 12-bit buffered / non-buffered DAC. . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . 153    |
| Figure 34.  | SPI timing diagram - slave mode and CPHA = 0 . . . . . . . . . . . . . . . . .                                                                                             | . 167    |
| Figure 35.  | SPI timing diagram - slave mode and CPHA = 1 . . . . . . . . . . . . . . . . .                                                                                             | . 168    |
| Figure 36.  | SPI timing diagram - master mode . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . 168    |
| Figure 37.  | Quad SPI timing diagram - SDR mode. . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . 171    |
| Figure 38.  | Quad SPI timing diagram - DDR mode. . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . 171    |
| Figure 39.  | SAI master timing waveforms. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                 | . 173    |
| Figure 40.  | SAI slave timing waveforms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                               | . 174    |
| Figure 41.  | SDIO high-speed mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                               | . 175    |
| Figure 42.  | SD default mode. . . . . . . .                                                                                                                                             | . 176    |
| Figure 43.  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . LQFP100 - 100-pin, 14 x 14 mm low-profile quad flat package                                            | . 177    |
| Figure 44.  | outline LQFP100 - 100-pin, 14 x 14 mm low-profile quad flat recommended footprint. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                 | . 178    |
| Figure 45.  | LQFP100 marking (package top view) . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 179    |
| Figure 46.  | UFBGA100 - 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 180    |

<!-- image -->

| Figure 47.   | UFBGA100 - 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . 181   |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Figure 48.   | UFBGA100 marking (package top view) . .                                                                                                                                                                                                | . 182   |
| Figure 49.   | LQFP64 - 64-pin, 10 x 10 mm low-profile quad flat package outline . . . . . . .                                                                                                                                                        | . 183   |
| Figure 50.   | LQFP64 - 64-pin, 10 x 10 mm low-profile quad flat package recommended footprint. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                     | . 184   |
| Figure 51.   | LQFP64 marking (package top view) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                        | . 185   |
| Figure 52.   | UFBGA64 - 64-ball, 5 x 5 mm, 0.5 mm pitch ultra profile fine pitch ball grid array package outline . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                               | . 185   |
| Figure 53.   | UFBGA64 - 64-ball, 5 x 5 mm, 0.5 mm pitch ultra profile fine pitch ball grid array package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                           | . 186   |
| Figure 54.   | UFBGA64 marking (package top view) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                           | . 187   |
| Figure 55.   | WLCSP64 - 64-ball, 3.141 x 3.127 mm, 0.35 mm pitch wafer level chip scale package outline. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                               | . 188   |
| Figure 56.   | WLCSP64 - 64-ball, 3.141 x 3.127 mm, 0.35 mm pitch wafer level chip scale package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . 189   |
| Figure 57.   | WLCSP64 marking (package top view) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                           | . 190   |
| Figure 58.   | WLCSP49 - 49-ball, 3.141 x 3.127 mm, 0.4 mm pitch wafer level chip scale package outline. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                | . 191   |
| Figure 59.   | WLCSP49 - 49-ball, 3.141 x 3.127 mm, 0.4 mm pitch wafer level chip scale package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                             | . 192   |
| Figure 60.   | WLCSP49 marking (package top view) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                           | . 193   |
| Figure 61.   | LQFP48 - 48-pin, 7 x 7 mm low-profile quad flat package outline . . . . . . . . .                                                                                                                                                      | . 194   |
| Figure 62.   | LQFP48 - 48-pin, 7 x 7 mm low-profile quad flat package recommended footprint. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                       | . 196   |
| Figure 63.   | LQFP48 marking (package top view) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                        | . 196   |
| Figure 64.   | UFQFPN48 - 48-lead, 7x7 mm, 0.5 mm pitch, ultra thin fine pitch quad flat package outline. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                               | . 197   |
| Figure 65.   | UFQFPN48 - 48-lead, 7x7 mm, 0.5 mm pitch, ultra thin fine pitch quad flat package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                            | . 198   |
| Figure 66.   | UFQFPN48 marking (package top view) . . . .                                                                                                                                                                                            | . 199   |
| Figure 67.   | . . . . . . . . . . . . . . . . . . . . . . . . UFQFPN32 - 32-pin, 5x5 mm, 0.5 mm pitch ultra thin fine pitch quad flat package outline. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 199   |
| Figure 68.   | UFQFPN32 - 32-pin, 5x5 mm, 0.5 mm pitch ultra thin fine pitch quad flat package recommended footprint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                              | . 201   |
| Figure 69.   | UFQFPN32 marking (package top view) . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                            | . 202   |
| Figure 70.   | LQFP64 P D max vs. T A . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                               | . 205   |

<!-- image -->

11

## 1 Introduction

This datasheet provides the ordering information and mechanical device characteristics of the STM32L431xx microcontrollers.

This document should be read in conjunction with the STM32L43xxx/44xxx/45xxx/46xxx reference manual (RM0394). The reference manual is available from the STMicroelectronics website www.st.com .

For information on the Arm ®(a) Cortex ® -M4 core, please refer to the Cortex ® -M4 Technical Reference Manual, available from the www.arm.com website.

<!-- image -->

<!-- image -->

## 2 Description

The STM32L431xx devices are the ultra-low-power microcontrollers based on the highperformance Arm ®  Cortex ® -M4 32-bit RISC core operating at a frequency of up to 80 MHz. The Cortex-M4 core features a Floating point unit (FPU) single precision which supports all Arm ®  single-precision data-processing instructions and data types. It also implements a full set of DSP instructions and a memory protection unit (MPU) which enhances application security.

The STM32L431xx devices embed high-speed memories (Flash memory up to 256 Kbyte, 64 Kbyte of SRAM), a Quad SPI flash memories interface (available on all packages) and an extensive range of enhanced I/Os and peripherals connected to two APB buses, two AHB buses and a 32-bit multi-AHB bus matrix.

The STM32L431xx devices embed several protection mechanisms for embedded Flash memory and SRAM: readout protection, write protection, proprietary code readout protection and Firewall.

The devices offer a fast 12-bit ADC (5 Msps), two comparators, one operational amplifier, two DAC channels, an internal voltage reference buffer, a low-power RTC, one generalpurpose 32-bit timer, one 16-bit PWM timer dedicated to motor control, four general-purpose 16-bit timers, and two 16-bit low-power timers.

In addition, up to 21 capacitive sensing channels are available.

They also feature standard and advanced communication interfaces.

- Three I2Cs
- Three SPIs
- Three USARTs and one Low-Power UART.
- One SAI (Serial Audio Interfaces)
- One SDMMC
- One CAN
- One SWPMI (Single Wire Protocol Master Interface)

The STM32L431xx operates in the -40 to +85 °C (+105 °C junction), -40 to +105 °C (+125 °C junction) and -40 to +125 °C (+130 °C junction) temperature ranges from a 1.71 to 3.6 V power supply. A comprehensive set of power-saving modes allows the design of lowpower applications.

Some independent power supplies are supported: analog independent supply input for ADC, DAC, OPAMP and comparators. A VBAT input allows to backup the RTC and backup registers.

The STM32L431xx family offers nine packages from 32 to 100-pin packages.

Table 2. STM32L431xx family device features and peripheral counts

| Peripheral   | STM32L431Vx   | STM32L431Rx   | STM32L431Rx   | STM32L431Cx   | STM32L431Cx   | STM32L431Kx   | STM32L431Kx   |
|--------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| Flash memory | 256KB         | 128KB         | 256KB         | 128KB         | 256KB         | 128KB         | 256KB         |
| SRAM         | 64KB          | 64KB          | 64KB          | 64KB          | 64KB          | 64KB          | 64KB          |
| Quad SPI     | Yes           | Yes           | Yes           | Yes           | Yes           | Yes           | Yes           |

<!-- image -->

54

Table 2. STM32L431xx family device features and peripheral counts (continued)

| Peripheral                                                 | Peripheral                             | STM32L431Vx           | STM32L431Rx           | STM32L431Cx           | STM32L431Kx           |
|------------------------------------------------------------|----------------------------------------|-----------------------|-----------------------|-----------------------|-----------------------|
| Timers                                                     | Advanced control                       | 1 (16-bit)            | 1 (16-bit)            | 1 (16-bit)            | 1 (16-bit)            |
| Timers                                                     | General purpose                        | 2 (16-bit) 1 (32-bit) | 2 (16-bit) 1 (32-bit) | 2 (16-bit) 1 (32-bit) | 2 (16-bit) 1 (32-bit) |
| Timers                                                     | Basic                                  | 2 (16-bit)            | 2 (16-bit)            | 2 (16-bit)            | 2 (16-bit)            |
| Timers                                                     | Low - power                            | 2 (16-bit)            | 2 (16-bit)            | 2 (16-bit)            | 2 (16-bit)            |
| Timers                                                     | SysTick timer                          | 1                     | 1                     | 1                     | 1                     |
| Timers                                                     | Watchdog timers (indepen dent, window) | 2                     | 2                     | 2                     | 2                     |
|                                                            | SPI                                    |                       |                       |                       |                       |
| Comm. interfaces                                           |                                        | 3                     | 3                     | 3                     | 2                     |
| Comm. interfaces                                           | I 2 C                                  | 3                     | 3                     | 3                     | 2                     |
| Comm. interfaces                                           | USART LPUART                           | 3                     | 1                     | 3                     | 2 1                   |
| Comm. interfaces                                           | SAI                                    | 1                     | 1                     | 1                     | 1                     |
| Comm. interfaces                                           | CAN                                    | 1                     | 1                     | 1                     | 1                     |
| Comm. interfaces                                           | SDMMC                                  | No                    | No                    | No                    | No                    |
| Comm. interfaces                                           | SWPMI                                  | Yes                   | Yes                   | Yes                   | Yes                   |
| RTC                                                        |                                        | Yes                   | Yes                   | Yes                   | Yes                   |
| Tamper pins                                                | Tamper pins                            | 3                     | 2                     | 2                     | 1                     |
| Random generator                                           | Random generator                       | Yes                   | Yes                   | Yes                   | Yes                   |
| GPIOs                                                      | GPIOs                                  | 83                    | 52                    | 38 or 39 (1)          | 26                    |
| Wakeup pins                                                | Wakeup pins                            | 5                     | 4                     | 3                     | 2                     |
| Capacitive Number of channels 12-bitADC Number of channels | sensing                                | 21 1 16               | 12 1 16               | 6 1 10                | 3 1 10                |
| 12-bit DAC channels                                        | 12-bit DAC channels                    | 2                     | 2                     | 2                     | 2                     |
| Internal voltage reference buffer                          | Internal voltage reference buffer      | Yes                   | No                    | No                    | No                    |
| Analog comparator                                          | Analog comparator                      | 2                     | 2                     | 2                     | 2                     |
| Operational amplifiers                                     | Operational amplifiers                 | 1                     | 1                     | 1                     | 1                     |
| Max. CPU frequency                                         | Max. CPU frequency                     | 80 MHz                | 80 MHz                | 80 MHz                | 80 MHz                |
| Operating voltage                                          | Operating voltage                      | 1.71 to 3.6 V         | 1.71 to 3.6 V         | 1.71 to 3.6 V         | 1.71 to 3.6 V         |

<!-- image -->

Table 2. STM32L431xx family device features and peripheral counts (continued)

| Peripheral            | STM32L431Vx                                                                                                                                     | STM32L431Rx                                                                                                                                     | STM32L431Cx                                                                                                                                     | STM32L431Kx                                                                                                                                     |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| Operating temperature | Ambient operating temperature: -40 to 85 °C / -40 to 105 °C / -40 to 125 °C Junction temperature: -40 to 105 °C / -40 to 125 °C / -40 to 130 °C | Ambient operating temperature: -40 to 85 °C / -40 to 105 °C / -40 to 125 °C Junction temperature: -40 to 105 °C / -40 to 125 °C / -40 to 130 °C | Ambient operating temperature: -40 to 85 °C / -40 to 105 °C / -40 to 125 °C Junction temperature: -40 to 105 °C / -40 to 125 °C / -40 to 130 °C | Ambient operating temperature: -40 to 85 °C / -40 to 105 °C / -40 to 125 °C Junction temperature: -40 to 105 °C / -40 to 125 °C / -40 to 130 °C |
| Packages              | LQFP100 UFBGA100                                                                                                                                | WLCSP64 LQFP64 UFBGA64                                                                                                                          | WLCSP49 LQFP48 UFQFPN48                                                                                                                         | UFQFPN32                                                                                                                                        |

1. For WLCSP49 package.

<!-- image -->

54

Figure 1. STM32L431xx block diagram

<!-- image -->

Note: AF: alternate function on I/O pins.

16/208

<!-- image -->

## 3 Functional overview

## 3.1 Arm ®  Cortex ® -M4 core with FPU

The Arm ®  Cortex ® -M4 with FPU processor is the latest generation of Arm ® processors for embedded systems. It was developed to provide a low-cost platform that meets the needs of MCU implementation, with a reduced pin count and low-power consumption, while delivering outstanding computational performance and an advanced response to interrupts.

The Arm ®  Cortex ® -M4 with FPU 32-bit RISC processor features exceptional codeefficiency, delivering the high-performance expected from an Arm ®  core in the memory size usually associated with 8- and 16-bit devices.

The processor supports a set of DSP instructions which allow efficient signal processing and complex algorithm execution.

Its single precision FPU speeds up software development by using metalanguage development tools, while avoiding saturation.

With its embedded Arm ®  core, the STM32L431xx family is compatible with all Arm ®  tools and software.

Figure 1 shows the general block diagram of the STM32L431xx family devices.

## 3.2 Adaptive real-time memory accelerator (ART Accelerator™)

The ART Accelerator™ is a memory accelerator which is optimized for STM32 industrystandard Arm ®  Cortex ® -M4 processors. It balances the inherent performance advantage of the Arm ®  Cortex ® -M4 over Flash memory technologies, which normally requires the processor to wait for the Flash memory at higher frequencies.

To release the processor near 100 DMIPS performance at 80MHz, the accelerator implements an instruction prefetch queue and branch cache, which increases program execution speed from the 64-bit Flash memory. Based on CoreMark benchmark, the performance achieved thanks to the ART accelerator is equivalent to 0 wait state program execution from Flash memory at a CPU frequency up to 80 MHz.

## 3.3 Memory protection unit

The memory protection unit (MPU) is used to manage the CPU accesses to memory to prevent one task to accidentally corrupt the memory or resources used by any other active task. This memory area is organized into up to 8 protected areas that can in turn be divided up into 8 subareas. The protection area sizes are between 32 bytes and the whole 4 gigabytes of addressable memory.

The MPU is especially helpful for applications where some critical or certified code has to be protected against the misbehavior of other tasks. It is usually managed by an RTOS (realtime operating system). If a program accesses a memory location that is prohibited by the MPU, the RTOS can detect it and take action. In an RTOS environment, the kernel can dynamically update the MPU area setting, based on the process to be executed.

The MPU is optional and can be bypassed for applications that do not need it.

<!-- image -->

54

## 3.4 Embedded Flash memory

STM32L431xx devices feature up to 256 Kbyte of embedded Flash memory available for storing programs and data in single bank architecture. The Flash memory contains 128 pages of 2 Kbyte.

Flexible protections can be configured thanks to option bytes:

- Readout protection (RDP) to protect the whole memory. Three levels are available:
- -Level 0: no readout protection
- -Level 1: memory readout protection: the Flash memory cannot be read from or written to if either debug features are connected, boot in RAM or bootloader is selected
- -Level 2: chip readout protection: debug features (Cortex-M4 JTAG and serial wire), boot in RAM and bootloader selection are disabled (JTAG fuse). This selection is irreversible.
- Write protection (WRP): the protected area is protected against erasing and programming. Two areas can be selected, with 2-Kbyte granularity.
- Proprietary code readout protection (PCROP): a part of the flash memory can be protected against read and write from third parties. The protected area is execute-only: it can only be reached by the STM32 CPU, as an instruction code, while all other accesses (DMA, debug and CPU data read, write and erase) are strictly prohibited. The PCROP area granularity is 64-bit wide. An additional option bit (PCROP\_RDP) allows to select if the PCROP area is erased or not when the RDP protection is changed from Level 1 to Level 0.

Table 3. Access status versus readout protection level and execution modes

| Area             | Protection level   | User execution   | User execution   | User execution   | Debug, boot from RAM or boot from system memory (loader)   | Debug, boot from RAM or boot from system memory (loader)   | Debug, boot from RAM or boot from system memory (loader)   |
|------------------|--------------------|------------------|------------------|------------------|------------------------------------------------------------|------------------------------------------------------------|------------------------------------------------------------|
| Area             | Protection level   | Read             | Write            | Erase            | Read                                                       | Write                                                      | Erase                                                      |
| Main memory      | 1                  | Yes              | Yes              | Yes              | No                                                         | No                                                         | No                                                         |
| Main memory      | 2                  | Yes              | Yes              | Yes              | N/A                                                        | N/A                                                        | N/A                                                        |
| System memory    | 1                  | Yes              | No               | No               | Yes                                                        | No                                                         | No                                                         |
| System memory    | 2                  | Yes              | No               | No               | N/A                                                        | N/A                                                        | N/A                                                        |
| Option bytes     | 1                  | Yes              | Yes              | Yes              | Yes                                                        | Yes                                                        | Yes                                                        |
| Option bytes     | 2                  | Yes              | No               | No               | N/A                                                        | N/A                                                        | N/A                                                        |
| Backup registers | 1                  | Yes              | Yes              | N/A (1)          | No                                                         | No                                                         | N/A (1)                                                    |
| Backup registers | 2                  | Yes              | Yes              | N/A              | N/A                                                        | N/A                                                        | N/A                                                        |
| SRAM2            | 1                  | Yes              | Yes              | Yes (1)          | No                                                         | No                                                         | No (1)                                                     |
| SRAM2            | 2                  | Yes              | Yes              | Yes              | N/A                                                        | N/A                                                        | N/A                                                        |

1. Erased when RDP change from Level 1 to Level 0.

<!-- image -->

<!-- image -->

The whole non-volatile memory embeds the error correction code (ECC) feature supporting:

- single error detection and correction
- double error detection.
- The address of the ECC fail can be read in the ECC register

## 3.5 Embedded SRAM

STM32L431xx devices feature 64 Kbyte of embedded SRAM. This SRAM is split into two blocks:

- 48 Kbyte mapped at address 0x2000 0000 (SRAM1)
- 16 Kbyte located at address 0x1000 0000 with hardware parity check (SRAM2).

This memory is also mapped at address 0x2000 C000, offering a contiguous address space with the SRAM1 (16 Kbyte aliased by bit band)

This block is accessed through the ICode/DCode buses for maximum performance. These 16 Kbyte SRAM can also be retained in Standby mode.

The SRAM2 can be write-protected with 1 Kbyte granularity.

The memory can be accessed in read/write at CPU clock speed with 0 wait states.

## 3.6 Firewall

The device embeds a Firewall which protects code sensitive and secure data from any access performed by a code executed outside of the protected areas.

Each illegal access generates a reset which kills immediately the detected intrusion.

The Firewall main features are the following:

- Three segments can be protected and defined thanks to the Firewall registers:
- -Code segment (located in Flash or SRAM1 if defined as executable protected area)
- -Non-volatile data segment (located in Flash)
- -Volatile data segment (located in SRAM1)
- The start address and the length of each segments are configurable:
- -Code segment: up to 1024 Kbyte with granularity of 256 bytes
- -Non-volatile data segment: up to 1024 Kbyte with granularity of 256 bytes
- -Volatile data segment: up to 48 Kbyte with a granularity of 64 bytes
- Specific mechanism implemented to open the Firewall to get access to the protected areas (call gate entry sequence)
- Volatile data segment can be shared or not with the non-protected code
- Volatile data segment can be executed or not depending on the Firewall configuration

The Flash readout protection must be set to level 2 in order to reach the expected level of protection.

54

## 3.7 Boot modes

At startup, BOOT0 pin or nSWBOOT0 option bit, and BOOT1 option bit are used to select one of three boot options:

- Boot from user Flash
- Boot from system memory
- Boot from embedded SRAM

BOOT0 value may come from the PH3-BOOT0 pin or from an option bit depending on the value of a user option bit to free the GPIO pad if needed.

A Flash empty check mechanism is implemented to force the boot from system flash if the first flash memory location is not programmed and if the boot selection is configured to boot from main flash.

The boot loader is located in system memory. It is used to reprogram the Flash memory by using USART, I2C, SPI or CAN.

## 3.8 Cyclic redundancy check calculation unit (CRC)

The CRC (cyclic redundancy check) calculation unit is used to get a CRC code using a configurable generator polynomial value and size.

Among other applications, CRC-based techniques are used to verify data transmission or storage integrity. In the scope of the EN/IEC 60335-1 standard, they offer a means of verifying the Flash memory integrity. The CRC calculation unit helps compute a signature of the software during runtime, to be compared with a reference signature generated at linktime and stored at a given memory location.

## 3.9 Power supply management

## 3.9.1 Power supply schemes

- VDD  = 1.71 to 3.6 V: external power supply for I/Os (V DDIO1 ), the internal regulator and the system analog such as reset, power management and internal clocks. It is provided externally through VDD pins.
- VDDA  = 1.62 V (ADCs/COMPs) / 1.8 (DAC/OPAMP) to 3.6 V: external analog power supply for ADCs, DAC, OPAMPs, Comparators and Voltage reference buffer. The V DDA voltage level is independent from the V DD  voltage.
- VBAT  = 1.55 to 3.6 V: power supply for RTC, external clock 32 kHz oscillator and backup registers (through power switch) when V DD  is not present.

Note: When the functions supplied by V DDA  are not used, this supply should preferably be shorted to V DD .

If these supplies are tied to ground, the I/Os supplied by these power supplies are not 5 V

- Note: tolerant (refer to Table 19: Voltage characteristics).

VDDIOx  is the I/Os general purpose digital functions supply. V DDIOx  represents V DDIO1 , with

<!-- image -->

- Note: VDDIO1  = V DD .

<!-- image -->

Figure 2. Power supply overview

<!-- image -->

During power-up and power-down phases, the following power sequence requirements must be respected:

- When V DD  is below 1 V, other power supplies (V DDA ) must remain below V DD  + 300 mV.
- When V DD  is above 1 V, all power supplies are independent.

During the power-down phase, V DD  can temporarily become lower than other supplies only if the energy provided to the MCU remains below 1 mJ; this allows external decoupling capacitors to be discharged with different time constants during the power- down transient phase.

54

.6

RO

1

Power-on

VDDx(")

VDD

<!-- image -->

1. VDDX  refers to V DDA .

## 3.9.2 Power supply supervisor

The device has an integrated ultra-low-power brown-out reset (BOR) active in all modes except Shutdown and ensuring proper operation after power-on and during power down. The device remains in reset mode when the monitored supply voltage V DD  is below a specified threshold, without the need for an external reset circuit.

The lowest BOR level is 1.71V at power on, and other higher thresholds can be selected through option bytes.The device features an embedded programmable voltage detector (PVD) that monitors the V DD  power supply and compares it to the VPVD threshold. An interrupt can be generated when V DD  drops below the VPVD threshold and/or when V DD  is higher than the VPVD threshold. The interrupt service routine can then generate a warning message and/or put the MCU into a safe state. The PVD is enabled by software.

In addition, the device embeds a Peripheral Voltage Monitor which compares the independent supply voltage V DDA   with a fixed threshold in order to ensure that the peripheral is in its functional supply range.

Figure 3. Power-up/down sequence

<!-- image -->

## 3.9.3 Voltage regulator

Two embedded linear voltage regulators supply most of the digital circuitries: the main regulator (MR) and the low-power regulator (LPR).

- The MR is used in the Run and Sleep modes and in the Stop 0 mode.
- The LPR is used in Low-Power Run, Low-Power Sleep, Stop 1 and Stop 2 modes. It is also used to supply the 16 Kbyte SRAM2 in Standby with SRAM2 retention.
- Both regulators are in power-down in Standby and Shutdown modes: the regulator output is in high impedance, and the kernel circuitry is powered down thus inducing zero consumption.

The ultralow-power STM32L431xx supports dynamic voltage scaling to optimize its power consumption in run mode. The voltage from the Main Regulator that supplies the logic (V CORE ) can be adjusted according to the system's maximum operating frequency.

There are two power consumption ranges:

- Range 1 with the CPU running at up to 80 MHz.
- Range 2 with a maximum CPU frequency of 26 MHz. All peripheral clocks are also limited to 26 MHz.

The V CORE  can be supplied by the low-power regulator, the main regulator being switched off. The system is then in Low-power run mode.

- Low-power run mode with the CPU running at up to 2 MHz. Peripherals with independent clock can be clocked by HSI16.

## 3.9.4 Low-power modes

The ultra-low-power STM32L431xx supports seven low-power modes to achieve the best compromise between low-power consumption, short startup time, available peripherals and available wakeup sources.

<!-- image -->

54

<!-- image -->

Table 4. STM32L431xx modes overview

| Mode    | Regulator (1)   | CPU   | Flash   | SRAM   | Clocks         | DMA& Peripherals (2)                                                                                                       | Wakeup source                                                                                                  | Consumption (3)   | Wakeup time                        |
|---------|-----------------|-------|---------|--------|----------------|----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|-------------------|------------------------------------|
| Run     | MR range 1      | Yes   | ON (4)  | ON     | Any            | All                                                                                                                        | N/A                                                                                                            | 97 µA/MHz         | N/A                                |
| Run     | MR range2       | Yes   | ON (4)  | ON     | Any            | All except RNG                                                                                                             | N/A                                                                                                            | 84 µA/MHz         | N/A                                |
| LPRun   | LPR             | Yes   | ON (4)  | ON     | Any except PLL | All except USB_FS, RNG                                                                                                     | N/A                                                                                                            | 94 µA/MHz         | to Range 1: 4 µs to Range 2: 64 µs |
| Sleep   | MR range 1      | No    | ON (4)  | ON (5) | Any            | All                                                                                                                        | Any interrupt or event                                                                                         | 28 µA/MHz         | 6 cycles                           |
| Sleep   | MR range2       | No    | ON (4)  | ON (5) | Any            | All except RNG                                                                                                             | Any interrupt or event                                                                                         | 26 µA/MHz         | 6 cycles                           |
| LPSleep | LPR             | No    | ON (4)  | ON (5) | Any except PLL | All except USB_FS, RNG                                                                                                     | Any interrupt or event                                                                                         | 29 µA/MHz         | 6 cycles                           |
| Stop 0  | MR Range 1      | No    | OFF     | ON     | LSE            | BOR, PVD, PVM RTC, IWDG COMPx (x=1,2) DAC1 OPAMPx (x=1) USARTx (x=1...3) (6) LPUART1 (6) I2Cx (x=1...3) (7) LPTIMx (x=1,2) | Reset pin, all I/Os BOR, PVD, PVM RTC, IWDG COMPx (x=1..2) USARTx (x=1...3) (6) LPUART1 (6) I2Cx (x=1...3) (7) | 108 µA            | 2.4 µs in SRAM 4.1 µs in Flash     |
| Stop 0  | MR Range 2      |       |         |        | LSI            | *** All other peripherals are frozen.                                                                                      | LPTIMx (x=1,2) SWPMI1 (8)                                                                                      | 108 µA            | 2.4 µs in SRAM 4.1 µs in Flash     |

<!-- image -->

## Table 4. STM32L431xx modes overview (continued)

| Mode   | Regulator (1)   | CPU    | Flash   | SRAM    | Clocks                                                                                                                                                           | DMA& Peripherals (2)                                                                                                                     | Wakeup source                                                                          | Consumption (3)              | Wakeup time                    |
|--------|-----------------|--------|---------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|------------------------------|--------------------------------|
| Stop 1 | LPR             | No Off | ON      | LSE LSI | BOR, PVD, PVM RTC, IWDG COMPx (x=1,2) DAC1 OPAMPx (x=1) USARTx (x=1...3) (6) LPUART1 (6) I2Cx (x=1...3) (7) LPTIMx (x=1,2) *** All other peripherals are frozen. | Reset pin, all I/Os BOR, PVD, PVM RTC, IWDG COMPx (x=1..2) USARTx (x=1...3) (6) LPUART1 (6) I2Cx (x=1...3) (7) LPTIMx (x=1,2) SWPMI1 (8) |                                                                                        | 4.34 µA w/o RTC 4.63 µAw RTC | 6.3 µs in SRAM 7.8 µs in Flash |
| Stop 2 | LPR             | No Off | ON      |         | LSE LSI                                                                                                                                                          | BOR, PVD, PVM RTC, IWDG COMPx (x=1..2) I2C3 (7) LPUART1 (6) LPTIM1 *** All other peripherals are frozen.                                 | Reset pin, all I/Os BOR, PVD, PVM RTC, IWDG COMPx (x=1..2) I2C3 (7) LPUART1 (6) LPTIM1 | 1.3 µA w/o RTC 1.4 µA w/RTC  | 6.8 µs in SRAM 8.2 µs in Flash |

<!-- image -->

## Table 4. STM32L431xx modes overview (continued)

| Mode     | Regulator (1)   | CPU          | Flash   | SRAM         | Clocks   | DMA& Peripherals (2)                                                                                             | Wakeup source                               | Consumption (3)                | Wakeup time   |
|----------|-----------------|--------------|---------|--------------|----------|------------------------------------------------------------------------------------------------------------------|---------------------------------------------|--------------------------------|---------------|
| Standby  | LPR             | Power ed Off | Off     | SRAM 2 ON    | LSE LSI  | BOR, RTC, IWDG *** All other peripherals are                                                                     | Reset pin 5 I/Os (WKUPx) (9) BOR, RTC, IWDG | 0.20 µA w/o RTC 0.46 µA w/ RTC | 12.2 µs       |
| Standby  | OFF             | Power ed Off |         | Power ed Off | LSE LSI  | powered off. *** I/O configuration can be floating, pull-up or pull-down                                         | Reset pin 5 I/Os (WKUPx) (9) BOR, RTC, IWDG | 0.03 µA w/o RTC 0.29 µA w/ RTC | 12.2 µs       |
| Shutdown | OFF             | Power ed Off | Off     | Power ed Off | LSE      | RTC *** All other peripherals are powered off. *** I/O configuration can be floating, pull-up or pull- down (10) | Reset pin 5 I/Os (WKUPx) (9) RTC            | 0.01 µA w/o RTC 0.20 µA w/ RTC | 262 µs        |

1. LPR means Main regulator is OFF and Low-power regulator is ON.
2. All peripherals can be active or clock gated to save power consumption.
3. Typical current at V DD  = 1.8 V, 25°C. Consumptions values provided running from SRAM, Flash memory Off, 80 MHz in Range 1, 26 MHz in Range 2, 2 MHz in LPRun/LPSleep.
4. The Flash memory can be put in power-down and its clock can be gated off when executing from SRAM.
5. The SRAM1 and SRAM2 clocks can be gated on or off independently.
6. U(S)ART and LPUART reception is functional in Stop mode, and generates a wakeup interrupt on Start, address match or received frame event.
7. I2C address detection is functional in Stop mode, and generates a wakeup interrupt in case of address match.
8. SWPMI1 wakeup by resume from suspend.
9. The I/Os with wakeup from Standby/Shutdown capability are: PA0, PC13, PE6, PA2, PC5.
10. I/Os can be configured with internal pull-up, pull-down or floating in Shutdown mode but the configuration is lost when exiting the Shutdown mode.

<!-- image -->

By default, the microcontroller is in Run mode after a system or a power Reset. It is up to the user to select one of the low-power modes described below:

## · Sleep mode

In Sleep mode, only the CPU is stopped. All peripherals continue to operate and can wake up the CPU when an interrupt/event occurs.

## · Low-power run mode

This mode is achieved with V CORE  supplied by the low-power regulator to minimize the regulator's operating current. The code can be executed from SRAM or from Flash, and the CPU frequency is limited to 2 MHz. The peripherals with independent clock can be clocked by HSI16.

## · Low-power sleep mode

This mode is entered from the low-power run mode. Only the CPU clock is stopped. When wakeup is triggered by an event or an interrupt, the system reverts to the lowpower run mode.

## · Stop 0, Stop 1 and Stop 2 modes

Stop mode achieves the lowest power consumption while retaining the content of SRAM and registers. All clocks in the V CORE  domain are stopped, the PLL, the MSI RC, the HSI16 RC and the HSE crystal oscillators are disabled. The LSE or LSI is still running.

The RTC can remain active (Stop mode with RTC, Stop mode without RTC).

Some peripherals with wakeup capability can enable the HSI16 RC during Stop mode to detect their wakeup condition.

Three Stop modes are available: Stop 0, Stop 1 and Stop 2 modes. In Stop 2 mode, most of the V CORE  domain is put in a lower leakage mode.

Stop 1 offers the largest number of active peripherals and wakeup sources, a smaller wakeup time but a higher consumption than Stop 2. In Stop 0 mode, the main regulator remains ON, allowing a very fast wakeup time but with much higher consumption.

The system clock when exiting from Stop 0, Stop 1 or Stop 2 modes can be either MSI up to 48 MHz or HSI16, depending on software configuration.

## · Standby mode

The Standby mode is used to achieve the lowest power consumption with BOR. The internal regulator is switched off so that the V CORE  domain is powered off. The PLL, the MSI RC, the HSI16 RC and the HSE crystal oscillators are also switched off.

The RTC can remain active (Standby mode with RTC, Standby mode without RTC).

The brown-out reset (BOR) always remains active in Standby mode.

The state of each I/O during standby mode can be selected by software: I/O with internal pull-up, internal pull-down or floating.

After entering Standby mode, SRAM1 and register contents are lost except for registers in the Backup domain and Standby circuitry. Optionally, SRAM2 can be retained in Standby mode, supplied by the low-power Regulator (Standby with SRAM2 retention mode).

The device exits Standby mode when an external reset (NRST pin), an IWDG reset, WKUP pin event (configurable rising or falling edge), or an RTC event occurs (alarm, periodic wakeup, timestamp, tamper) or a failure is detected on LSE (CSS on LSE). The system clock after wakeup is MSI up to 8 MHz.

54

## · Shutdown mode

The Shutdown mode allows to achieve the lowest power consumption. The internal regulator is switched off so that the V CORE  domain is powered off. The PLL, the HSI16, the MSI, the LSI and the HSE oscillators are also switched off.

The RTC can remain active (Shutdown mode with RTC, Shutdown mode without RTC).

The BOR is not available in Shutdown mode. No power voltage monitoring is possible in this mode, therefore the switch to Backup domain is not supported.

SRAM1, SRAM2 and register contents are lost except for registers in the Backup domain.

The device exits Shutdown mode when an external reset (NRST pin), a WKUP pin event (configurable rising or falling edge), or an RTC event occurs (alarm, periodic wakeup, timestamp, tamper).

The system clock after wakeup is MSI at 4 MHz.

<!-- image -->

Table 5. Functionalities depending on the working mode (1)

|                                            |       |       |                | Low-        | Stop 0/1   | Stop 0/1          | Stop 2   | Stop 2            | Standby   | Standby           | Shutdown   | Shutdown          | VBAT   |
|--------------------------------------------|-------|-------|----------------|-------------|------------|-------------------|----------|-------------------|-----------|-------------------|------------|-------------------|--------|
| Peripheral                                 | Run   | Sleep | Low- power run | power sleep | -          | Wakeup capability | -        | Wakeup capability | -         | Wakeup capability | -          | Wakeup capability | VBAT   |
| CPU                                        | Y     | -     | Y              | -           | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| Flash memory(up to 256 KB)                 | O (2) | O (2) | O (2)          | O (2)       | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| SRAM1 (48 KB)                              | Y     | Y (3) | Y              | Y (3)       | Y          | -                 | Y        | -                 | -         | -                 | -          | -                 | -      |
| SRAM2 (16 KB)                              | Y     | Y (3) | Y              | Y (3)       | Y          | -                 | Y        | -                 | O (4)     | -                 | -          | -                 | -      |
| Quad SPI                                   | O     | O     | O              | O           | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| Backup Registers                           | Y     | Y     | Y              | Y           | Y          | -                 | Y        | -                 | Y         | -                 | Y          | -                 | Y      |
| Brown-out reset (BOR)                      | Y     | Y     | Y              | Y           | Y          | Y                 | Y        | Y                 | Y         | Y                 | -          | -                 | -      |
| Programmable Voltage Detector (PVD)        | O     | O     | O              | O           | O          | O                 | O        | O                 | -         | -                 | -          | -                 | -      |
| Peripheral Voltage Monitor (PVMx; x=1,3,4) | O     | O     | O              | O           | O          | O                 | O        | O                 | -         | -                 | -          | -                 | -      |
| DMA                                        | O     | O     | O              | O           | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| High Speed Internal (HSI16)                | O     | O     | O              | O           | (5)        | -                 | (5)      | -                 | -         | -                 | -          | -                 | -      |
| Oscillator RC48                            | O     | O     | -              | -           | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| HighSpeedExternal (HSE)                    | O     | O     | O              | O           | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| Low Speed Internal (LSI)                   | O     | O     | O              | O           | O          | -                 | O        | -                 | O         | -                 | -          | -                 | -      |
| Low Speed External (LSE)                   | O     | O     | O              | O           | O          | -                 | O        | -                 | O         | -                 | O          | -                 | O      |
| Multi-Speed Internal (MSI)                 | O     | O     | O              | O           | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| Clock Security System (CSS)                | O     | O     | O              | O           | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| Clock Security System on LSE               | O     | O     | O              | O           | O          | O                 | O        | O                 | O         | O                 | -          | -                 | -      |
| RTC / Auto wakeup                          | O     | O     | O              | O           | O          | O                 | O        | O                 | O         | O                 | O          | O                 | O      |
| Number of RTC Tamper pins                  | 3     | 3     | 3              | 3           | 3          | O                 | 3        | O                 | 3         | O                 | 3          | O                 | 3      |
| USARTx (x=1,2,3)                           | O     | O     | O              | O           | O (6)      | O (6)             | -        | -                 | -         | -                 | -          | -                 | -      |

<!-- image -->

54

Table 5. Functionalities depending on the working mode (1)  (continued)

|                                |       |       | Low- power   | Low- power   | Stop 0/1   | Stop 0/1          | Stop 2   | Stop 2            | Standby   | Standby           | Shutdown   | Shutdown          | VBAT   |
|--------------------------------|-------|-------|--------------|--------------|------------|-------------------|----------|-------------------|-----------|-------------------|------------|-------------------|--------|
| Peripheral                     | Run   | Sleep | run          | sleep        | -          | Wakeup capability | -        | Wakeup capability | -         | Wakeup capability | -          | Wakeup capability | VBAT   |
| Low-power UART (LPUART)        | O     | O     | O            | O            | O (6)      | O (6)             | O (6)    | O (6)             | -         | -                 | -          | -                 | -      |
| I2Cx (x=1,2)                   | O     | O     | O            | O            | O (7)      | O (7)             | -        | -                 | -         | -                 | -          | -                 | -      |
| I2C3                           | O     | O     | O            | O            | O (7)      | O (7)             | O (7)    | O (7)             | -         | -                 | -          | -                 | -      |
| SPIx (x=1,2,3)                 | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| CAN                            | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| SDMMC1                         | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| SWPMI1                         | O     | O     | O            | O            | -          | O                 | -        | -                 | -         | -                 | -          | -                 | -      |
| SAIx (x=1)                     | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| ADCx (x=1)                     | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| DAC1                           | O     | O     | O            | O            | O          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| VREFBUF                        | O     | O     | O            | O            | O          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| OPAMPx (x=1)                   | O     | O     | O            | O            | O          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| COMPx (x=1,2)                  | O     | O     | O            | O            | O          | O                 | O        | O                 | -         | -                 | -          | -                 | -      |
| Temperature sensor             | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| Timers (TIMx)                  | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| Low-power timer 1 (LPTIM1)     | O     | O     | O            | O            | O          | O                 | O        | O                 | -         | -                 | -          | -                 | -      |
| Low-power timer 2 (LPTIM2)     | O     | O     | O            | O            | O          | O                 | -        | -                 | -         | -                 | -          | -                 | -      |
| Independent watchdog (IWDG)    | O     | O     | O            | O            | O          | O                 | O        | O                 | O         | O                 | -          | -                 | -      |
| Window watchdog (WWDG)         | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| SysTick timer                  | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| Touch sensing controller (TSC) | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| Random number generator (RNG)  | O (8) | O (8) | -            | -            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| CRC calculation unit           | O     | O     | O            | O            | -          | -                 | -        | -                 | -         | -                 | -          | -                 | -      |
| GPIOs                          | O     | O     | O            | O            | O          | O                 | O        | O                 | (9)       | 5 pins (10)       | (11)       | 5 pins (10)       | -      |

<!-- image -->

1. Legend: Y = Yes (Enable). O = Optional (Disable by default. Can be enabled by software). - = Not available.
2. The Flash can be configured in power-down mode. By default, it is not in power-down mode.
3. The SRAM clock can be gated on or off.
4. SRAM2 content is preserved when the bit RRS is set in PWR\_CR3 register.
5. Some peripherals with wakeup from Stop capability can request HSI16 to be enabled. In this case, HSI16 is woken up by the peripheral, and only feeds the peripheral which requested it. HSI16 is automatically put off when the peripheral does not need it anymore.
6. UART and LPUART reception is functional in Stop mode, and generates a wakeup interrupt on Start, address match or received frame event.
7. I2C address detection is functional in Stop mode, and generates a wakeup interrupt in case of address match.
8. Voltage scaling Range 1 only.
9. I/Os can be configured with internal pull-up, pull-down or floating in Standby mode.
10. The I/Os with wakeup from Standby/Shutdown capability are: PA0, PC13, PE6, PA2, PC5.
11. I/Os can be configured with internal pull-up, pull-down or floating in Shutdown mode but the configuration is lost when exiting the Shutdown mode.

## 3.9.5 Reset mode

In order to improve the consumption under reset, the I/Os state under and after reset is 'analog state' (the I/O schmitt trigger is disable). In addition, the internal reset pull-up is deactivated when the reset source is internal.

## 3.9.6 VBAT operation

The VBAT pin allows to power the device VBAT domain from an external battery, an external supercapacitor, or from V DD  when no external battery and an external supercapacitor are present. The VBAT pin supplies the RTC with LSE and the backup registers. Three antitamper detection pins are available in VBAT mode.

VBAT operation is automatically activated when V DD  is not present.

An internal VBAT battery charging circuit is embedded and can be activated when V DD  is present.

Note: When the microcontroller is supplied from VBAT, external interrupts and RTC alarm/events do not exit it from VBAT operation.

## 3.10 Interconnect matrix

Several peripherals have direct connections between them. This allows autonomous communication between peripherals, saving CPU resources thus power supply consumption. In addition, these hardware connections allow fast and predictable latency.

Depending on peripherals, these interconnections can operate in Run, Sleep, low-power run and sleep, Stop 0, Stop 1 and Stop 2 modes.

<!-- image -->

54

Table 6. STM32L431xx peripherals interconnect matrix

| Interconnect source                                                        | Interconnect destination   | Interconnect action                                                | Run   | Sleep   | Low-power run   | Low-power sleep   | Stop 0 / Stop 1   | Stop 2   |
|----------------------------------------------------------------------------|----------------------------|--------------------------------------------------------------------|-------|---------|-----------------|-------------------|-------------------|----------|
| TIMx                                                                       | TIMx                       | Timers synchronization or chaining                                 | Y     | Y       | Y               | Y                 | -                 | -        |
| TIMx                                                                       | ADCx DAC1                  | Conversion triggers                                                | Y     | Y       | Y               | Y                 | -                 | -        |
| TIMx                                                                       | DMA                        | Memory to memory transfer trigger                                  | Y     | Y       | Y               | Y                 | -                 | -        |
| TIMx                                                                       | COMPx                      | Comparator output blanking                                         | Y     | Y       | Y               | Y                 | -                 | -        |
| TIM15/TIM16                                                                | IRTIM                      | Infrared interface output generation                               | Y     | Y       | Y               | Y                 | -                 | -        |
| COMPx                                                                      | TIM1 TIM2                  | Timer input channel, trigger, break from analog signals comparison | Y     | Y       | Y               | Y                 | -                 | -        |
| COMPx                                                                      | LPTIMERx                   | Low-power timer triggered by analog signals comparison             | Y     | Y       | Y               | Y                 | Y                 | Y (1)    |
| ADCx                                                                       | TIM1                       | Timer triggered by analog watchdog                                 | Y     | Y       | Y               | Y                 | -                 | -        |
| RTC                                                                        | TIM16                      | Timer input channel from RTC events                                | Y     | Y       | Y               | Y                 | -                 | -        |
| RTC                                                                        | LPTIMERx                   | Low-power timer triggered by RTC alarms or tampers                 | Y     | Y       | Y               | Y                 | Y                 | Y (1)    |
| All clocks sources (internal and external)                                 | TIM2 TIM15, 16             | Clock source used as input channel for RC measurement and trimming | Y     | Y       | Y               | Y                 | -                 | -        |
| CSS CPU (hard fault) RAM (parity error) Flash memory (ECC error) COMPx PVD | TIM1 TIM15,16              | Timer break                                                        | Y     | Y       | Y               | Y                 | -                 | -        |
| GPIO                                                                       | TIMx                       | External trigger                                                   | Y     | Y       | Y               | Y                 | -                 | -        |
| GPIO                                                                       | LPTIMERx                   | External trigger                                                   | Y     | Y       | Y               | Y                 | Y                 | Y (1)    |
| GPIO                                                                       | ADCx DAC1                  | Conversion external trigger                                        | Y     | Y       | Y               | Y                 | -                 | -        |

1. LPTIM1 only.

<!-- image -->

## 3.11 Clocks and startup

The clock controller (see Figure 4 ) distributes the clocks coming from different oscillators to the core and the peripherals. It also manages clock gating for low-power modes and ensures clock robustness. It features:

- Clock prescaler: to get the best trade-off between speed and current consumption, the clock frequency to the CPU and peripherals can be adjusted by a programmable prescaler
- Safe clock switching: clock sources can be changed safely on the fly in run mode through a configuration register.
- Clock management: to reduce power consumption, the clock controller can stop the clock to the core, individual peripherals or memory.
- System clock source: four different clock sources can be used to drive the master clock SYSCLK:
- -4-48 MHz high-speed external crystal or ceramic resonator (HSE), that can supply a PLL. The HSE can also be configured in bypass mode for an external clock.
- -16 MHz high-speed internal RC oscillator (HSI16), trimmable by software, that can supply a PLL
- -Multispeed internal RC oscillator (MSI), trimmable by software, able to generate 12 frequencies from 100 kHz to 48 MHz. When a 32.768 kHz clock source is available in the system (LSE), the MSI frequency can be automatically trimmed by hardware to reach better than ±0.25% accuracy. The MSI can supply a PLL.
- -System PLL which can be fed by HSE, HSI16 or MSI, with a maximum frequency at 80 MHz.
- RC48 with clock recovery system (HSI48) : internal RC48 MHz clock source can be used to drive the SDMMC or the RNG peripherals. This clock can be output on the MCO.
- Auxiliary clock source: two ultralow-power clock sources that can be used to drive the real-time clock:
- -32.768 kHz low-speed external crystal (LSE), supporting four drive capability modes. The LSE can also be configured in bypass mode for an external clock.
- -32 kHz low-speed internal RC (LSI), also used to drive the independent watchdog. The LSI clock accuracy is ±5% accuracy.
- Peripheral clock sources: Several peripherals (SDMMC, RNG, SAI, USARTs, I2Cs, LPTimers, ADC, SWPMI) have their own independent clock whatever the system clock. Two PLLs, each having three independent outputs allowing the highest flexibility, can generate independent clocks for the ADC, the SDMMC/RNG and the SAI.
- Startup clock: after reset, the microcontroller restarts by default with an internal 4 MHz clock (MSI). The prescaler ratio and clock source can be changed by the application program as soon as the code execution starts.
- Clock security system (CSS): this feature can be enabled by software. If a HSE clock failure occurs, the master clock is automatically switched to HSI16 and a software

<!-- image -->

54

interrupt is generated if enabled. LSE failure can also be detected and generated an interrupt.

- Clock-out capability:
- -MCO: microcontroller clock output: it outputs one of the internal clocks for external use by the application. Low frequency clocks (LSI, LSE) are available down to Stop 1 low power state.
- -LSCO: low speed clock output: it outputs LSI or LSE in all low-power modes down to Standby mode. LSE can also be output on LSCO in Shutdown mode. LSCO is not available in VBAT mode.

Several prescalers allow to configure the AHB frequency, the high speed APB (APB2) and the low speed APB (APB1) domains. The maximum frequency of the AHB and the APB domains is 80 MHz.

<!-- image -->

Figure 4. Clock tree

<!-- image -->

<!-- image -->

54

## 3.12 General-purpose inputs/outputs (GPIOs)

Each of the GPIO pins can be configured by software as output (push-pull or open-drain), as input (with or without pull-up or pull-down) or as peripheral alternate function. Most of the GPIO pins are shared with digital or analog alternate functions. Fast I/O toggling can be achieved thanks to their mapping on the AHB2 bus.

The I/Os alternate function configuration can be locked if needed following a specific sequence in order to avoid spurious writing to the I/Os registers.

## 3.13 Direct memory access controller (DMA)

The device embeds 2 DMAs. Refer to Table 7: DMA implementation for the features implementation.

Direct memory access (DMA) is used in order to provide high-speed data transfer between peripherals and memory as well as memory to memory. Data can be quickly moved by DMA without any CPU actions. This keeps CPU resources free for other operations.

The two DMA controllers have 14 channels in total, each dedicated to managing memory access requests from one or more peripherals. Each has an arbiter for handling the priority between DMA requests.

The DMA supports:

- 14 independently configurable channels (requests)
- Each channel is connected to dedicated hardware DMA requests, software trigger is also supported on each channel. This configuration is done by software.
- Priorities between requests from channels of one DMA are software programmable (4 levels consisting of very high, high, medium, low) or hardware in case of equality (request 1 has priority over request 2, etc.)
- Independent source and destination transfer size (byte, half word, word), emulating packing and unpacking. Source/destination addresses must be aligned on the data size.
- Support for circular buffer management
- 3 event flags (DMA Half Transfer, DMA Transfer complete and DMA Transfer Error) logically ORed together in a single interrupt request for each channel
- Memory-to-memory transfer
- Peripheral-to-memory and memory-to-peripheral, and peripheral-to-peripheral transfers
- Access to Flash, SRAM, APB and AHB peripherals as source and destination
- Programmable number of data to be transferred: up to 65536.

Table 7. DMA implementation

| DMAfeatures                |   DMA1 |   DMA2 |
|----------------------------|--------|--------|
| Number of regular channels |      7 |      7 |

<!-- image -->

## 3.14 Interrupts and events

## 3.14.1 Nested vectored interrupt controller (NVIC)

The devices embed a nested vectored interrupt controller able to manage 16 priority levels, and handle up to 67 maskable interrupt channels plus the 16 interrupt lines of the Cortex ® -M4.

The NVIC benefits are the following:

- Closely coupled NVIC gives low latency interrupt processing
- Interrupt entry vector table address passed directly to the core
- Allows early processing of interrupts
- Processing of late arriving higher priority interrupts
- Support for tail chaining
- Processor state automatically saved on interrupt entry, and restored on interrupt exit, with no instruction overhead

The NVIC hardware block provides flexible interrupt management features with minimal interrupt latency.

## 3.14.2 Extended interrupt/event controller (EXTI)

The extended interrupt/event controller consists of 37 edge detector lines used to generate interrupt/event requests and wake-up the system from Stop mode. Each external line can be independently configured to select the trigger event (rising edge, falling edge, both) and can be masked independently. A pending register maintains the status of the interrupt requests. The internal lines are connected to peripherals with wakeup from Stop mode capability. The EXTI can detect an external line with a pulse width shorter than the internal clock period. Up to 83 GPIOs can be connected to the 16 external interrupt lines.

<!-- image -->

54

## 3.15 Analog to digital converter (ADC)

The device embeds a successive approximation analog-to-digital converter with the following features:

- 12-bit native resolution, with built-in calibration
- 5.33 Msps maximum conversion rate with full resolution
- -Down to 18.75 ns sampling time
- -Increased conversion rate for lower resolution (up to 8.88 Msps for 6-bit resolution)
- Up to 16 external channels.
- 5 internal channels: internal reference voltage, temperature sensor, VBAT/3, DAC1\_OUT1 and DAC1\_OUT2.
- One external reference pin is available on some package, allowing the input voltage range to be independent from the power supply
- Single-ended and differential mode inputs
- Low-power design
- -Capable of low-current operation at low conversion rate (consumption decreases linearly with speed)
- -Dual clock domain architecture: ADC speed independent from CPU frequency
- Highly versatile digital interface
- -Single-shot or continuous/discontinuous sequencer-based scan mode: 2 groups of analog signals conversions can be programmed to differentiate background and high-priority real-time conversions
- -ADC supports multiple trigger inputs for synchronization with on-chip timers and external signals
- -Results stored into data register or in RAM with DMA controller support
- -Data pre-processing: left/right alignment and per channel offset compensation
- -Built-in oversampling unit for enhanced SNR
- -Channel-wise programmable sampling time
- -Three analog watchdog for automatic voltage monitoring, generating interrupts and trigger for selected timers
- -Hardware assistant to prepare the context of the injected channels to allow fast context switching

## 3.15.1 Temperature sensor

The temperature sensor (TS) generates a voltage V TS  that varies linearly with temperature.

The temperature sensor is internally connected to the ADC1\_IN17 input channel which is used to convert the sensor output voltage into a digital value.

The sensor provides good linearity but it has to be calibrated to obtain good overall accuracy of the temperature measurement. As the offset of the temperature sensor varies from chip to chip due to process variation, the uncalibrated internal temperature sensor is suitable for applications that detect temperature changes only.

To improve the accuracy of the temperature sensor measurement, each device is individually factory-calibrated by ST. The temperature sensor factory calibration data are stored by ST in the system memory area, accessible in read-only mode.

<!-- image -->

Table 8. Temperature sensor calibration values

| Calibration value name   | Description                                                                                   | Memory address            |
|--------------------------|-----------------------------------------------------------------------------------------------|---------------------------|
| TS_CAL1                  | TSADC raw data acquired at a temperature of 30 °C (± 5 °C), V DDA = V REF+ = 3.0 V (± 10 mV)  | 0x1FFF 75A8 - 0x1FFF 75A9 |
| TS_CAL2                  | TSADC raw data acquired at a temperature of 130 °C (± 5 °C), V DDA = V REF+ = 3.0 V (± 10 mV) | 0x1FFF 75CA - 0x1FFF 75CB |

## 3.15.2 Internal voltage reference (V REFINT )

The internal voltage reference (VREFINT) provides a stable (bandgap) voltage output for the ADC and Comparators. VREFINT is internally connected to the ADC1\_IN0 input channel. The precise voltage of VREFINT is individually measured for each part by ST during production test and stored in the system memory area. It is accessible in read-only mode.

Table 9. Internal voltage reference calibration values

| Calibration value name   | Description                                                                            | Memory address            |
|--------------------------|----------------------------------------------------------------------------------------|---------------------------|
| VREFINT                  | Raw data acquired at a temperature of 30 °C (± 5 °C), V DDA = V REF+ = 3.0 V (± 10 mV) | 0x1FFF 75AA - 0x1FFF 75AB |

## 3.15.3 V BAT battery voltage monitoring

This embedded hardware feature allows the application to measure the V BAT  battery voltage using the internal ADC channel ADC1\_IN18. As the V BAT  voltage may be higher than V DDA , and thus outside the ADC input range, the VBAT pin is internally connected to a bridge divider by 3. As a consequence, the converted digital value is one third the V BAT  voltage.

## 3.16 Digital to analog converter (DAC)

Two 12-bit buffered DAC channels can be used to convert digital signals into analog voltage signal outputs. The chosen design structure is composed of integrated resistor strings and an amplifier in inverting configuration.

<!-- image -->

54

This digital interface supports the following features:

- Up to two DAC output channels
- 8-bit or 12-bit output mode
- Buffer offset calibration (factory and user trimming)
- Left or right data alignment in 12-bit mode
- Synchronized update capability
- Noise-wave generation
- Triangular-wave generation
- Dual DAC channel independent or simultaneous conversions
- DMA capability for each channel
- External triggers for conversion
- Sample and hold low-power mode, with internal or external capacitor

The DAC channels are triggered through the timer update outputs that are also connected to different DMA channels.

## 3.17 Voltage reference buffer (VREFBUF)

The STM32L431xx devices embed an voltage reference buffer which can be used as voltage reference for ADCs, DAC and also as voltage reference for external components through the VREF+ pin.

The internal voltage reference buffer supports two voltages:

- 2.048 V
- 2.5 V

An external voltage reference can be provided through the VREF+ pin when the internal voltage reference buffer is off.

The VREF+ pin is double-bonded with VDDA on some packages. In these packages the internal voltage reference buffer is not available.

Figure 5. Voltage reference buffer

<!-- image -->

<!-- image -->

## 3.18 Comparators (COMP)

The STM32L431xx devices embed two rail-to-rail comparators with programmable reference voltage (internal or external), hysteresis and speed (low speed for low-power) and with selectable output polarity.

The reference voltage can be one of the following:

- External I/O
- DAC output channels
- Internal reference voltage or submultiple (1/4, 1/2, 3/4).

All comparators can wake up from Stop mode, generate interrupts and breaks for the timers and can be also combined into a window comparator.

## 3.19 Operational amplifier (OPAMP)

The STM32L431xx embeds one operational amplifier with external or internal follower routing and PGA capability.

The operational amplifier features:

- Low input bias current
- Low offset voltage
- Low-power mode
- Rail-to-rail input

## 3.20 Touch sensing controller (TSC)

The touch sensing controller provides a simple solution for adding capacitive sensing functionality to any application. Capacitive sensing technology is able to detect finger presence near an electrode which is protected from direct touch by a dielectric (glass, plastic, ...). The capacitive variation introduced by the finger (or any conductive object) is measured using a proven implementation based on a surface charge transfer acquisition principle.

The touch sensing controller is fully supported by the STMTouch touch sensing firmware library which is free to use and allows touch sensing functionality to be implemented reliably in the end application.

<!-- image -->

54

The main features of the touch sensing controller are the following:

- Proven and robust surface charge transfer acquisition principle
- Supports up to 21 capacitive sensing channels
- Up to 3 capacitive sensing channels can be acquired in parallel offering a very good response time
- Spread spectrum feature to improve system robustness in noisy environments
- Full hardware management of the charge transfer acquisition sequence
- Programmable charge transfer frequency
- Programmable sampling capacitor I/O pin
- Programmable channel I/O pin
- Programmable max count value to avoid long acquisition when a channel is faulty
- Dedicated end of acquisition and max count error flags with interrupt capability
- One sampling capacitor for up to 3 capacitive sensing channels to reduce the system components
- Compatible with proximity, touchkey, linear and rotary touch sensor implementation
- Designed to operate with STMTouch touch sensing firmware library

Note: The number of capacitive sensing channels is dependent on the size of the packages and subject to I/O availability.

## 3.21 Random number generator (RNG)

All devices embed an RNG that delivers 32-bit random numbers generated by an integrated analog circuit.

## 3.22 Timers and watchdogs

The STM32L431xx includes one advanced control timers, up to five general-purpose timers, two basic timers, two low-power timers, two watchdog timers and a SysTick timer. The table below compares the features of the advanced control, general purpose and basic timers.

Table 10. Timer feature comparison

| Timer type       | Timer   | Counter resolution   | Counter type      | Prescaler factor                | DMA request generation   |   Capture/ compare channels | Complementary outputs   |
|------------------|---------|----------------------|-------------------|---------------------------------|--------------------------|-----------------------------|-------------------------|
| Advanced control | TIM1    | 16-bit               | Up, down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | 3                       |
| General- purpose | TIM2    | 32-bit               | Up, down, Up/down | Any integer between 1 and 65536 | Yes                      |                           4 | No                      |
| General- purpose | TIM15   | 16-bit               | Up                | Any integer between 1 and 65536 | Yes                      |                           2 | 1                       |

<!-- image -->

<!-- image -->

Table 10. Timer feature comparison (continued)

| Timer type       | Timer      | Counter resolution   | Counter type   | Prescaler factor                | DMA request generation   |   Capture/ compare channels | Complementary outputs   |
|------------------|------------|----------------------|----------------|---------------------------------|--------------------------|-----------------------------|-------------------------|
| General- purpose | TIM16      | 16-bit               | Up             | Any integer between 1 and 65536 | Yes                      |                           1 | 1                       |
| Basic            | TIM6, TIM7 | 16-bit               | Up             | Any integer between 1 and 65536 | Yes                      |                           0 | No                      |

## 3.22.1 Advanced-control timer (TIM1)

The advanced-control timer can each be seen as a three-phase PWM multiplexed on 6 channels. They have complementary PWM outputs with programmable inserted deadtimes. They can also be seen as complete general-purpose timers. The 4 independent channels can be used for:

- Input capture
- Output compare
- PWM generation (edge or center-aligned modes) with full modulation capability (0100%)
- One-pulse mode output

In debug mode, the advanced-control timer counter can be frozen and the PWM outputs disabled to turn off any power switches driven by these outputs.

Many features are shared with those of the general-purpose TIMx timers (described in Section 3.22.2 ) using the same architecture, so the advanced-control timer can work together with the TIMx timers via the Timer Link feature for synchronization or event chaining.

54

## 3.22.2 General-purpose timers (TIM2, TIM15, TIM16)

There are up to three synchronizable general-purpose timers embedded in the STM32L431xx (see Table 10 for differences). Each general-purpose timer can be used to generate PWM outputs, or act as a simple time base.

- TIM2

It is a full-featured general-purpose timer:

TIM2 has a 32-bit auto-reload up/downcounter and 32-bit prescaler.

This timer features 4 independent channels for input capture/output compare, PWM or one-pulse mode output. It can work with the other general-purpose timers via the Timer Link feature for synchronization or event chaining.

The counter can be frozen in debug mode.

It has independent DMA request generation and support quadrature encoder.

- TIM15 and 16

They are general-purpose timers with mid-range features:

They have 16-bit auto-reload upcounters and 16-bit prescalers.

- -TIM15 has 2 channels and 1 complementary channel
- -TIM16 has 1 channel and 1 complementary channel

All channels can be used for input capture/output compare, PWM or one-pulse mode output.

The timers can work together via the Timer Link feature for synchronization or event chaining. The timers have independent DMA request generation.

The counters can be frozen in debug mode.

## 3.22.3 Basic timers (TIM6 and TIM7)

The basic timers are mainly used for DAC trigger generation. They can also be used as generic 16-bit timebases.

## 3.22.4 Low-power timer (LPTIM1 and LPTIM2)

The devices embed two low-power timers. These timers have an independent clock and are running in Stop mode if they are clocked by LSE, LSI or an external clock. They are able to wakeup the system from Stop mode.

LPTIM1 is active in Stop 0, Stop 1 and Stop 2 modes.

LPTIM2 is active in Stop 0 and Stop 1 mode.

<!-- image -->

<!-- image -->

This low-power timer supports the following features:

- 16-bit up counter with 16-bit autoreload register
- 16-bit compare register
- Configurable output: pulse, PWM
- Continuous/ one shot mode
- Selectable software/hardware input trigger
- Selectable clock source
- -Internal clock sources: LSE, LSI, HSI16 or APB clock
- -External clock source over LPTIM input (working even with no internal clock source running, used by pulse counter application).
- Programmable digital glitch filter
- Encoder mode (LPTIM1 only)

## 3.22.5 Infrared interface (IRTIM)

The STM32L431xx includes one infrared interface (IRTIM). It can be used with an infrared LED to perform remote control functions. It uses TIM15 and TIM16 output channels to generate output signal waveforms on IR\_OUT pin.

## 3.22.6 Independent watchdog (IWDG)

The independent watchdog is based on a 12-bit downcounter and 8-bit prescaler. It is clocked from an independent 32 kHz internal RC (LSI) and as it operates independently from the main clock, it can operate in Stop and Standby modes. It can be used either as a watchdog to reset the device when a problem occurs, or as a free running timer for application timeout management. It is hardware or software configurable through the option bytes. The counter can be frozen in debug mode.

## 3.22.7 System window watchdog (WWDG)

The window watchdog is based on a 7-bit downcounter that can be set as free running. It can be used as a watchdog to reset the device when a problem occurs. It is clocked from the main clock. It has an early warning interrupt capability and the counter can be frozen in debug mode.

## 3.22.8 SysTick timer

This timer is dedicated to real-time operating systems, but could also be used as a standard down counter. It features:

- A 24-bit down counter
- Autoreload capability
- Maskable system interrupt generation when the counter reaches 0.
- Programmable clock source

54

## 3.23 Real-time clock (RTC) and backup registers

The RTC is an independent BCD timer/counter. It supports the following features:

- Calendar with subsecond, seconds, minutes, hours (12 or 24 format), week day, date, month, year, in BCD (binary-coded decimal) format.
- Automatic correction for 28, 29 (leap year), 30, and 31 days of the month.
- Two programmable alarms.
- On-the-fly correction from 1 to 32767 RTC clock pulses. This can be used to synchronize it with a master clock.
- Reference clock detection: a more precise second source clock (50 or 60 Hz) can be used to enhance the calendar precision.
- Digital calibration circuit with 0.95 ppm resolution, to compensate for quartz crystal inaccuracy.
- Three anti-tamper detection pins with programmable filter.
- Timestamp feature which can be used to save the calendar content. This function can be triggered by an event on the timestamp pin, or by a tamper event, or by a switch to VBAT mode.
- 17-bit auto-reload wakeup timer (WUT) for periodic events with programmable resolution and period.

The RTC and the 32 backup registers are supplied through a switch that takes power either from the V DD  supply when present or from the VBAT pin.

The backup registers are 32-bit registers used to store 128 bytes of user application data when V DD  power is not present. They are not reset by a system or power reset, or when the device wakes up from Standby or Shutdown mode.

The RTC clock sources can be:

- A 32.768 kHz external crystal (LSE)
- An external resonator or oscillator (LSE)
- The internal low power RC oscillator (LSI, with typical frequency of 32 kHz)
- The high-speed external clock (HSE) divided by 32.

The RTC is functional in VBAT mode and in all low-power modes when it is clocked by the LSE. When clocked by the LSI, the RTC is not functional in VBAT mode, but is functional in all low-power modes except Shutdown mode.

All RTC events (Alarm, WakeUp Timer, Timestamp or Tamper) can generate an interrupt and wakeup the device from the low-power modes.

<!-- image -->

## 3.24 Inter-integrated circuit interface (I 2 C)

The device embeds three I2C. Refer to Table 11: I2C implementation for the features implementation.

The I 2 C bus interface handles communications between the microcontroller and the serial I 2 C bus. It controls all I 2 C bus-specific sequencing, protocol, arbitration and timing.

## The I2C peripheral supports:

- I 2 C-bus specification and user manual rev. 5 compatibility:
- -Slave and master modes, multimaster capability
- -Standard-mode (Sm), with a bitrate up to 100 kbit/s
- -Fast-mode (Fm), with a bitrate up to 400 kbit/s
- -Fast-mode Plus (Fm+), with a bitrate up to 1 Mbit/s and 20 mA output drive I/Os
- -7-bit and 10-bit addressing mode, multiple 7-bit slave addresses
- -Programmable setup and hold times
- -Optional clock stretching
- System Management Bus (SMBus) specification rev 2.0 compatibility:
- -Hardware PEC (Packet Error Checking) generation and verification with ACK control
- -Address resolution protocol (ARP) support
- -SMBus alert
- Power System Management Protocol (PMBus TM ) specification rev 1.1 compatibility
- Independent clock: a choice of independent clock sources allowing the I2C communication speed to be independent from the PCLK reprogramming. Refer to Figure 4: Clock tree .
- Wakeup from Stop mode on address match
- Programmable analog and digital noise filters
- 1-byte buffer with DMA capability

Table 11. I2C implementation

| I2C features (1)                                            | I2C1   | I2C2   | I2C3   |
|-------------------------------------------------------------|--------|--------|--------|
| Standard-mode (up to 100 kbit/s)                            | X      | X      | X      |
| Fast-mode (up to 400 kbit/s)                                | X      | X      | X      |
| Fast-mode Plus with 20mA output drive I/Os (up to 1 Mbit/s) | X      | X      | X      |
| Programmable analog and digital noise filters               | X      | X      | X      |
| SMBus/PMBus hardware support                                | X      | X      | X      |
| Independent clock                                           | X      | X      | X      |
| Wakeup from Stop 0 / Stop 1 mode on address match           | X      | X      | X      |
| Wakeup from Stop 2 mode on address match                    | -      | -      | X      |

1. X: supported

<!-- image -->

54

## 3.25 Universal synchronous/asynchronous receiver transmitter (USART)

The STM32L431xx devices have three embedded universal synchronous receiver transmitters (USART1, USART2 and USART3).

These interfaces provide asynchronous communication, IrDA SIR ENDEC support, multiprocessor communication mode, single-wire half-duplex communication mode and have LIN Master/Slave capability. They provide hardware management of the CTS and RTS signals, and RS485 Driver Enable. They are able to communicate at speeds of up to 10Mbit/s.

USART1, USART2 and USART3 also provide Smart Card mode (ISO 7816 compliant) and SPI-like communication capability.

All USART have a clock domain independent from the CPU clock, allowing the USARTx (x=1,2,3) to wake up the MCU from Stop mode using baudrates up to 204 Kbaud. The wake up events from Stop mode are programmable and can be:

- Start bit detection
- Any received data frame
- A specific programmed data frame

All USART interfaces can be served by the DMA controller.

Table 12. STM32L431xx USART/LPUART features

| USART modes/features (1)              | USART1          | USART2          | USART3          | LPUART1         |
|---------------------------------------|-----------------|-----------------|-----------------|-----------------|
| Hardware flow control for modem       | X               | X               | X               | X               |
| Continuous communication using DMA    | X               | X               | X               | X               |
| Multiprocessor communication          | X               | X               | X               | X               |
| Synchronous mode                      | X               | X               | X               | -               |
| Smartcard mode                        | X               | X               | X               | -               |
| Single-wire half-duplex communication | X               | X               | X               | X               |
| IrDA SIR ENDEC block                  | X               | X               | X               | -               |
| LIN mode                              | X               | X               | X               | -               |
| Dual clock domain                     | X               | X               | X               | X               |
| Wakeup from Stop 0 / Stop 1 modes     | X               | X               | X               | X               |
| Wakeup from Stop 2 mode               | -               | -               | -               | X               |
| Receiver timeout interrupt            | X               | X               | X               | -               |
| Modbus communication                  | X               | X               | X               | -               |
| Auto baud rate detection              | X (4 modes)     | X (4 modes)     | X (4 modes)     | -               |
| Driver Enable                         | X               | X               | X               | X               |
| LPUART/USART data length              | 7, 8 and 9 bits | 7, 8 and 9 bits | 7, 8 and 9 bits | 7, 8 and 9 bits |

1. X = supported.

<!-- image -->

## 3.26 Low-power universal asynchronous receiver transmitter (LPUART)

The device embeds one Low-Power UART. The LPUART supports asynchronous serial communication with minimum power consumption. It supports half duplex single wire communication and modem operations (CTS/RTS). It allows multiprocessor communication.

The LPUART has a clock domain independent from the CPU clock, and can wakeup the system from Stop mode using baudrates up to 220 Kbaud. The wake up events from Stop mode are programmable and can be:

- Start bit detection
- Any received data frame
- A specific programmed data frame

Only a 32.768 kHz clock (LSE) is needed to allow LPUART communication up to 9600 baud. Therefore, even in Stop mode, the LPUART can wait for an incoming frame while having an extremely low energy consumption. Higher speed clock can be used to reach higher baudrates.

LPUART interface can be served by the DMA controller.

<!-- image -->

54

## 3.27 Serial peripheral interface (SPI)

Three SPI interfaces allow communication up to 40 Mbits/s in master and up to 24 Mbits/s slave modes, in half-duplex, full-duplex and simplex modes. The 3-bit prescaler gives 8 master mode frequencies and the frame size is configurable from 4 bits to 16 bits. The SPI interfaces support NSS pulse mode, TI mode and Hardware CRC calculation.

All SPI interfaces can be served by the DMA controller.

## 3.28 Serial audio interfaces (SAI)

The device embeds 1 SAI. Refer to Table 13: SAI implementation for the features implementation. The SAI bus interface handles communications between the microcontroller and the serial audio protocol.

The SAI peripheral supports:

- Two independent audio sub-blocks which can be transmitters or receivers with their respective FIFO.
- 8-word integrated FIFOs for each audio sub-block.
- Synchronous or asynchronous mode between the audio sub-blocks.
- Master or slave configuration independent for both audio sub-blocks.
- Clock generator for each audio block to target independent audio frequency sampling when both audio sub-blocks are configured in master mode.
- Data size configurable: 8-, 10-, 16-, 20-, 24-, 32-bit.
- Peripheral with large configurability and flexibility allowing to target as example the following audio protocol: I2S, LSB or MSB-justified, PCM/DSP, TDM, AC'97 and SPDIF out.
- Up to 16 slots available with configurable size and with the possibility to select which ones are active in the audio frame.
- Number of bits by frame may be configurable.
- Frame synchronization active level configurable (offset, bit length, level).
- First active bit position in the slot is configurable.
- LSB first or MSB first for data transfer.
- Mute mode.
- Stereo/Mono audio frame capability.
- Communication clock strobing edge configurable (SCK).
- Error flags with associated interrupts if enabled respectively.
- -Overrun and underrun detection.
- -Anticipated frame synchronization signal detection in slave mode.
- -Late frame synchronization signal detection in slave mode.
- -Codec not ready for the AC'97 mode in reception.
- Interruption sources when enabled:
- -Errors.
- -FIFO requests.
- DMA interface with 2 dedicated channels to handle access to the dedicated integrated FIFO of each SAI audio sub-block.

<!-- image -->

Table 13. SAI implementation

| SAI features                                           | Support (1)   |
|--------------------------------------------------------|---------------|
| I2S, LSB or MSB-justified, PCM/DSP, TDM, AC'97         | X             |
| Mute mode                                              | X             |
| Stereo/Mono audio frame capability.                    | X             |
| 16 slots                                               | X             |
| Data size configurable: 8-, 10-, 16-, 20-, 24-, 32-bit | X             |
| FIFO Size                                              | X (8 Word)    |
| SPDIF                                                  | X             |

1. X: supported

## 3.29 Single wire protocol master interface (SWPMI)

The Single wire protocol master interface (SWPMI) is the master interface corresponding to the Contactless Frontend (CLF) defined in the ETSI TS 102 613 technical specification. The main features are:

- full-duplex communication mode
- automatic SWP bus state management (active, suspend, resume)
- configurable bitrate up to 2 Mbit/s
- automatic SOF, EOF and CRC handling

SWPMI can be served by the DMA controller.

## 3.30 Controller area network (CAN)

The CAN is compliant with specifications 2.0A and B (active) with a bit rate up to 1 Mbit/s. It can receive and transmit standard frames with 11-bit identifiers as well as extended frames with 29-bit identifiers. It has three transmit mailboxes, two receive FIFOs with 3 stages and 14 scalable filter banks.

<!-- image -->

54

The CAN peripheral supports:

- Supports CAN protocol version 2.0 A, B Active
- Bit rates up to 1 Mbit/s
- Transmission
- -Three transmit mailboxes
- -Configurable transmit priority
- Reception
- -Two receive FIFOs with three stages
- -14 Scalable filter banks
- -Identifier list feature
- -Configurable FIFO overrun
- Time-triggered communication option
- -Disable automatic retransmission mode
- -16-bit free running timer
- -Time Stamp sent in last two data bytes
- Management
- -Maskable interrupts
- -Software-efficient mailbox mapping at a unique address space

## 3.31 Secure digital input/output and MultiMediaCards Interface (SDMMC)

The card host interface (SDMMC) provides an interface between the APB peripheral bus and MultiMediaCards (MMCs), SD memory cards and SDIO cards.

The SDMMC features include the following:

- Full compliance with MultiMediaCard System Specification Version 4.2. Card support for three different databus modes: 1-bit (default), 4-bit and 8-bit
- Full compatibility with previous versions of MultiMediaCards (forward compatibility)
- Full compliance with SD Memory Card Specifications Version 2.0
- Full compliance with SD I/O Card Specification Version 2.0: card support for two different databus modes: 1-bit (default) and 4-bit
- Data transfer up to 48 MHz for the 8 bit mode
- Data write and read with DMA capability

## 3.32 Clock recovery system (CRS)

The STM32L431xx devices embed a special block which allows automatic trimming of the internal 48 MHz oscillator to guarantee its optimal accuracy over the whole device operational range. This automatic trimming is based on the external synchronization signal, which could be either derived from LSE oscillator, from an external signal on CRS\_SYNC pin or generated by user software. For faster lock-in during startup it is also possible to combine automatic trimming with manual trimming action.

<!-- image -->

## 3.33 Quad SPI memory interface (QUADSPI)

The Quad SPI is a specialized communication interface targeting single, dual or quad SPI flash memories. It can operate in any of the three following modes:

- Indirect mode: all the operations are performed using the QUADSPI registers
- Status polling mode: the external flash status register is periodically read and an interrupt can be generated in case of flag setting
- Memory-mapped mode: the external Flash is memory mapped and is seen by the system as if it were an internal memory

Both throughput and capacity can be increased two-fold using dual-flash mode, where two Quad SPI flash memories are accessed simultaneously.

The Quad SPI interface supports:

- Three functional modes: indirect, status-polling, and memory-mapped
- Dual-flash mode, where 8 bits can be sent/received simultaneously by accessing two flash memories in parallel.
- SDR and DDR support
- Fully programmable opcode for both indirect and memory mapped mode
- Fully programmable frame format for both indirect and memory mapped mode
- Each of the 5 following phases can be configured independently (enable, length, single/dual/quad communication)
- -Instruction phase
- -Address phase
- -Alternate bytes phase
- -Dummy cycles phase
- -Data phase
- Integrated FIFO for reception and transmission
- 8, 16, and 32-bit data accesses are allowed
- DMA channel for indirect mode operations
- Programmable masking for external flash flag management
- Timeout management
- Interrupt generation on FIFO threshold, timeout, status match, operation complete, and access error

<!-- image -->

54

## 3.34 Development support

## 3.34.1 Serial wire JTAG debug port (SWJ-DP)

The Arm ®  SWJ-DP interface is embedded, and is a combined JTAG and serial wire debug port that enables either a serial wire debug or a JTAG probe to be connected to the target.

Debug is performed using 2 pins only instead of 5 required by the JTAG (JTAG pins could be re-use as GPIO with alternate function): the JTAG TMS and TCK pins are shared with SWDIO and SWCLK, respectively, and a specific sequence on the TMS pin is used to switch between JTAG-DP and SW-DP.

## 3.34.2 Embedded Trace Macrocell™

The Arm ®  Embedded Trace Macrocell™ provides a greater visibility of the instruction and data flow inside the CPU core by streaming compressed data at a very high rate from the STM32L431xx through a small number of ETM pins to an external hardware trace port analyzer (TPA) device. Real-time instruction and data flow activity be recorded and then formatted for display on the host computer that runs the debugger software. TPA hardware is commercially available from common development tool vendors.

The Embedded Trace Macrocell™ operates with third party debugger software tools.

<!-- image -->

## 4 Pinouts and pin description

Figure 6. STM32L431Vx LQFP100 pinout (1)

<!-- image -->

<!-- image -->

83

## Figure 7. STM32L431Vx UFBGA100 ballout (1)

<!-- image -->

1. The above figure shows the package top view.
1. The above figure shows the package top view.

Figure 8. STM32L431Rx LQFP64 pinout (1)

<!-- image -->

<!-- image -->

<!-- image -->

## Figure 9. STM32L431Rx UFBGA64 ballout (1)

<!-- image -->

|    | 1               | 2    | 3   | 4         | 5    | 6    | 7    | 8    |
|----|-----------------|------|-----|-----------|------|------|------|------|
| A  | PC14- OSC32_IN  | PC13 | PB9 | PB4       | PB3  | PA15 | PA14 | PA13 |
| B  | PC15- OSC32_OUT | VBAT | PB8 | PH3/BOOT0 | PD2  | PC11 | PC10 | PA12 |
| C  | PH0-OSC_IN      | VSS  | PB7 | PB5       | PC12 | PA10 | PA9  | PA11 |
| D  | PH1- OSC_OUT    | VDD  | PB6 | VSS       | VSS  | VSS  | PA8  | PC9  |
| E  | NRST            | PC1  | PC0 | VDD       | VDD  | VDD  | PC7  | PC8  |
| F  | VSSA/VREF-      | PC2  | PA2 | PA5       | PB0  | PC6  | PB15 | PB14 |
| G  | PC3             | PA0  | PA3 | PA6       | PB1  | PB2  | PB10 | PB13 |
| H  | VDDA/VREF+      | PA1  | PA4 | PA7       | PC4  | PC5  | PB11 | PB12 |

1. The above figure shows the package top view.

## Figure 10. STM32L431Rx WLCSP64 pinout (1)

<!-- image -->

|    | 1    | 2    | 3    | 4    | 5         | 6    | 7               | 8              |
|----|------|------|------|------|-----------|------|-----------------|----------------|
| A  | VDD  | PA15 | PC12 | PD2  | PB3       | PB7  | VSS             | VDD            |
| B  | VSS  | PA14 | PC11 | PB4  | PB6       | PB9  | VBAT            | PC13           |
| C  | PA12 | PA13 | PC10 | PB5  | PH3/BOOT0 | PB8  | PC15- OSC32_OUT | PC14- OSC32_IN |
| D  | PA9  | PA10 | PA11 | PC4  | PC0       | NRST | PH1- OSC_OUT    | PH0-OSC_IN     |
| E  | PC7  | PC9  | PA8  | PC5  | PA4       | PC3  | PC2             | PC1            |
| F  | PC6  | PB15 | PC8  | PB0  | PA5       | PA2  | PA0             | VSSA/VREF-     |
| G  | PB14 | PB13 | PB12 | PB2  | PA6       | PA3  | PA1             | VDDA/VREF+     |
| H  | VDD  | VSS  | PB11 | PB10 | PB1       | PA7  | VDD             | VSS            |

1. The above figure shows the package top view.

## Figure 11. STM32L431Cx WLCSP49 pinout (1)

<!-- image -->

1. The above figure shows the package top view.

83

Figure 12. STM32L431Cx LQFP48 pinout (1)

<!-- image -->

1. The above figure shows the package top view.
1. The above figure shows the package top view.

Figure 13. STM32L431Cx UFQFPN48 pinout (1)

<!-- image -->

<!-- image -->

Figure 14. STM32L431Kx UFQFPN32 pinout (1)

<!-- image -->

1. The above figure shows the package top view.
1. The related I/O structures in Table 15 are: FT\_f, FT\_fa.
2. The related I/O structures in Table 15 are: FT\_a, FT\_fa, TT\_a.

Table 14. Legend/abbreviations used in the pinout table

| Name                                                             | Abbreviation Definition Unless otherwise specified in reset is the same as the actual pin   | Pin name brackets below the pin name, the pin function during and after name                    |
|------------------------------------------------------------------|---------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| Supply pin                                                       | Input                                                                                       | Input                                                                                           |
| I                                                                | I                                                                                           |                                                                                                 |
|                                                                  | Input                                                                                       |                                                                                                 |
|                                                                  | FT 5 V                                                                                      | tolerant I/O                                                                                    |
|                                                                  | TT                                                                                          | 3.6 V tolerant I/O                                                                              |
|                                                                  | RST                                                                                         | Bidirectional reset pin with embedded weak pull-up resistor                                     |
|                                                                  | I/O structure                                                                               | Option for TT or FT I/Os                                                                        |
|                                                                  | _a (2) I/O, with Analog switch function supplied by V DDA Notes                             | Unless otherwise specified by a note, all I/Os are set as analog inputs during and after reset. |
|                                                                  | Pin functions                                                                               | Alternate functions                                                                             |
| Functions selected through GPIOx_AFR registers                   | Additional functions                                                                        | Additional functions                                                                            |
| Functions directly selected/enabled through peripheral registers |                                                                                             |                                                                                                 |
| Functions directly selected/enabled through peripheral registers |                                                                                             |                                                                                                 |

<!-- image -->

83

Table 15. STM32L431xx pin definitions

| Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin name                |          |               | Pin functions   | Pin functions                              | Pin functions                     |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|-------------------------|----------|---------------|-----------------|--------------------------------------------|-----------------------------------|
| UFQFPN32     | LQFP48       | UFQFPN48     | WLCSP49      | WLCSP64      | LQFP64       | UFBGA64      | LQFP100      | UFBGA100     | (function after reset)  | Pin type | I/O structure | Notes           | Alternate functions                        | Additional functions              |
| -            | -            | -            | -            | -            | -            | -            | 1            | B2           | PE2                     | I/O      | FT            | -               | TRACECK, TSC_G7_IO1, SAI1_MCLK_A, EVENTOUT | -                                 |
| -            | -            | -            | -            | -            | -            | -            | 2            | A1           | PE3                     | I/O      | FT            | -               | TRACED0, TSC_G7_IO2, SAI1_SD_B, EVENTOUT   | -                                 |
| -            | -            | -            | -            | -            | -            | -            | 3            | B1           | PE4                     | I/O      | FT            | -               | TRACED1, TSC_G7_IO3, SAI1_FS_A, EVENTOUT   | -                                 |
| -            | -            | -            | -            | -            | -            | -            | 4            | C2           | PE5                     | I/O      | FT            | -               | TRACED2, TSC_G7_IO4, SAI1_SCK_A, EVENTOUT  | -                                 |
| -            | -            | -            | -            | -            | -            | -            | 5            | D2           | PE6                     | I/O      | FT            | -               | TRACED3, SAI1_SD_A, EVENTOUT               | RTC_TAMP3, WKUP3                  |
| -            | 1            | 1            | B6           | B7           | 1            | B2           | 6            | E2           | VBAT                    | S        | -             | -               | -                                          | -                                 |
| -            | 2            | 2            | B7           | B8           | 2            | A2           | 7            | C1           | PC13                    | I/O      | FT            | (1) (2)         | EVENTOUT                                   | RTC_TAMP1, RTC_TS, RTC_OUT, WKUP2 |
| 2            | 3            | 3            | C7           | C8           | 3            | A1           | 8            | D1           | PC14- OSC32_I N (PC14)  | I/O      | FT            | (1) (2)         | EVENTOUT                                   | OSC32_IN                          |
| 3            | 4            | 4            | C6           | C7           | 4            | B1           | 9            | E1           | PC15- OSC32_ OUT (PC15) | I/O      | FT            | (1) (2)         | EVENTOUT                                   | OSC32_OUT                         |
| -            | -            | -            | -            | -            | -            | -            | 10           | F2           | VSS                     | S        | -             | -               | -                                          | -                                 |
| -            | -            | -            | -            | -            | -            | -            | 11           | G2           | VDD                     | S        | -             | -               | -                                          | -                                 |
| -            | 5            | 5            | D7           | D8           | 5            | C1           | 12           | F1           | PH0- OSC_ IN (PH0)      | I/O      | FT            | -               | EVENTOUT                                   | OSC_IN                            |
| -            | 6            | 6            | D6           | D7           | 6            | D1           | 13           | G1           | PH1- OSC_ OUT (PH1)     | I/O      | FT            | -               | EVENTOUT                                   | OSC_OUT                           |
| 4            | 7            | 7            | D5           | D6           | 7            | E1           | 14           | H2           | NRST                    | I/O      | RST           | -               | -                                          | -                                 |

<!-- image -->

Table 15. STM32L431xx pin definitions (continued)

| Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number                      | Pin name   | Pin name      | Pin name   | Pin functions                                                      | Pin functions                                              |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|---------------------------------|------------|---------------|------------|--------------------------------------------------------------------|------------------------------------------------------------|
| UFQFPN32     | LQFP48       | UFQFPN48     | WLCSP49      | WLCSP64      | LQFP64       | UFBGA64      | LQFP100      | (function after reset) UFBGA100 | Pin type   | I/O structure | Notes      | Alternate functions                                                | Additional functions                                       |
| -            | -            | -            | -            | D5           | 8            | E3           | 15 H1        | PC0                             | I/O        | FT_fa         | -          | LPTIM1_IN1, I2C3_SCL, LPUART1_RX, LPTIM2_IN1, EVENTOUT             | ADC1_IN1                                                   |
| -            | -            | -            | -            | E8           | 9            | E2           | 16 J2        | PC1                             | I/O        | FT_fa         | -          | LPTIM1_OUT, I2C3_SDA, LPUART1_TX, EVENTOUT                         | ADC1_IN2                                                   |
| -            | -            | -            | -            | E7           | 10           | F2           | 17 J3        | PC2                             | I/O        | FT_a          | -          | LPTIM1_IN2, SPI2_MISO, EVENTOUT                                    | ADC1_IN3                                                   |
| -            | -            | -            | E6           | E6           | 11           | G1           | 18 K2        | PC3                             | I/O        | FT_a          | -          | LPTIM1_ETR, SPI2_MOSI,SAI1_SD_A, LPTIM2_ETR, EVENTOUT              | ADC1_IN4                                                   |
| -            | -            | -            | -            | -            | -            | -            | 19 J1        | VSSA                            | S          | -             | -          | -                                                                  | -                                                          |
| -            | -            | -            | -            | -            | -            | -            | 20 K1        | VREF-                           | S          | -             | -          | -                                                                  | -                                                          |
| -            | 8            | 8            | E7           | F8           | 12           | F1           | - -          | VSSA/ VREF-                     | S          | -             | -          | -                                                                  | -                                                          |
| -            | -            | -            | -            | -            | -            | -            | 21 L1        | VREF+                           | S          | -             | -          | -                                                                  | VREFBUF_ OUT                                               |
| -            | -            | -            | -            | -            | -            | -            | 22 M1        | VDDA                            | S          | -             | -          | -                                                                  | -                                                          |
| 5            | 9            | 9            | F7           | G8           | 13           | H1           | - -          | VDDA/ VREF+                     | S          | -             | -          | -                                                                  | -                                                          |
| -            | 10           | 10           | F6           | F7           | 14           | G2           | 23 L2        | PA0                             | I/O        | FT_a          | -          | TIM2_CH1, USART2_CTS, COMP1_OUT, SAI1_EXTCLK, TIM2_ETR, EVENTOUT   | OPAMP1_ VINP, COMP1_INM, ADC1_IN5, RTC_TAMP2, WKUP1        |
| 6            | -            | -            | -            | -            | -            | -            | - -          | PA0/ CK_IN                      | I/O        | FT_a          | -          | TIM2_CH1, USART2_CTS, COMP1_OUT, SAI1_EXTCLK, TIM2_ETR, EVENTOUT   | OPAMP1_ VINP, COMP1_INM, ADC1_IN5, RTC_TAMP2, WKUP1, CK_IN |
| 7            | 11           | 11           | G7           | G7           | 15           | H2           | 24 M2        | PA1                             | I/O        | FT_a          | -          | TIM2_CH2, I2C1_SMBA, SPI1_SCK, USART2_RTS_DE, TIM15_CH1N, EVENTOUT | OPAMP1_ VINM, COMP1_INP, ADC1_IN6                          |

<!-- image -->

83

Table 15. STM32L431xx pin definitions (continued)

| Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin name               |          |               | Pin   | Pin                                                                                                             | Pin                                        |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|------------------------|----------|---------------|-------|-----------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| UFQFPN32     | LQFP48       | UFQFPN48     | WLCSP49      | WLCSP64      | LQFP64       | UFBGA64      | LQFP100      | UFBGA100     | (function after reset) | Pin type | I/O structure | Notes | Alternate functions                                                                                             | Additional functions                       |
| 8            | 12           | 12           | E5           | F6           | 16           | F3           | 25           | K3           | PA2                    | I/O      | FT_a          | -     | TIM2_CH3,USART2_TX, LPUART1_TX, QUADSPI_BK1_NCS, COMP2_OUT, TIM15_CH1, EVENTOUT                                 | COMP2_INM, ADC1_IN7, WKUP4, LSCO           |
| 9            | 13           | 13           | E4           | G6           | 17           | G3           | 26           | L3           | PA3                    | I/O      | TT_a          | -     | TIM2_CH4,USART2_RX, LPUART1_RX, QUADSPI_CLK, SAI1_MCLK_A, TIM15_CH2, EVENTOUT                                   | OPAMP1_ VOUT, COMP2_INP, ADC1_IN8          |
| -            | -            | -            | -            | H8           | 18           | C2           | 27           | E3           | VSS                    | S        | -             | -     | -                                                                                                               | -                                          |
| -            | -            | -            | -            | H7           | 19           | D2           | 28           | H3           | VDD                    | S        | -             | -     | -                                                                                                               | -                                          |
| 10           | 14           | 14           | G6           | E5           | 20           | H3           | 29           | M3           | PA4                    | I/O      | TT_a          | -     | SPI1_NSS, SPI3_NSS, USART2_CK, SAI1_FS_B, LPTIM2_OUT, EVENTOUT                                                  | COMP1_INM, COMP2_INM, ADC1_IN9, DAC1_OUT1  |
| 11           | 15           | 15           | F5           | F5           | 21           | F4           | 30           | K4           | PA5                    | I/O      | TT_a          | -     | TIM2_CH1, TIM2_ETR, SPI1_SCK, LPTIM2_ETR, EVENTOUT                                                              | COMP1_INM, COMP2_INM, ADC1_IN10, DAC1_OUT2 |
| 12           | 16           | 16           | F4           | G5           | 22           | G4           | 31           | L4           | PA6                    | I/O      | FT_a          | -     | TIM1_BKIN, SPI1_MISO, COMP1_OUT, USART3_CTS, LPUART1_CTS, QUADSPI_BK1_IO3, TIM1_BKIN_COMP2, TIM16_CH1, EVENTOUT | ADC1_IN11                                  |
| 13           | 17           | 17           | F3           | H6           | 23           | H4           | 32           | M4           | PA7                    | I/O      | FT_fa         | -     | TIM1_CH1N, I2C3_SCL, SPI1_MOSI, QUADSPI_BK1_IO2, COMP2_OUT, EVENTOUT                                            | ADC1_IN12                                  |
| -            | -            | -            | -            | D4           | 24           | H5           | 33           | K5           | PC4                    | I/O      | FT_a          | -     | USART3_TX, EVENTOUT                                                                                             | COMP1_INM, ADC1_IN13                       |
| -            | -            | -            | -            | E4           | 25           | H6           | 34           | L5           | PC5                    | I/O      | FT_a          | -     | USART3_RX, EVENTOUT                                                                                             | COMP1_INP, ADC1_IN14, WKUP5                |

<!-- image -->

Table 15. STM32L431xx pin definitions (continued)

| Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin name               | Pin name   | Pin name      | Pin   | Pin                                                                               | Pin                  |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|------------------------|------------|---------------|-------|-----------------------------------------------------------------------------------|----------------------|
| UFQFPN32     | LQFP48       | UFQFPN48     | WLCSP49      | WLCSP64      | LQFP64       | UFBGA64      | LQFP100      | UFBGA100     | (function after reset) | Pin type   | I/O structure | Notes | Alternate functions                                                               | Additional functions |
| 14           | 18           | 18           | G5           | F4           | 26           | F5           | 35           | M5           | PB0                    | I/O        | FT_a          | -     | TIM1_CH2N, SPI1_NSS, USART3_CK, QUADSPI_BK1_IO1, COMP1_OUT, SAI1_EXTCLK, EVENTOUT | ADC1_IN15            |
| 15           | 19           | 19           | G4           | H5           | 27           | G5           | 36           | M6           | PB1                    | I/O        | FT_a          | -     | TIM1_CH3N, USART3_RTS_DE, LPUART1_RTS_DE, QUADSPI_BK1_IO0, LPTIM2_IN1, EVENTOUT   | COMP1_INM, ADC1_IN16 |
| -            | 20           | 20           | G3           | G4           | 28           | G6           | 37           | L6           | PB2                    | I/O        | FT_a          | -     | RTC_OUT,LPTIM1_OUT, I2C3_SMBA, EVENTOUT                                           | COMP1_INP            |
| -            | -            | -            | -            | -            | -            | -            | 38           | M7           | PE7                    | I/O        | FT            | -     | TIM1_ETR, SAI1_SD_B, EVENTOUT                                                     | -                    |
| -            | -            | -            | -            | -            | -            | -            | 39           | L7           | PE8                    | I/O        | FT            | -     | TIM1_CH1N, SAI1_SCK_B, EVENTOUT                                                   | -                    |
| -            | -            | -            | -            | -            | -            | -            | 40           | M8           | PE9                    | I/O        | FT            | -     | TIM1_CH1, SAI1_FS_B, EVENTOUT                                                     | -                    |
| -            | -            | -            | -            | -            | -            | -            | 41           | L8           | PE10                   | I/O        | FT            | -     | TIM1_CH2N, TSC_G5_IO1, QUADSPI_CLK, SAI1_MCLK_B, EVENTOUT                         | -                    |
| -            | -            | -            | -            | -            | -            | -            | 42           | M9           | PE11                   | I/O        | FT            | -     | TIM1_CH2, TSC_G5_IO2, QUADSPI_BK1_NCS, EVENTOUT                                   | -                    |
| -            | -            | -            | -            | -            | -            | -            | 43           | L9           | PE12                   | I/O        | FT            | -     | TIM1_CH3N, SPI1_NSS, TSC_G5_IO3, QUADSPI_BK1_IO0, EVENTOUT                        | -                    |
| -            | -            | -            | -            | -            | -            | -            | 44           | M10          | PE13                   | I/O        | FT            | -     | TIM1_CH3, SPI1_SCK, TSC_G5_IO4, QUADSPI_BK1_IO1, EVENTOUT                         | -                    |
| -            | -            | -            | -            | -            | -            | -            | 45           | M11          | PE14                   | I/O        | FT            | -     | TIM1_CH4,TIM1_BKIN2, TIM1_BKIN2_COMP2, SPI1_MISO, QUADSPI_BK1_IO2, EVENTOUT       | -                    |

<!-- image -->

83

Table 15. STM32L431xx pin definitions (continued)

| Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin name               |          |               | Pin   | Pin                                                                                                                                | Pin                  |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|------------------------|----------|---------------|-------|------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| UFQFPN32     | LQFP48       | UFQFPN48     | WLCSP49      | WLCSP64      | LQFP64       | UFBGA64      | LQFP100      | UFBGA100     | (function after reset) | Pin type | I/O structure | Notes | Alternate functions                                                                                                                | Additional functions |
| -            | -            | -            | -            | -            | -            | -            | 46           | M12          | PE15                   | I/O      | FT            | -     | TIM1_BKIN, TIM1_BKIN_COMP1, SPI1_MOSI, QUADSPI_BK1_IO3, EVENTOUT                                                                   | -                    |
| -            | 21           | 21           | E3           | H4           | 29           | G7           | 47           | L10          | PB10                   | I/O      | FT_f          | -     | TIM2_CH3, I2C2_SCL, SPI2_SCK,USART3_TX, LPUART1_RX, TSC_SYNC, QUADSPI_CLK, COMP1_OUT, SAI1_SCK_A, EVENTOUT                         | -                    |
| -            | 22           | 22           | F2           | H3           | 30           | H7           | 48           | L11          | PB11                   | I/O      | FT_f          | -     | TIM2_CH4, I2C2_SDA, USART3_RX, LPUART1_TX, QUADSPI_BK1_NCS, COMP2_OUT, EVENTOUT                                                    | -                    |
| 16           | 23           | 23           | G2           | H2           | 31           | D6           | 49           | F12          | VSS                    | S        | -             | -     | -                                                                                                                                  | -                    |
| 17           | 24           | 24           | G1           | H1           | 32           | E6           | 50           | G12          | VDD                    | S        | -             | -     | -                                                                                                                                  | -                    |
| -            | 25           | 25           | F1           | G3           | 33           | H8           | 51           | L12          | PB12                   | I/O      | FT            | -     | TIM1_BKIN, TIM1_BKIN_COMP2, I2C2_SMBA, SPI2_NSS, USART3_CK, LPUART1_RTS_DE, TSC_G1_IO1, SWPMI1_IO, SAI1_FS_A, TIM15_BKIN, EVENTOUT | -                    |
| -            | 26           | 26           | E2           | G2           | 34           | G8           | 52           | K12          | PB13                   | I/O      | FT_f          | -     | TIM1_CH1N, I2C2_SCL, SPI2_SCK, USART3_CTS, LPUART1_CTS, TSC_G1_IO2, SWPMI1_TX, SAI1_SCK_A, TIM15_CH1N, EVENTOUT                    | -                    |

<!-- image -->

Table 15. STM32L431xx pin definitions (continued)

| Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin name               |          |               |       | Pin functions                                                                                          | Pin functions        |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|------------------------|----------|---------------|-------|--------------------------------------------------------------------------------------------------------|----------------------|
| UFQFPN32     | LQFP48       | UFQFPN48     | WLCSP49      | WLCSP64      | LQFP64       | UFBGA64      | LQFP100      | UFBGA100     | (function after reset) | Pin type | I/O structure | Notes | Alternate functions                                                                                    | Additional functions |
| -            | 27           | 27           | E1           | G1           | 35           | F8           | 53           | K11          | PB14                   | I/O      | FT_f          | -     | TIM1_CH2N, I2C2_SDA, SPI2_MISO, USART3_RTS_DE, TSC_G1_IO3, SWPMI1_RX, SAI1_MCLK_A, TIM15_CH1, EVENTOUT | -                    |
| -            | 28           | 28           | D3           | F2           | 36           | F7           | 54           | K10          | PB15                   | I/O      | FT            | -     | RTC_REFIN, TIM1_CH3N, SPI2_MOSI, TSC_G1_IO4, SWPMI1_SUSPEND, SAI1_SD_A, TIM15_CH2, EVENTOUT            | -                    |
| -            | -            | -            | -            | -            | -            | -            | 55           | K9           | PD8                    | I/O      | FT            | -     | USART3_TX, EVENTOUT                                                                                    | -                    |
| -            | -            | -            | -            | -            | -            | -            | 56           | K8           | PD9                    | I/O      | FT            | -     | USART3_RX, EVENTOUT                                                                                    | -                    |
| -            | -            | -            | -            | -            | -            | -            | 57           | J12          | PD10                   | I/O      | FT            | -     | USART3_CK, TSC_G6_IO1, EVENTOUT                                                                        | -                    |
| -            | -            | -            | -            | -            | -            | -            | 58           | J11          | PD11                   | I/O      | FT            | -     | USART3_CTS, TSC_G6_IO2, LPTIM2_ETR, EVENTOUT                                                           | -                    |
| -            | -            | -            | -            | -            | -            | -            | 59           | J10          | PD12                   | I/O      | FT            | -     | USART3_RTS_DE, TSC_G6_IO3, LPTIM2_IN1, EVENTOUT                                                        | -                    |
| -            | -            | -            | -            | -            | -            | -            | 60           | H12          | PD13                   | I/O      | FT            | -     | TSC_G6_IO4, LPTIM2_OUT, EVENTOUT                                                                       | -                    |
| -            | -            | -            | -            | -            | -            | -            | 61           | H11          | PD14                   | I/O      | FT            | -     | EVENTOUT                                                                                               | -                    |
| -            | -            | -            | -            | -            | -            | -            | 62           | H10          | PD15                   | I/O      | FT            | -     | EVENTOUT                                                                                               | -                    |
| -            | -            | -            | -            | F1           | 37           | F6           | 63           | E12          | PC6                    | I/O      | FT            | -     | TSC_G4_IO1, SDMMC1_D6, EVENTOUT                                                                        | -                    |
| -            | -            | -            | -            | E1           | 38           | E7           | 64           | E11          | PC7                    | I/O      | FT            | -     | TSC_G4_IO2, SDMMC1_D7, EVENTOUT                                                                        | -                    |

<!-- image -->

83

Table 15. STM32L431xx pin definitions (continued)

| Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   |                                 |          |               | Pin functions   | Pin functions                                                                              | Pin functions        |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|---------------------------------|----------|---------------|-----------------|--------------------------------------------------------------------------------------------|----------------------|
| UFQFPN32     | LQFP48       | UFQFPN48     | WLCSP49      | WLCSP64      | LQFP64       | UFBGA64      | LQFP100      | UFBGA100     | Pin name (function after reset) | Pin type | I/O structure | Notes           | Alternate functions                                                                        | Additional functions |
| -            | -            | -            | -            | F3           | 39           | E8           | 65           | E10          | PC8                             | I/O      | FT            | -               | TSC_G4_IO3, SDMMC1_D0, EVENTOUT                                                            | -                    |
| -            | -            | -            | -            | E2           | 40           | D8           | 66           | D12          | PC9                             | I/O      | FT            | -               | TSC_G4_IO4, SDMMC1_D1, EVENTOUT                                                            | -                    |
| 18           | 29           | 29           | D1           | E3           | 41           | D7           | 67           | D11          | PA8                             | I/O      | FT            | -               | MCO, TIM1_CH1, USART1_CK, SWPMI1_IO, SAI1_SCK_A, LPTIM2_OUT, EVENTOUT                      | -                    |
| 19           | 30           | 30           | D2           | D1           | 42           | C7           | 68           | D10          | PA9                             | I/O      | FT_f          | -               | TIM1_CH2, I2C1_SCL, USART1_TX, SAI1_FS_A, TIM15_BKIN, EVENTOUT                             | -                    |
| 20           | 31           | 31           | C2           | D2           | 43           | C6           | 69           | C12          | PA10                            | I/O      | FT_f          | -               | TIM1_CH3, I2C1_SDA, USART1_RX, SAI1_SD_A, EVENTOUT                                         | -                    |
| 21           | 32           | 32           | C1           | D3           | 44           | C8           | 70           | B12          | PA11                            | I/O      | FT            | -               | TIM1_CH4,TIM1_BKIN2, SPI1_MISO, COMP1_OUT, USART1_CTS, CAN1_RX, TIM1_BKIN2_COMP1, EVENTOUT | -                    |
| 22           | 33           | 33           | C3           | C1           | 45           | B8           | 71           | A12          | PA12                            | I/O      | FT            | -               | TIM1_ETR, SPI1_MOSI, USART1_RTS_DE, CAN1_TX, EVENTOUT                                      | -                    |
| 23           | 34           | 34           | B2           | C2           | 46           | A8           | 72           | A11          | PA13 (JTMS- SWDIO)              | I/O      | FT            | (3)             | JTMS-SWDIO, IR_OUT, SWPMI1_TX, SAI1_SD_B, EVENTOUT                                         | -                    |
| -            | 35           | 35           | B1           | B1           | 47           | D5           | -            | -            | VSS                             | S        | -             | -               | -                                                                                          | -                    |
| -            | 36           | 36           | A1           | A1           | 48           | E5           | 73           | C11          | VDD                             | S        | -             | -               | -                                                                                          | -                    |
| -            | -            | -            | -            | -            | -            | -            | 74           | F11          | VSS                             | S        | -             | -               | -                                                                                          | -                    |
| -            | -            | -            | -            | -            | -            | -            | 75           | G11          | VDD                             | S        | -             | -               | -                                                                                          | -                    |
| 24           | 37           | 37           | A2           | B2           | 49           | A7           | 76           | A10          | PA14 (JTCK- SWCLK)              | I/O      | FT            | (3)             | JTCK-SWCLK, LPTIM1_OUT, I2C1_SMBA, SWPMI1_RX, SAI1_FS_B, EVENTOUT                          | -                    |

<!-- image -->

Table 15. STM32L431xx pin definitions (continued)

| Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin name               | Pin name   | Pin name      | Pin functions   | Pin functions                                                                                               | Pin functions        |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|------------------------|------------|---------------|-----------------|-------------------------------------------------------------------------------------------------------------|----------------------|
| UFQFPN32     | LQFP48       | UFQFPN48     | WLCSP49      | WLCSP64      | LQFP64       | UFBGA64      | LQFP100      | UFBGA100     | (function after reset) | Pin type   | I/O structure | Notes           | Alternate functions                                                                                         | Additional functions |
| 25           | 38           | 38           | B3           | A2           | 50           | A6           | 77           | A9           | PA15 (JTDI)            | I/O        | FT            | (3)             | JTDI, TIM2_CH1, TIM2_ETR,USART2_RX, SPI1_NSS, SPI3_NSS, USART3_RTS_DE, TSC_G3_IO1, SWPMI1_SUSPEND, EVENTOUT | -                    |
| -            | -            | -            | -            | C3           | 51           | B7           | 78           | B11          | PC10                   | I/O        | FT            | -               | SPI3_SCK,USART3_TX, TSC_G3_IO2, SDMMC1_D2, EVENTOUT                                                         | -                    |
| -            | -            | -            | -            | B3           | 52           | B6           | 79           | C10          | PC11                   | I/O        | FT            | -               | SPI3_MISO, USART3_RX, TSC_G3_IO3, SDMMC1_D3, EVENTOUT                                                       | -                    |
| -            | -            | -            | -            | A3           | 53           | C5           | 80           | B10          | PC12                   | I/O        | FT            | -               | SPI3_MOSI, USART3_CK, TSC_G3_IO4, SDMMC1_CK, EVENTOUT                                                       | -                    |
| -            | -            | -            | -            | -            | -            | -            | 81           | C9           | PD0                    | I/O        | FT            | -               | SPI2_NSS, CAN1_RX, EVENTOUT                                                                                 | -                    |
| -            | -            | -            | -            | -            | -            | -            | 82           | B9           | PD1                    | I/O        | FT            | -               | SPI2_SCK, CAN1_TX, EVENTOUT                                                                                 | -                    |
| -            | -            | -            | -            | A4           | 54           | B5           | 83           | C8           | PD2                    | I/O        | FT            | -               | USART3_RTS_DE, TSC_SYNC, SDMMC1_CMD, EVENTOUT                                                               | -                    |
| -            | -            | -            | -            | -            | -            | -            | 84           | B8           | PD3                    | I/O        | FT            | -               | SPI2_MISO, USART2_CTS, QUADSPI_BK2_NCS, EVENTOUT                                                            | -                    |
| -            | -            | -            | -            | -            | -            | -            | 85           | B7           | PD4                    | I/O        | FT            | -               | SPI2_MOSI, USART2_RTS_DE, QUADSPI_BK2_IO0, EVENTOUT                                                         | -                    |
| -            | -            | -            | -            | -            | -            | -            | 86           | A6           | PD5                    | I/O        | FT            | -               | USART2_TX, QUADSPI_BK2_IO1, EVENTOUT                                                                        | -                    |
| -            | -            | -            | -            | -            | -            | -            | 87           | B6           | PD6                    | I/O        | FT            | -               | USART2_RX, QUADSPI_BK2_IO2, SAI1_SD_A, EVENTOUT                                                             | -                    |

<!-- image -->

83

Table 15. STM32L431xx pin definitions (continued)

| Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number            |                                          |               |       | Pin functions                                                                                                 | Pin functions        |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|-----------------------|------------------------------------------|---------------|-------|---------------------------------------------------------------------------------------------------------------|----------------------|
| UFQFPN32     | LQFP48       | UFQFPN48     | WLCSP49      | WLCSP64      | LQFP64       | UFBGA64      | LQFP100      | UFBGA100              | Pin name (function after reset) Pin type | I/O structure | Notes | Alternate functions                                                                                           | Additional functions |
| -            | -            | -            | -            | - -          |              | -            | 88 A5        | PD7                   | I/O                                      | FT            | -     | USART2_CK, QUADSPI_BK2_IO3, EVENTOUT                                                                          | -                    |
| 26           | 39           | 39           | A3           | A5 55        |              | A5           | 89 A8        | PB3 (JTDO- TRACE SWO) | I/O                                      | FT_a          | (3)   | JTDO-TRACESWO, TIM2_CH2, SPI1_SCK, SPI3_SCK, USART1_RTS_DE, SAI1_SCK_B, EVENTOUT                              | COMP2_INM            |
| 27           | 40           | 40           | A4           | B4 56        |              | A4           | 90 A7        | PB4 (NJTRST)          | I/O                                      | FT_fa         | (3)   | NJTRST, I2C3_SDA, SPI1_MISO,SPI3_MISO, USART1_CTS, TSC_G2_IO1, SAI1_MCLK_B, EVENTOUT                          | COMP2_INP            |
| 28           | 41           | 41           | B4           | C4           | 57           | C4           | 91 C5        | PB5                   | I/O                                      | FT            | -     | LPTIM1_IN1, I2C1_SMBA, SPI1_MOSI,SPI3_MOSI, USART1_CK, TSC_G2_IO2, COMP2_OUT, SAI1_SD_B, TIM16_BKIN, EVENTOUT | -                    |
| 29           | 42           | 42           | C4           | B5           | 58           | D3           | 92           | B5 PB6                | I/O                                      | FT_fa         | -     | LPTIM1_ETR,I2C1_SCL, USART1_TX, TSC_G2_IO3, SAI1_FS_B, TIM16_CH1N, EVENTOUT                                   | COMP2_INP            |
| 30           | 43           | 43           | D4           | A6           | 59           | C3           | 93 B4        | PB7                   | I/O                                      | FT_fa         | -     | LPTIM1_IN2, I2C1_SDA, USART1_RX, TSC_G2_IO4, EVENTOUT                                                         | COMP2_INM, PVD_IN    |
| 31           | 44           | 44           | A5           | C5           | 60           | B4           | 94           | A4 PH3/ BOOT0         | I/O                                      | FT            | -     | EVENTOUT                                                                                                      | BOOT0                |
| -            | 45           | 45           | B5           | C6           | 61           | B3           | 95           | A3 PB8                | I/O                                      | FT_f          | -     | I2C1_SCL, CAN1_RX, SDMMC1_D4, SAI1_MCLK_A, TIM16_CH1, EVENTOUT                                                | -                    |
| -            | 46           | 46           | C5           | B6           | 62           | A3           | 96 B3        | PB9                   | I/O                                      | FT_f          | -     | IR_OUT, I2C1_SDA, SPI2_NSS, CAN1_TX, SDMMC1_D5, SAI1_FS_A, EVENTOUT                                           | -                    |

<!-- image -->

Table 15. STM32L431xx pin definitions (continued)

| Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number   | Pin Number      | Pin Number   | Pin name               |          |               |       | Pin functions       | Pin functions        |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|-----------------|--------------|------------------------|----------|---------------|-------|---------------------|----------------------|
| UFQFPN32     | LQFP48       | UFQFPN48     | WLCSP49      | WLCSP64      | LQFP64       |              | UFBGA64 LQFP100 | UFBGA100     | (function after reset) | Pin type | I/O structure | Notes | Alternate functions | Additional functions |
| -            | -            | -            | -            | -            | -            | -            | 97              | C3           | PE0                    | I/O      | FT            | -     | TIM16_CH1, EVENTOUT | -                    |
| -            | -            | -            | -            | -            | -            | -            | 98              | A2           | PE1                    | I/O      | FT            | -     | EVENTOUT            | -                    |
| 32           | 47           | 47           | A6           | A7           | 63           | D4           | 99              | D3           | VSS                    | S        | -             | -     | -                   | -                    |
| 1            | 48           | 48           | A7           | A8           | 64           | E4           | 100             | C4           | VDD                    | S        | -             | -     | -                   | -                    |

1. PC13, PC14 and PC15 are supplied through the power switch. Since the switch only sinks a limited amount of current (3 mA), the use of GPIOs PC13 to PC15 in output mode is limited:

- These GPIOs must not be used as current sources (e.g. to drive an LED).

- The speed should not exceed 2 MHz with a maximum load of 30 pF

2. After a Backup domain power-up, PC13, PC14 and PC15 operate as GPIOs. Their function then depends on the content of the RTC registers which are not reset by the system reset. For details on how to manage these GPIOs, refer to the Backup domain and RTC register descriptions in the RM0394 reference manual.

3. After reset, these pins are configured as JTAG/SW debug alternate functions, and the internal pull-up on PA15, PA13, PB4 pins and the internal pull-down on PA14 pin are activated.

<!-- image -->

83

<!-- image -->

Table 16. Alternate function AF0 to AF7 (1)

|      | AF0        | AF1               | AF2        | AF3       | AF4            | AF5       | AF6       | AF7                    |
|------|------------|-------------------|------------|-----------|----------------|-----------|-----------|------------------------|
| Port | SYS_AF     | TIM1/TIM2/ LPTIM1 | TIM1/TIM2  | USART2    | I2C1/I2C2/I2C3 | SPI1/SPI2 | SPI3      | USART1/ USART2/ USART3 |
| PA0  | -          | TIM2_CH1          | -          | -         | -              | -         | -         | USART2_CTS             |
| PA1  | -          | TIM2_CH2          | -          | -         | I2C1_SMBA      | SPI1_SCK  | -         | USART2_RTS_ DE         |
| PA2  | -          | TIM2_CH3          | -          | -         | -              | -         | -         | USART2_TX              |
| PA3  | -          | TIM2_CH4          | -          | -         | -              | -         | -         | USART2_RX              |
| PA4  | -          | -                 | -          | -         | -              | SPI1_NSS  | SPI3_NSS  | USART2_CK              |
| PA5  | -          | TIM2_CH1          | TIM2_ETR   | -         | -              | SPI1_SCK  | -         | -                      |
| PA6  | -          | TIM1_BKIN         | -          | -         | -              | SPI1_MISO | COMP1_OUT | USART3_CTS             |
| PA7  | -          | TIM1_CH1N         | -          | -         | I2C3_SCL       | SPI1_MOSI | -         | -                      |
| PA8  | MCO        | TIM1_CH1          | -          | -         | -              | -         | -         | USART1_CK              |
| PA9  | -          | TIM1_CH2          | -          | -         | I2C1_SCL       | -         | -         | USART1_TX              |
| PA10 | -          | TIM1_CH3          | -          | -         | I2C1_SDA       | -         | -         | USART1_RX              |
| PA11 | -          | TIM1_CH4          | TIM1_BKIN2 | -         | -              | SPI1_MISO | COMP1_OUT | USART1_CTS             |
| PA12 | -          | TIM1_ETR          | -          | -         | -              | SPI1_MOSI | -         | USART1_RTS_ DE         |
| PA13 | JTMS-SWDIO | IR_OUT            | -          | -         | -              | -         | -         | -                      |
| PA14 | JTCK-SWCLK | LPTIM1_OUT        | -          | -         | I2C1_SMBA      | -         | -         | -                      |
| PA15 | JTDI       | TIM2_CH1          | TIM2_ETR   | USART2_RX | -              | SPI1_NSS  | SPI3_NSS  | USART3_RTS_ DE         |

<!-- image -->

## Table 16. Alternate function AF0 to AF7 (1)  (continued)

|      |      | AF0            | AF1               | AF2       | AF3              | AF4            | AF5       | AF6       | AF7                    |
|------|------|----------------|-------------------|-----------|------------------|----------------|-----------|-----------|------------------------|
| Port | Port | SYS_AF         | TIM1/TIM2/ LPTIM1 | TIM1/TIM2 | USART2           | I2C1/I2C2/I2C3 | SPI1/SPI2 | SPI3      | USART1/ USART2/ USART3 |
|      | PB0  | -              | TIM1_CH2N         | -         | -                | -              | SPI1_NSS  | -         | USART3_CK              |
|      | PB1  | -              | TIM1_CH3N         | -         | -                | -              | -         | -         | USART3_RTS_ DE         |
|      | PB2  | RTC_OUT        | LPTIM1_OUT        | -         | -                | I2C3_SMBA      | -         | -         | -                      |
|      | PB3  | JTDO- TRACESWO | TIM2_CH2          | -         | -                | -              | SPI1_SCK  | SPI3_SCK  | USART1_RTS_ DE         |
|      | PB4  | NJTRST         | -                 | -         | -                | I2C3_SDA       | SPI1_MISO | SPI3_MISO | USART1_CTS             |
|      | PB5  | -              | LPTIM1_IN1        | -         | -                | I2C1_SMBA      | SPI1_MOSI | SPI3_MOSI | USART1_CK              |
|      | PB6  | -              | LPTIM1_ETR        | -         | -                | I2C1_SCL       | -         | -         | USART1_TX              |
|      | PB7  | -              | LPTIM1_IN2        | -         | -                | I2C1_SDA       | -         | -         | USART1_RX              |
|      | PB8  | -              | -                 | -         | -                | I2C1_SCL       | -         | -         | -                      |
|      | PB9  | -              | IR_OUT            | -         | -                | I2C1_SDA       | SPI2_NSS  | -         | -                      |
|      | PB10 | -              | TIM2_CH3          | -         | -                | I2C2_SCL       | SPI2_SCK  | -         | USART3_TX              |
|      | PB11 | -              | TIM2_CH4          | -         | -                | I2C2_SDA       | -         | -         | USART3_RX              |
|      | PB12 | -              | TIM1_BKIN         | -         | TIM1_BKIN_ COMP2 | I2C2_SMBA      | SPI2_NSS  | -         | USART3_CK              |
|      | PB13 | -              | TIM1_CH1N         | -         | -                | I2C2_SCL       | SPI2_SCK  | -         | USART3_CTS             |
|      | PB14 | -              | TIM1_CH2N         | -         | -                | I2C2_SDA       | SPI2_MISO | -         | USART3_RTS_ DE         |
|      | PB15 | RTC_REFIN      | TIM1_CH3N         | -         | -                | -              | SPI2_MOSI | -         | -                      |

<!-- image -->

## Table 16. Alternate function AF0 to AF7 (1)  (continued)

|      | AF0    | AF1               | AF2       | AF3    | AF4            | AF5       | AF6       | AF7                    |
|------|--------|-------------------|-----------|--------|----------------|-----------|-----------|------------------------|
| Port | SYS_AF | TIM1/TIM2/ LPTIM1 | TIM1/TIM2 | USART2 | I2C1/I2C2/I2C3 | SPI1/SPI2 | SPI3      | USART1/ USART2/ USART3 |
| PC0  | -      | LPTIM1_IN1        | -         | -      | I2C3_SCL       | -         | -         | -                      |
| PC1  | -      | LPTIM1_OUT        | -         | -      | I2C3_SDA       | -         | -         | -                      |
| PC2  | -      | LPTIM1_IN2        | -         | -      | -              | SPI2_MISO | -         | -                      |
| PC3  | -      | LPTIM1_ETR        | -         | -      | -              | SPI2_MOSI | -         | -                      |
| PC4  | -      | -                 | -         | -      | -              | -         | -         | USART3_TX              |
| PC5  | -      | -                 | -         | -      | -              | -         | -         | USART3_RX              |
| PC6  | -      | -                 | -         | -      | -              | -         | -         | -                      |
| PC7  | -      | -                 | -         | -      | -              | -         | -         | -                      |
| PC8  | -      | -                 | -         | -      | -              | -         | -         | -                      |
| PC9  | -      | -                 | -         | -      | -              | -         | -         | -                      |
| PC10 | -      | -                 | -         | -      | -              | -         | SPI3_SCK  | USART3_TX              |
| PC11 | -      | -                 | -         | -      | -              | -         | SPI3_MISO | USART3_RX              |
| PC12 | -      | -                 | -         | -      | -              | -         | SPI3_MOSI | USART3_CK              |
| PC13 | -      | -                 | -         | -      | -              | -         | -         | -                      |
| PC14 | -      | -                 | -         | -      | -              | -         | -         | -                      |
| PC15 | -      | -                 | -         | -      | -              | -         | -         | -                      |

<!-- image -->

Table 16. Alternate function AF0 to AF7 (1)  (continued)

|        |      | AF0    | AF1               | AF2       | AF3    | AF4            | AF5       | AF6   | AF7                    |
|--------|------|--------|-------------------|-----------|--------|----------------|-----------|-------|------------------------|
| Port   | Port | SYS_AF | TIM1/TIM2/ LPTIM1 | TIM1/TIM2 | USART2 | I2C1/I2C2/I2C3 | SPI1/SPI2 | SPI3  | USART1/ USART2/ USART3 |
|        | PD0  | -      | -                 | -         | -      | -              | SPI2_NSS  | -     | -                      |
|        | PD1  | -      | -                 | -         | -      | -              | SPI2_SCK  | -     | -                      |
|        | PD2  | -      | -                 | -         | -      | -              | -         | -     | USART3_RTS_ DE         |
|        | PD3  | -      | -                 | -         | -      | -              | SPI2_MISO | -     | USART2_CTS             |
|        | PD4  | -      | -                 | -         | -      | -              | SPI2_MOSI | -     | USART2_RTS_ DE         |
|        | PD5  | -      | -                 | -         | -      | -              | -         | -     | USART2_TX              |
|        | PD6  | -      | -                 | -         | -      | -              | -         | -     | USART2_RX              |
| Port D | PD7  | -      | -                 | -         | -      | -              | -         | -     | USART2_CK              |
|        | PD8  | -      | -                 | -         | -      | -              | -         | -     | USART3_TX              |
|        | PD9  | -      | -                 | -         | -      | -              | -         | -     | USART3_RX              |
|        | PD10 | -      | -                 | -         | -      | -              | -         | -     | USART3_CK              |
|        | PD11 | -      | -                 | -         | -      | -              | -         | -     | USART3_CTS             |
|        | PD12 | -      | -                 | -         | -      | -              | -         | -     | USART3_RTS_ DE         |
|        | PD13 | -      | -                 | -         | -      | -              | -         | -     | -                      |
|        | PD14 | -      | -                 | -         | -      | -              | -         | -     | -                      |
|        | PD15 | -      | -                 | -         | -      | -              | -         | -     | -                      |
| Port E | PE0  | -      | -                 | -         | -      | -              | -         | -     | -                      |

<!-- image -->

Table 16. Alternate function AF0 to AF7 (1)  (continued)

|      | AF0     | AF1               | AF2        | AF3               | AF4            | AF5       | AF6   | AF7                    |
|------|---------|-------------------|------------|-------------------|----------------|-----------|-------|------------------------|
| Port | SYS_AF  | TIM1/TIM2/ LPTIM1 | TIM1/TIM2  | USART2            | I2C1/I2C2/I2C3 | SPI1/SPI2 | SPI3  | USART1/ USART2/ USART3 |
| PE1  | -       | -                 | -          | -                 | -              | -         | -     | -                      |
| PE2  | TRACECK | -                 | -          | -                 | -              | -         | -     | -                      |
| PE3  | TRACED0 | -                 | -          | -                 | -              | -         | -     | -                      |
| PE4  | TRACED1 | -                 | -          | -                 | -              | -         | -     | -                      |
| PE5  | TRACED2 | -                 | -          | -                 | -              | -         | -     | -                      |
| PE6  | TRACED3 | -                 | -          | -                 | -              | -         | -     | -                      |
| PE7  | -       | TIM1_ETR          | -          | -                 | -              | -         | -     | -                      |
| PE8  | -       | TIM1_CH1N         | -          | -                 | -              | -         | -     | -                      |
| PE9  | -       | TIM1_CH1          | -          | -                 | -              | -         | -     | -                      |
| PE10 | -       | TIM1_CH2N         | -          | -                 | -              | -         | -     | -                      |
| PE11 | -       | TIM1_CH2          | -          | -                 | -              | -         | -     | -                      |
| PE12 | -       | TIM1_CH3N         | -          | -                 | -              | SPI1_NSS  | -     | -                      |
| PE13 | -       | TIM1_CH3          | -          | -                 | -              | SPI1_SCK  | -     | -                      |
| PE14 | -       | TIM1_CH4          | TIM1_BKIN2 | TIM1_BKIN2_ COMP2 | -              | SPI1_MISO | -     | -                      |
| PE15 | -       | TIM1_BKIN         | -          | TIM1_BKIN_ COMP1  | -              | SPI1_MOSI | -     | -                      |
| PH0  | -       | -                 | -          | -                 | -              | -         | -     | -                      |
| PH1  | -       | -                 | -          | -                 | -              | -         | -     | -                      |
| PH3  | -       | -                 | -          | -                 | -              | -         | -     | -                      |

1. Please refer to Table 17 for AF8 to AF15.

<!-- image -->

Table 17. Alternate function AF8 to AF15 (1)

|      |      | AF8         | AF9        | AF10             | AF11   | AF12                         | AF13        | AF14                     | AF15     |
|------|------|-------------|------------|------------------|--------|------------------------------|-------------|--------------------------|----------|
| Port | Port | LPUART1     | CAN1/TSC   | QUADSPI          |        | SDMMC1/ COMP1/ COMP2/ SWPMI1 | SAI1        | TIM2/TIM15/ TIM16/LPTIM2 | EVENTOUT |
|      | PA0  | -           | -          | -                | -      | COMP1_OUT                    | SAI1_EXTCLK | TIM2_ETR                 | EVENTOUT |
|      | PA1  | -           | -          | -                |        | -                            | -           | TIM15_CH1N               | EVENTOUT |
|      | PA2  | LPUART1_TX  | -          | QUADSPI_ BK1_NCS |        | COMP2_OUT                    | -           | TIM15_CH1                | EVENTOUT |
|      | PA3  | LPUART1_RX  | -          | QUADSPI_CLK      |        | -                            | SAI1_MCLK_A | TIM15_CH2                | EVENTOUT |
|      | PA4  | -           | -          | -                | -      | -                            | SAI1_FS_B   | LPTIM2_OUT               | EVENTOUT |
|      | PA5  | -           | -          | -                | -      | -                            | -           | LPTIM2_ETR               | EVENTOUT |
|      | PA6  | LPUART1_CTS | -          | QUADSPI_ BK1_IO3 |        | TIM1_BKIN_ COMP2             | -           | TIM16_CH1                | EVENTOUT |
|      | PA7  | -           | -          | QUADSPI_ BK1_IO2 |        | COMP2_OUT                    | -           | -                        | EVENTOUT |
|      | PA8  | -           | -          | -                |        | SWPMI1_IO                    | SAI1_SCK_A  | LPTIM2_OUT               | EVENTOUT |
|      | PA9  | -           | -          | -                |        | -                            | SAI1_FS_A   | TIM15_BKIN               | EVENTOUT |
|      | PA10 | -           | -          |                  |        | -                            | SAI1_SD_A   | -                        | EVENTOUT |
|      | PA11 | -           | CAN1_RX    |                  | -      | TIM1_BKIN2_ COMP1            | -           | -                        | EVENTOUT |
|      | PA12 | -           | CAN1_TX    |                  | -      | -                            | -           | -                        | EVENTOUT |
|      | PA13 | -           | -          |                  | -      | SWPMI1_TX                    | SAI1_SD_B   | -                        | EVENTOUT |
|      | PA14 | -           | -          | -                | -      | SWPMI1_RX                    | SAI1_FS_B   | -                        | EVENTOUT |
|      | PA15 | -           | TSC_G3_IO1 | -                |        | SWPMI1_ SUSPEND              | -           | -                        | EVENTOUT |

<!-- image -->

Table 17. Alternate function AF8 to AF15 (1)  (continued)

|      |      | AF8             | AF9        | AF10             | AF11   | AF12                         | AF13        | AF14                     | AF15     |
|------|------|-----------------|------------|------------------|--------|------------------------------|-------------|--------------------------|----------|
| Port | Port | LPUART1         | CAN1/TSC   | QUADSPI          |        | SDMMC1/ COMP1/ COMP2/ SWPMI1 | SAI1        | TIM2/TIM15/ TIM16/LPTIM2 | EVENTOUT |
|      | PB0  | -               | -          | QUADSPI_ BK1_IO1 |        | COMP1_OUT                    | SAI1_EXTCLK | -                        | EVENTOUT |
|      | PB1  | LPUART1_RTS _DE | -          | QUADSPI_ BK1_IO0 |        | -                            | -           | LPTIM2_IN1               | EVENTOUT |
|      | PB2  | -               | -          | -                |        | -                            | -           | -                        | EVENTOUT |
|      | PB3  | -               | -          | -                |        | -                            | SAI1_SCK_B  | -                        | EVENTOUT |
|      | PB4  | -               | TSC_G2_IO1 | -                |        | -                            | SAI1_MCLK_B | -                        | EVENTOUT |
|      | PB5  | -               | TSC_G2_IO2 | -                |        | COMP2_OUT                    | SAI1_SD_B   | TIM16_BKIN               | EVENTOUT |
|      | PB6  | -               | TSC_G2_IO3 | -                | -      | -                            | SAI1_FS_B   | TIM16_CH1N               | EVENTOUT |
|      | PB7  | -               | TSC_G2_IO4 | -                |        | -                            | -           | -                        | EVENTOUT |
|      | PB8  | -               | CAN1_RX    | -                |        | SDMMC1_D4                    | SAI1_MCLK_A | TIM16_CH1                | EVENTOUT |
|      | PB9  | -               | CAN1_TX    | -                |        | SDMMC1_D5                    | SAI1_FS_A   | -                        | EVENTOUT |
|      | PB10 | LPUART1_RX      | TSC_SYNC   | QUADSPI_CLK      |        | COMP1_OUT                    | SAI1_SCK_A  | -                        | EVENTOUT |
|      | PB11 | LPUART1_TX      | -          | QUADSPI_ BK1_NCS |        | COMP2_OUT                    | -           | -                        | EVENTOUT |
|      | PB12 | LPUART1_RTS _DE | TSC_G1_IO1 | -                |        | SWPMI1_IO                    | SAI1_FS_A   | TIM15_BKIN               | EVENTOUT |
|      | PB13 | LPUART1_CTS     | TSC_G1_IO2 | -                |        | SWPMI1_TX                    | SAI1_SCK_A  | TIM15_CH1N               | EVENTOUT |
|      | PB14 | -               | TSC_G1_IO3 | -                |        | SWPMI1_RX                    | SAI1_MCLK_A | TIM15_CH1                | EVENTOUT |
|      | PB15 | -               | TSC_G1_IO4 | -                |        | SWPMI1_ SUSPEND              | SAI1_SD_A   | TIM15_CH2                | EVENTOUT |

<!-- image -->

Table 17. Alternate function AF8 to AF15 (1)  (continued)

|      |      | AF8        | AF9        | AF10    | AF11   | AF12                         | AF13      | AF14                     | AF15     |
|------|------|------------|------------|---------|--------|------------------------------|-----------|--------------------------|----------|
| Port | Port | LPUART1    | CAN1/TSC   | QUADSPI |        | SDMMC1/ COMP1/ COMP2/ SWPMI1 | SAI1      | TIM2/TIM15/ TIM16/LPTIM2 | EVENTOUT |
|      | PC0  | LPUART1_RX | -          | -       |        | -                            | -         | LPTIM2_IN1               | EVENTOUT |
|      | PC1  | LPUART1_TX | -          | -       |        | -                            | -         | -                        | EVENTOUT |
|      | PC2  | -          | -          | -       |        | -                            | -         | -                        | EVENTOUT |
|      | PC3  | -          | -          | -       |        | -                            | SAI1_SD_A | LPTIM2_ETR               | EVENTOUT |
|      | PC4  | -          | -          | -       |        | -                            | -         | -                        | EVENTOUT |
|      | PC5  | -          | -          | -       |        | -                            | -         | -                        | EVENTOUT |
|      | PC6  | -          | TSC_G4_IO1 | -       |        | SDMMC1_D6                    | -         | -                        | EVENTOUT |
|      | PC7  | -          | TSC_G4_IO2 | -       |        | SDMMC1_D7                    | -         | -                        | EVENTOUT |
|      | PC8  | -          | TSC_G4_IO3 | -       |        | SDMMC1_D0                    | -         | -                        | EVENTOUT |
|      | PC9  | -          | TSC_G4_IO4 |         |        | SDMMC1_D1                    | -         | -                        | EVENTOUT |
|      | PC10 | -          | TSC_G3_IO2 | -       |        | SDMMC1_D2                    | -         | -                        | EVENTOUT |
|      | PC11 | -          | TSC_G3_IO3 | -       |        | SDMMC1_D3                    | -         | -                        | EVENTOUT |
|      | PC12 | -          | TSC_G3_IO4 | -       |        | SDMMC1_CK                    | -         | -                        | EVENTOUT |
|      | PC13 | -          | -          | -       | -      | -                            | -         | -                        | EVENTOUT |
|      | PC14 | -          | -          | -       | -      | -                            | -         | -                        | EVENTOUT |
|      | PC15 | -          | -          | -       | -      | -                            | -         | -                        | EVENTOUT |
|      | PD0  | -          | CAN1_RX    | -       | -      | -                            | -         | -                        | EVENTOUT |
|      | PD1  | -          | CAN1_TX    | -       | -      | -                            | -         | -                        | EVENTOUT |
|      | PD2  | -          | TSC_SYNC   | -       |        | SDMMC1_ CMD                  | -         | -                        | EVENTOUT |

<!-- image -->

Table 17. Alternate function AF8 to AF15 (1)  (continued)

|      |      | AF8     | AF9        | AF10             | AF11   | AF12                         | AF13        | AF14                     | AF15     |
|------|------|---------|------------|------------------|--------|------------------------------|-------------|--------------------------|----------|
| Port | Port | LPUART1 | CAN1/TSC   | QUADSPI          |        | SDMMC1/ COMP1/ COMP2/ SWPMI1 | SAI1        | TIM2/TIM15/ TIM16/LPTIM2 | EVENTOUT |
|      | PD3  | -       | -          | QUADSPI_BK2 _NCS | -      | -                            | -           | -                        | EVENTOUT |
|      | PD4  | -       | -          | QUADSPI_BK2 _IO0 | -      | -                            | -           | -                        | EVENTOUT |
|      | PD5  | -       | -          | QUADSPI_BK2 _IO1 | -      | -                            | -           | -                        | EVENTOUT |
|      | PD6  | -       | -          | QUADSPI_BK2 _IO2 | -      | -                            | SAI1_SD_A   | -                        | EVENTOUT |
|      | PD7  | -       | -          | QUADSPI_BK2 _IO3 | -      | -                            | -           | -                        | EVENTOUT |
|      | PD8  | -       | -          | -                |        | -                            | -           | -                        | EVENTOUT |
|      | PD9  | -       | -          | -                |        | -                            | -           | -                        | EVENTOUT |
|      | PD10 | -       | TSC_G6_IO1 | -                |        | -                            | -           | -                        | EVENTOUT |
|      | PD11 | -       | TSC_G6_IO2 | -                |        | -                            | -           | LPTIM2_ETR               | EVENTOUT |
|      | PD12 | -       | TSC_G6_IO3 | -                |        | -                            | -           | LPTIM2_IN1               | EVENTOUT |
|      | PD13 | -       | TSC_G6_IO4 | -                |        | -                            | -           | LPTIM2_OUT               | EVENTOUT |
|      | PD14 | -       | -          | -                |        | -                            | -           | -                        | EVENTOUT |
|      | PD15 | -       | -          | -                |        | -                            | -           | -                        | EVENTOUT |
|      | PE0  | -       | -          | -                |        | -                            | -           | TIM16_CH1                | EVENTOUT |
|      | PE1  | -       | -          | -                |        | -                            | -           | -                        | EVENTOUT |
|      | PE2  | -       | TSC_G7_IO1 | -                |        | -                            | SAI1_MCLK_A | -                        | EVENTOUT |
|      | PE3  | -       | TSC_G7_IO2 | -                |        | -                            | SAI1_SD_B   | -                        | EVENTOUT |
|      | PE4  | -       | TSC_G7_IO3 | -                | -      | -                            | SAI1_FS_A   | -                        | EVENTOUT |

<!-- image -->

Table 17. Alternate function AF8 to AF15 (1)  (continued)

|      |      | AF8     | AF9        | AF10             | AF11   | AF12                         | AF13        | AF14                     | AF15     |
|------|------|---------|------------|------------------|--------|------------------------------|-------------|--------------------------|----------|
| Port | Port | LPUART1 | CAN1/TSC   | QUADSPI          |        | SDMMC1/ COMP1/ COMP2/ SWPMI1 | SAI1        | TIM2/TIM15/ TIM16/LPTIM2 | EVENTOUT |
|      | PE5  | -       | TSC_G7_IO4 | -                | -      | -                            | SAI1_SCK_A  | -                        | EVENTOUT |
|      | PE6  | -       | -          | -                | -      | -                            | SAI1_SD_A   | -                        | EVENTOUT |
|      | PE7  | -       | -          | -                | -      | -                            | SAI1_SD_B   | -                        | EVENTOUT |
|      | PE8  | -       | -          | -                | -      | -                            | SAI1_SCK_B  | -                        | EVENTOUT |
|      | PE9  | -       | -          | -                | -      | -                            | SAI1_FS_B   | -                        | EVENTOUT |
|      | PE10 | -       | TSC_G5_IO1 | QUADSPI_CLK      | -      | -                            | SAI1_MCLK_B | -                        | EVENTOUT |
|      | PE11 | -       | TSC_G5_IO2 | QUADSPI_BK1 _NCS | -      | -                            | -           | -                        | EVENTOUT |
|      | PE12 | -       | TSC_G5_IO3 | QUADSPI_BK1 _IO0 | -      | -                            | -           | -                        | EVENTOUT |
|      | PE13 | -       | TSC_G5_IO4 | QUADSPI_BK1 _IO1 | -      | -                            | -           | -                        | EVENTOUT |
|      | PE14 | -       | -          | QUADSPI_BK1 _IO2 | -      | -                            | -           | -                        | EVENTOUT |
|      | PE15 | -       | -          | QUADSPI_BK1 _IO3 | -      | -                            | -           | -                        | EVENTOUT |
|      | PH0  | -       | -          | -                | -      | -                            | -           | -                        | EVENTOUT |
|      | PH1  | -       | -          | -                | -      | -                            | -           | -                        | EVENTOUT |
|      | PH3  | -       | -          | -                | -      | -                            | -           | -                        | EVENTOUT |

1. Please refer to Table 16 for AF0 to AF7.

## 5 Memory mapping

Figure 15. STM32L431xx memory map

<!-- image -->

<!-- image -->

<!-- image -->

Table 18. STM32L431xx memory map and peripheral register boundary addresses (1)

| Bus   | Boundary address          | Size(bytes)   | Peripheral      |
|-------|---------------------------|---------------|-----------------|
| AHB2  | 0x5006 0800 - 0x5006 0BFF | 1 KB          | RNG             |
| AHB2  | 0x5004 0400 - 0x5006 07FF | 158 KB        | Reserved        |
| AHB2  | 0x5004 0000 - 0x5004 03FF | 1 KB          | ADC             |
| AHB2  | 0x5000 0000 - 0x5003 FFFF | 16 KB         | Reserved        |
| AHB2  | 0x4800 2000 - 0x4FFF FFFF | ~127 MB       | Reserved        |
| AHB2  | 0x4800 1C00 - 0x4800 1FFF | 1 KB          | GPIOH           |
| AHB2  | 0x4800 1400 - 0x4800 1BFF | 2 KB          | Reserved        |
| AHB2  | 0x4800 1000 - 0x4800 13FF | 1 KB          | GPIOE           |
| AHB2  | 0x4800 0C00 - 0x4800 0FFF | 1 KB          | GPIOD           |
| AHB2  | 0x4800 0800 - 0x4800 0BFF | 1 KB          | GPIOC           |
| AHB2  | 0x4800 0400 - 0x4800 07FF | 1 KB          | GPIOB           |
| AHB2  | 0x4800 0000 - 0x4800 03FF | 1 KB          | GPIOA           |
| -     | 0x4002 4400 - 0x47FF FFFF | ~127 MB       | Reserved        |
| -     | 0x4002 4000 - 0x4002 43FF | 1 KB          | TSC             |
| -     | 0x4002 3400 - 0x4002 3FFF | 1 KB          | Reserved        |
| -     | 0x4002 3000 - 0x4002 33FF | 1 KB          | CRC             |
| -     | 0x4002 2400 - 0x4002 2FFF | 3 KB          | Reserved        |
| AHB1  | 0x4002 2000 - 0x4002 23FF | 1 KB          | FLASH registers |
| -     | 0x4002 1400 - 0x4002 1FFF | 3 KB          | Reserved        |
| -     | 0x4002 1000 - 0x4002 13FF | 1 KB          | RCC             |
| -     | 0x4002 0800 - 0x4002 0FFF | 2 KB          | Reserved        |
| -     | 0x4002 0400 - 0x4002 07FF | 1 KB          | DMA2            |
| -     | 0x4002 0000 - 0x4002 03FF | 1 KB          | DMA1            |
| APB2  | 0x4001 5800 - 0x4001 FFFF | 42 KB         | Reserved        |
| APB2  | 0x4001 5400 - 0x4000 57FF | 1 KB          | SAI1            |
| APB2  | 0x4001 4800 - 0x4000 53FF | 3 KB          | Reserved        |
| APB2  | 0x4001 4400 - 0x4001 47FF | 1 KB          | TIM16           |
| APB2  | 0x4001 4000 - 0x4001 43FF | 1 KB          | TIM15           |
| APB2  | 0x4001 3C00 - 0x4001 3FFF | 1 KB          | Reserved        |
| APB2  | 0x4001 3800 - 0x4001 3BFF | 1 KB          | USART1          |
| APB2  | 0x4001 3400 - 0x4001 37FF | 1 KB          | Reserved        |

83

Table 18. STM32L431xx memory map and peripheral register boundary addresses (1) (continued)

| Bus   | Boundary address          | Size(bytes)   | Peripheral   |
|-------|---------------------------|---------------|--------------|
| APB2  | 0x4001 3000 - 0x4001 33FF | 1 KB          | SPI1         |
| APB2  | 0x4001 2C00 - 0x4001 2FFF | 1 KB          | TIM1         |
| APB2  | 0x4001 2800 - 0x4001 2BFF | 1 KB          | SDMMC1       |
| APB2  | 0x4001 2000 - 0x4001 27FF | 2 KB          | Reserved     |
| APB2  | 0x4001 1C00 - 0x4001 1FFF | 1 KB          | FIREWALL     |
| APB2  | 0x4001 0800- 0x4001 1BFF  | 5 KB          | Reserved     |
| APB2  | 0x4001 0400 - 0x4001 07FF | 1 KB          | EXTI         |
| APB2  | 0x4001 0200 - 0x4001 03FF | 1 KB          | COMP         |
| APB2  | 0x4001 0030 - 0x4001 01FF | 1 KB          | VREFBUF      |
| APB2  | 0x4001 0000 - 0x4001 002F | 1 KB          | SYSCFG       |
| APB1  | 0x4000 9800 - 0x4000 FFFF | 26 KB         | Reserved     |
|       | 0x4000 9400 - 0x4000 97FF | 1 KB          | LPTIM2       |
|       | 0x4000 8C00 - 0x4000 93FF | 2 KB          | Reserved     |
|       | 0x4000 8800 - 0x4000 8BFF | 1 KB          | SWPMI1       |
|       | 0x4000 8400 - 0x4000 87FF | 1 KB          | Reserved     |
|       | 0x4000 8000 - 0x4000 83FF | 1 KB          | LPUART1      |
|       | 0x4000 7C00 - 0x4000 7FFF | 1 KB          | LPTIM1       |
|       | 0x4000 7800 - 0x4000 7BFF | 1 KB          | OPAMP        |
|       | 0x4000 7400 - 0x4000 77FF | 1 KB          | DAC1         |
|       | 0x4000 7000 - 0x4000 73FF | 1 KB          | PWR          |
|       | 0x4000 6800 - 0x4000 6FFF | 2 KB          | Reserved     |
|       | 0x4000 6400 - 0x4000 67FF | 1 KB          | CAN1         |
|       | 0x4000 6000 - 0x4000 63FF | 1 KB          | CRS          |
|       | 0x4000 5C00- 0x4000 5FFF  | 1 KB          | I2C3         |
|       | 0x4000 5800 - 0x4000 5BFF | 1 KB          | I2C2         |
|       | 0x4000 5400 - 0x4000 57FF | 1 KB          | I2C1         |
|       | 0x4000 4C00 - 0x4000 53FF | 2 KB          | Reserved     |
|       | 0x4000 4800 - 0x4000 4BFF | 1 KB          | USART3       |
|       | 0x4000 4400 - 0x4000 47FF | 1 KB          | USART2       |
|       | 0x4000 4000 - 0x4000 43FF | 1 KB          | Reserved     |
|       | 0x4000 3C00 - 0x4000 3FFF | 1 KB          | SPI3         |
|       | 0x4000 3800 - 0x4000 3BFF | 1 KB          | SPI2         |
|       | 0x4000 3400 - 0x4000 37FF | 1 KB          | Reserved     |
|       | 0x4000 3000 - 0x4000 33FF | 1 KB          | IWDG         |

<!-- image -->

<!-- image -->

Table 18. STM32L431xx memory map and peripheral register boundary addresses (1) (continued)

| Bus   | Boundary address          | Size(bytes)   | Peripheral   |
|-------|---------------------------|---------------|--------------|
| APB1  | 0x4000 2C00 - 0x4000 2FFF | 1 KB          | WWDG         |
| APB1  | 0x4000 2800 - 0x4000 2BFF | 1 KB          | RTC          |
| APB1  | 0x4000 1800 - 0x4000 27FF | 4 KB          | Reserved     |
| APB1  | 0x4000 1400 - 0x4000 17FF | 1 KB          | TIM7         |
| APB1  | 0x4000 1000 - 0x4000 13FF | 1 KB          | TIM6         |
| APB1  | 0x4000 0400- 0x4000 0FFF  | 3 KB          | Reserved     |
| APB1  | 0x4000 0000 - 0x4000 03FF | 1 KB          | TIM2         |

1. The gray color is used for reserved boundary addresses.

83

## 6 Electrical characteristics

## 6.1 Parameter conditions

Unless otherwise specified, all voltages are referenced to V SS .

## 6.1.1 Minimum and maximum values

Unless otherwise specified, the minimum and maximum values are guaranteed in the worst conditions of ambient temperature, supply voltage and frequencies by tests in production on 100% of the devices with an ambient temperature at T A  = 25 °C and T A  = T A max (given by the selected temperature range).

Data based on characterization results, design simulation and/or technology characteristics are indicated in the table footnotes and are not tested in production. Based on characterization, the minimum and maximum values refer to sample tests and represent the mean value plus or minus three times the standard deviation (mean ±3 σ ).

## 6.1.2 Typical values

Unless otherwise specified, typical data are based on T A  = 25 °C, V DD  = V DDA  = 3 V. They are given only as design guidelines and are not tested.

Typical ADC accuracy values are determined by characterization of a batch of samples from a standard diffusion lot over the full temperature range, where 95% of the devices have an error less than or equal to the value indicated (mean ±2 σ ).

## 6.1.3 Typical curves

Unless otherwise specified, all typical curves are given only as design guidelines and are not tested.

## 6.1.4 Loading capacitor

The loading conditions used for pin parameter measurement are shown in Figure 16 .

## 6.1.5 Pin input voltage

The input voltage measurement on a pin of the device is described in Figure 17 .

<!-- image -->

<!-- image -->

## 6.1.6 Power supply scheme

Figure 18. Power supply scheme

<!-- image -->

Each power supply pair (V DD /V SS , V DDA /V SSA etc.) must be decoupled with filtering ceramic capacitors as shown above. These capacitors must be placed as close as possible to, or below, the appropriate pins on the underside of the PCB to ensure the good functionality of the device.

Caution:

<!-- image -->

176

## 6.1.7 Current consumption measurement

Figure 19. Current consumption measurement scheme

<!-- image -->

The I DD\_ALL  parameters given in Table 26 to Table 38 represent the total MCU consumption including the current supplying V DD , V DDA  and V BAT .

## 6.2 Absolute maximum ratings

Stresses above the absolute maximum ratings listed in Table 19: Voltage characteristics , Table 20: Current characteristics and Table 21: Thermal characteristics may cause permanent damage to the device. These are stress ratings only and functional operation of the device at these conditions is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability. Device mission profile (application conditions) is compliant with JEDEC JESD47 qualification standard, extended mission profiles are available on demand.

Table 19. Voltage characteristics (1)

| Symbol         | Ratings                                                          | Min       | Max                              | Unit   |
|----------------|------------------------------------------------------------------|-----------|----------------------------------|--------|
| V DDX - V SS   | External main supply voltage (including V DD , V DDA , V BAT )   | -0.3      | 4.0                              | V      |
| V IN (2)       | Input voltage on FT_xxx pins                                     | V SS -0.3 | min (V DD , V DDA ) + 4.0 (3)(4) | V      |
| V IN (2)       | Input voltage on TT_xx pins                                      | V SS -0.3 | 4.0                              | V      |
| V IN (2)       | Input voltage on any other pins                                  | V SS -0.3 | 4.0                              | V      |
| | ∆ V DDx |    | Variations between different V DDX power pins of the same domain | -         | 50                               | mV     |
| |V SSx -V SS | | Variations between all the different ground pins (5)             | -         | 50                               | mV     |

1. All main power (V DD , V DDA , V BAT ) and ground (V SS , V SSA ) pins must always be connected to the external power supply, in the permitted range.

2. VIN  maximum must always be respected. Refer to Table 20: Current characteristics for the maximum allowed injected current values.

3. This formula has to be applied only on the power supplies related to the IO structure described in the pin definition table.
4. To sustain a voltage higher than 4 V the internal pull-up/pull-down resistors must be disabled.

<!-- image -->

## 5. Include VREF- pin.

Table 20. Current characteristics

| Symbol          | Ratings                                                              | Max       | Unit   |
|-----------------|----------------------------------------------------------------------|-----------|--------|
| ∑ IV DD         | Total current into sum of all V DD power lines (source) (1)          | 140       | mA     |
| ∑ IV SS         | Total current out of sum of all V SS ground lines (sink) (1)         | 140       | mA     |
| IV DD(PIN)      | Maximum current into each V DD power pin (source) (1)                | 100       | mA     |
| IV SS(PIN)      | Maximum current out of each V SS ground pin (sink) (1)               | 100       | mA     |
| I IO(PIN)       | Output current sunk by any I/O and control pin except FT_f           | 20        | mA     |
| I IO(PIN)       | Output current sunk by any FT_f pin                                  | 20        | mA     |
| I IO(PIN)       | Output current sourced by any I/O and control pin                    | 20        | mA     |
| ∑ I IO(PIN)     | Total output current sunk by sum of all I/Os and control pins (2)    | 100       | mA     |
| ∑ I IO(PIN)     | Total output current sourced by sum of all I/Os and control pins (2) | 100       | mA     |
| I INJ(PIN) (3)  | Injected current on FT_xxx, TT_xx, RST and B pins, except PA4, PA5   | -5/+0 (4) | mA     |
| I INJ(PIN) (3)  | Injected current on PA4, PA5                                         | -5/0      | mA     |
| ∑ |I INJ(PIN) | | Total injected current (sum of all I/Os and control pins) (5)        | 25        | mA     |

1. All main power (V DD , V DDA , V BAT ) and ground (V SS , V SSA ) pins must always be connected to the external power supplies, in the permitted range.

2. This current consumption must be correctly distributed over all I/Os and control pins. The total output current must not be sunk/sourced between two consecutive power supply pins referring to high pin count QFP packages.

3. Positive injection (when V IN &gt; V DDIOx ) is not possible on these I/Os and does not occur for input voltages lower than the specified maximum value.

4. A negative injection is induced by V IN &lt; V SS . I INJ(PIN)  must never be exceeded. Refer also to Table 19: Voltage characteristics for the maximum allowed input voltage values.
5. When several inputs are submitted to a current injection, the maximum ∑ |I INJ(PIN) | is the absolute sum of the negative injected currents (instantaneous values).

Table 21. Thermal characteristics

| Symbol   | Ratings                      | Value       | Unit   |
|----------|------------------------------|-------------|--------|
| T STG    | Storage temperature range    | -65 to +150 | °C     |
| T J      | Maximum junction temperature | 150         | °C     |

<!-- image -->

176

## 6.3 Operating conditions

## 6.3.1 General operating conditions

Table 22. General operating conditions

| Symbol   | Parameter                                                                      | Conditions                              | Min      | Max                                         | Unit   |
|----------|--------------------------------------------------------------------------------|-----------------------------------------|----------|---------------------------------------------|--------|
| f HCLK   | InternalAHB clock frequency                                                    | -                                       | 0        | 80                                          | MHz    |
| f PCLK1  | Internal APB1 clock frequency                                                  | -                                       | 0        | 80                                          | MHz    |
| f PCLK2  | Internal APB2 clock frequency                                                  | -                                       | 0        | 80                                          | MHz    |
| V DD     | Standard operating voltage                                                     | -                                       | 1.71 (1) | 3.6                                         | V      |
| V DDA    | Analog supply voltage                                                          | ADC or COMP used                        | 1.62     | 3.6                                         | V      |
| V DDA    | Analog supply voltage                                                          | DAC or OPAMP used                       | 1.8      | 3.6                                         | V      |
| V DDA    | Analog supply voltage                                                          | VREFBUF used                            | 2.4      | 3.6                                         | V      |
| V DDA    | Analog supply voltage                                                          | ADC, DAC, OPAMP, COMP, VREFBUF not used | 0        | 3.6                                         | V      |
| V BAT    | Backup operating voltage                                                       | -                                       | 1.55     | 3.6                                         | V      |
| V IN     | I/O input voltage                                                              | TT_xx I/O                               | -0.3     | V DDIOx +0.3                                | V      |
| V IN     | I/O input voltage                                                              | All I/O except TT_xx                    | -0.3     | Min(Min(V DD , V DDA )+3.6 V, 5.5 V) (2)(3) | V      |
| P D      | Power dissipation at T A = 85 °C for suffix 6 or T A = 105 °C for suffix 7 (4) | LQFP100                                 | -        | 476                                         | mW     |
| P D      | Power dissipation at T A = 85 °C for suffix 6 or T A = 105 °C for suffix 7 (4) | LQFP64                                  | -        | 444                                         | mW     |
| P D      | Power dissipation at T A = 85 °C for suffix 6 or T A = 105 °C for suffix 7 (4) | LQFP48                                  | -        | 350                                         | mW     |
| P D      | Power dissipation at T A = 85 °C for suffix 6 or T A = 105 °C for suffix 7 (4) | UFBGA100                                | -        | 350                                         | mW     |
| P D      | Power dissipation at T A = 85 °C for suffix 6 or T A = 105 °C for suffix 7 (4) | UFBGA64                                 | -        | 307                                         | mW     |
| P D      | Power dissipation at T A = 85 °C for suffix 6 or T A = 105 °C for suffix 7 (4) | UFQFPN48                                | -        | 606                                         | mW     |
| P D      | Power dissipation at T A = 85 °C for suffix 6 or T A = 105 °C for suffix 7 (4) | UFQFPN32                                | -        | 523                                         | mW     |
| P D      | Power dissipation at T A = 85 °C for suffix 6 or T A = 105 °C for suffix 7 (4) | WLCSP64                                 | -        | 434                                         | mW     |
| P D      | Power dissipation at T A = 85 °C for suffix 6 or T A = 105 °C for suffix 7 (4) | WLCSP49                                 | -        | 416                                         | mW     |
| T A      | Ambient temperature for the suffix 6 version                                   | Maximum power dissipation               | -40      | 85                                          | °C     |
| T A      | Ambient temperature for the suffix 6 version                                   | Low-power dissipation (5)               | -40      | 105                                         | °C     |
| T A      | Ambient temperature for the suffix 7 version                                   | Maximum power dissipation               | -40      | 105                                         | °C     |
| T A      | Ambient temperature for the suffix 7 version                                   | Low-power dissipation (5)               | -40      | 125                                         | °C     |
| T A      | Ambient temperature for the suffix 3 version                                   | Maximum power dissipation               | -40      | 125                                         | °C     |
| T A      | Ambient temperature for the suffix 3 version                                   | Low-power dissipation (5)               | -40      | 130                                         | °C     |
| T J      | Junction temperature range                                                     | Suffix 6 version                        | -40      | 105                                         | °C     |
| T J      | Junction temperature range                                                     | Suffix 7 version                        | -40      | 125                                         | °C     |
| T J      | Junction temperature range                                                     | Suffix 3 version                        | -40      | 130                                         | °C     |

<!-- image -->

1. When RESET is released functionality is guaranteed down to V BOR0  Min.
2. This formula has to be applied only on the power supplies related to the IO structure described by the pin definition table. Maximum I/O input voltage is the smallest value between Min(V DD , V DDA )+3.6 V and 5.5V.
3. For operation with voltage higher than Min (V DD , V DDA ) +0.3 V, the internal Pull-up and Pull-Down resistors must be disabled.
4. If T A  is lower, higher P D  values are allowed as long as T J does not exceed T Jmax  (see Section 7.10: Thermal characteristics ).
5. In low-power dissipation state, T A  can be extended to this range as long as T J does not exceed T Jmax  (see Section 7.10: Thermal characteristics ).

## 6.3.2 Operating conditions at power-up / power-down

The parameters given in Table 23 are derived from tests performed under the ambient temperature condition summarized in Table 22 .

Table 23. Operating conditions at power-up / power-down

| Symbol   | Parameter            | Conditions   |   Min | Max   | Unit   |
|----------|----------------------|--------------|-------|-------|--------|
| t VDD    | V DD rise time rate  | -            |     0 | ∞     | µs/V   |
| t VDD    | V DD fall time rate  | -            |    10 | ∞     | µs/V   |
| t VDDA   | V DDA rise time rate | -            |     0 | ∞     | µs/V   |
| t VDDA   | V DDA fall time rate | -            |    10 | ∞     | µs/V   |

The requirements for power-up/down sequence specified in Section 3.9.1: Power supply schemes must be respected.

## 6.3.3 Embedded reset and power control block characteristics

The parameters given in Table 24 are derived from tests performed under the ambient temperature conditions summarized in Table 22: General operating conditions .

Table 24. Embedded reset and power control block characteristics

| Symbol         | Parameter                                  | Conditions (1)   | Min   |    Typ |    Max | Unit   |
|----------------|--------------------------------------------|------------------|-------|--------|--------|--------|
| t RSTTEMPO (2) | Reset temporization after BOR0 is detected | V DD rising      | -     | 250    | 400    | μ s    |
| V BOR0 (2)     | Brown-out reset threshold 0                | Rising edge      | 1.62  |   1.66 |   1.7  | V      |
| V BOR0 (2)     | Brown-out reset threshold 0                | Falling edge     | 1.6   |   1.64 |   1.69 | V      |
| V BOR1         | Brown-out reset threshold 1                | Rising edge      | 2.06  |   2.1  |   2.14 | V      |
| V BOR1         | Brown-out reset threshold 1                | Falling edge     | 1.96  |   2    |   2.04 | V      |
| V BOR2         | Brown-out reset threshold 2                | Rising edge      | 2.26  |   2.31 |   2.35 | V      |
| V BOR2         | Brown-out reset threshold 2                | Falling edge     | 2.16  |   2.2  |   2.24 | V      |
| V BOR3         | Brown-out reset threshold 3                | Rising edge      | 2.56  |   2.61 |   2.66 | V      |
| V BOR3         | Brown-out reset threshold 3                | Falling edge     | 2.47  |   2.52 |   2.57 | V      |
| V BOR4         | Brown-out reset threshold 4                | Rising edge      | 2.85  |   2.9  |   2.95 | V      |
| V BOR4         | Brown-out reset threshold 4                | Falling edge     | 2.76  |   2.81 |   2.86 | V      |

<!-- image -->

176

Table 24. Embedded reset and power control block characteristics (continued)

| Symbol               | Parameter                                           | Conditions (1)                | Min   |    Typ | Max   | Unit   |
|----------------------|-----------------------------------------------------|-------------------------------|-------|--------|-------|--------|
| V PVD0               | Programmable voltage detector threshold 0           | Rising edge                   | 2.1   |   2.15 | 2.19  | V      |
| V PVD0               |                                                     | Falling edge                  | 2     |   2.05 | 2.1   | V      |
| V PVD1               | threshold 1                                         | Rising edge                   | 2.26  |   2.31 | 2.36  | V      |
| V PVD1               | PVD                                                 | Falling edge                  | 2.15  |   2.2  | 2.25  | V      |
| V PVD2               | threshold 2                                         | Rising edge                   | 2.41  |   2.46 | 2.51  | V      |
| V PVD2               | PVD                                                 | Falling edge                  | 2.31  |   2.36 | 2.41  | V      |
| V PVD3               | threshold 3                                         | Rising edge                   | 2.56  |   2.61 | 2.66  | V      |
|                      | PVD                                                 | Falling edge                  | 2.47  |   2.52 | 2.57  | V      |
| V PVD4               |                                                     | Rising edge                   | 2.69  |   2.74 | 2.79  | V      |
| V PVD4               | PVD threshold 4                                     | Falling edge                  | 2.59  |   2.64 | 2.69  | V      |
| V PVD5               | PVD threshold 5                                     | Rising edge                   | 2.85  |   2.91 | 2.96  | V      |
| V PVD5               |                                                     | Falling edge                  | 2.75  |   2.81 | 2.86  | V      |
| V PVD6               | PVD threshold 6                                     | Rising edge                   | 2.92  |   2.98 | 3.04  | V      |
| V PVD6               | PVD threshold 6                                     | Falling edge                  | 2.84  |   2.9  | 2.96  | V      |
| V hyst_BORH0         | Hysteresis voltage of BORH0                         | Hysteresis in continuous mode | -     |  20    | -     | mV     |
| V hyst_BORH0         | Hysteresis voltage of BORH0                         | Hysteresis in other mode      | -     |  30    | -     | mV     |
| V hyst_BOR_PVD       | Hysteresis voltage of BORH (except BORH0) and PVD   | -                             | -     | 100    | -     | mV     |
| I DD (BOR_PVD) (2)   | BOR (3) (except BOR0) and PVD consumption from V DD | -                             | -     |   1.1  | 1.6   | µA     |
| V PVM3               | V DDA peripheral voltage                            | Rising edge                   | 1.61  |   1.65 | 1.69  | V      |
|                      | monitoring                                          | Falling edge                  | 1.6   |   1.64 | 1.68  | V      |
| V PVM4               | V DDA peripheral voltage                            | Rising edge                   | 1.78  |   1.82 | 1.86  | V      |
|                      | monitoring                                          | Falling edge                  | 1.77  |   1.81 | 1.85  | V      |
| V hyst_PVM3          | PVM3 hysteresis                                     | -                             | -     |  10    | -     | mV     |
| V hyst_PVM4          | PVM4 hysteresis                                     | -                             | -     |  10    | -     | mV     |
| I DD (PVM1) (2)      | PVM1 consumption from V DD                          | -                             | -     |   0.2  | -     | µA     |
| I DD (PVM3/PVM4) (2) | PVM3 and PVM4 consumption from V DD                 | -                             | -     |   2    | -     | µA     |

1. Continuous mode means Run/Sleep modes, or temperature sensor enable in Low-power run/Low-power sleep modes.

2. Guaranteed by design.

3. BOR0 is enabled in all modes (except shutdown) and its consumption is therefore included in the supply current characteristics tables.

<!-- image -->

## 6.3.4 Embedded voltage reference

The parameters given in Table 25 are derived from tests performed under the ambient temperature and supply voltage conditions summarized in Table 22: General operating conditions .

Table 25. Embedded internal voltage reference

| Symbol              | Parameter                                                     | Conditions             | Min   | Typ   | Max      | Unit       |
|---------------------|---------------------------------------------------------------|------------------------|-------|-------|----------|------------|
| V REFINT            | Internal reference voltage                                    | -40 °C < T A < +130 °C | 1.182 | 1.212 | 1.232    | V          |
| t S_vrefint (1)     | ADC sampling time when reading the internal reference voltage | -                      | 4 (2) | -     | -        | µs         |
| t start_vrefint     | Start time of reference voltage buffer whenADC is enable      | -                      | -     | 8     | 12 (2)   | µs         |
| I DD (V REFINTBUF ) | V REFINT buffer consumption from V DD when converted by ADC   | -                      | -     | 12.5  | 20 (2)   | µA         |
| ∆ V REFINT          | Internal reference voltage spread over the temperature range  | V DD = 3 V             | -     | 5     | 7.5 (2)  | mV         |
| T Coeff             | Temperature coefficient                                       | -40°C < T A < +130°C   | -     | 30    | 50 (2)   | ppm/°C     |
| A Coeff             | Long term stability                                           | 1000 hours, T = 25°C   | -     | 300   | 1000 (2) | ppm        |
| V DDCoeff           | Voltage coefficient                                           | 3.0 V < V DD < 3.6 V   | -     | 250   | 1200 (2) | ppm/V      |
| V REFINT_DIV1       | 1/4 reference voltage                                         | -                      | 24    | 25    | 26       | % V REFINT |
| V REFINT_DIV2       | 1/2 reference voltage                                         | -                      | 49    | 50    | 51       | % V REFINT |
| V REFINT_DIV3       | 3/4 reference voltage                                         | -                      | 74    | 75    | 76       | % V REFINT |

1. The shortest sampling time can be determined in the application by multiple iterations.

2. Guaranteed by design.

<!-- image -->

176

Figure 20. V REFINT  versus temperature

<!-- image -->

<!-- image -->

## 6.3.5 Supply current characteristics

The current consumption is a function of several parameters and factors such as the operating voltage, ambient temperature, I/O pin loading, device software configuration, operating frequencies, I/O pin switching rate, program location in memory and executed binary code.

The current consumption is measured as described in Figure 19: Current consumption measurement scheme .

## Typical and maximum current consumption

The MCU is placed under the following conditions:

- All I/O pins are in analog input mode
- All peripherals are disabled except when explicitly mentioned
- The Flash memory access time is adjusted with the minimum wait states number, depending on the f HCLK  frequency (refer to the table 'Number of wait states according to CPU clock (HCLK) frequency' available in the RM0394 reference manual).
- When the peripherals are enabled f PCLK  = f HCLK

The parameters given in Table 26 to Table 39 are derived from tests performed under ambient temperature and supply voltage conditions summarized in Table 22: General operating conditions .

<!-- image -->

176

<!-- image -->

Table 26. Current consumption in Run and Low-power run modes, code with data processing running from Flash, ART enable (Cache ON Prefetch OFF)

| Symbol           | Parameter                            | Conditions                                                             |                 |         | TYP   |       |       |        |        |       |       | MAX (1)   |        |        |
|------------------|--------------------------------------|------------------------------------------------------------------------|-----------------|---------|-------|-------|-------|--------|--------|-------|-------|-----------|--------|--------|
|                  |                                      | -                                                                      | Voltage scaling | f HCLK  | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C | 55 °C | 85 °C     | 105 °C | 125 °C |
| I DD_ALL (Run)   | Supply current in Run mode           | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2         | 26 MHz  | 2.37  | 2.38  | 2.44  | 2.52   | 2.66   | 2.7   | 2.7   | 2.8       | 2.9    | 3.2    |
|                  |                                      |                                                                        |                 | 16 MHz  | 1.5   | 1.52  | 1.57  | 1.64   | 1.79   | 1.7   | 1.7   | 1.8       | 2.0    | 2.3    |
|                  |                                      |                                                                        |                 | 8 MHz   | 0.81  | 0.82  | 0.87  | 0.94   | 1.08   | 0.9   | 0.9   | 1.0       | 1.2    | 1.5    |
|                  |                                      |                                                                        |                 | 4 MHz   | 0.46  | 0.47  | 0.52  | 0.59   | 0.73   | 0.5   | 0.6   | 0.6       | 0.8    | 1.1    |
|                  |                                      |                                                                        |                 | 2 MHz   | 0.29  | 0.3   | 0.34  | 0.41   | 0.55   | 0.3   | 0.4   | 0.4       | 0.6    | 0.9    |
|                  |                                      | f HCLK = f HSE up to                                                   |                 | 1 MHz   | 0.2   | 0.21  | 0.25  | 0.32   | 0.46   | 0.2   | 0.3   | 0.3       | 0.5    | 0.8    |
|                  |                                      |                                                                        |                 | 100 kHz | 0.12  | 0.13  | 0.17  | 0.24   | 0.38   | 0.1   | 0.2   | 0.2       | 0.4    | 0.7    |
|                  |                                      |                                                                        | Range 1         | 80 MHz  | 8.53  | 8.56  | 8.64  | 8.74   | 8.92   | 9.5   | 9.6   | 9.7       | 9.9    | 10.3   |
|                  |                                      |                                                                        |                 | 72 MHz  | 7.7   | 7.73  | 7.8   | 7.9    | 8.08   | 8.6   | 8.6   | 8.7       | 8.9    | 9.3    |
|                  |                                      |                                                                        |                 | 64 MHz  | 6.86  | 6.9   | 6.97  | 7.06   | 7.23   | 7.7   | 7.7   | 7.8       | 8.0    | 8.3    |
|                  |                                      |                                                                        |                 | 48 MHz  | 5.13  | 5.16  | 5.23  | 5.32   | 5.49   | 5.8   | 5.8   | 6.0       | 6.1    | 6.5    |
|                  |                                      |                                                                        |                 | 32 MHz  | 3.46  | 3.48  | 3.55  | 3.64   | 3.8    | 3.9   | 4.0   | 4.1       | 4.2    | 4.6    |
|                  |                                      |                                                                        |                 | 24 MHz  | 2.63  | 2.64  | 2.71  | 2.79   | 2.96   | 3.0   | 3.0   | 3.1       | 3.3    | 3.6    |
|                  |                                      |                                                                        |                 | 16 MHz  | 1.8   | 1.81  | 1.87  | 1.96   | 2.12   | 2.0   | 2.1   | 2.2       | 2.3    | 2.7    |
| I DD_ALL (LPRun) | Supply current in Low-power run mode | f HCLK = f MSI                                                         |                 | 2 MHz   | 211   | 230   | 280   | 355    | 506    | 273.8 | 301.1 | 360.4     | 502.7  | 815.9  |
|                  |                                      |                                                                        |                 | 1 MHz   | 117   | 134   | 179   | 254    | 404    | 154.7 | 184.6 | 249.6     | 398.4  | 712.4  |
|                  |                                      | all peripherals                                                        | disable         | 400 kHz | 58.5  | 70.4  | 116   | 189    | 338    | 80.2  | 111.5 | 179.7     | 330.8  | 643.4  |
|                  |                                      |                                                                        |                 | 100 kHz | 30    | 41.1  | 85.2  | 159    | 308    | 46.5  | 76.6  | 147.1     | 299.1  | 611.2  |

1. Guaranteed by characterization results, unless otherwise specified.

<!-- image -->

Table 27. Current consumption in Run and Low-power run modes, code with data processing running from Flash, ART disable

|                  | Parameter                       | Conditions                                                             | Conditions              | Conditions   |       |       |       |        |        |       |       |       |        |        |
|------------------|---------------------------------|------------------------------------------------------------------------|-------------------------|--------------|-------|-------|-------|--------|--------|-------|-------|-------|--------|--------|
|                  | Parameter                       | -                                                                      | Voltage scaling         | f HCLK       | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2                 | 26 MHz       | 2.66  | 2.68  | 2.73  | 2.81   | 2.96   | 3.0   | 3.1   | 3.2   | 3.3    | 3.6    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2                 | 16 MHz       | 1.88  | 1.9   | 1.94  | 2.02   | 2.17   | 2.1   | 2.2   | 2.3   | 2.4    | 2.7    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2                 | 8 MHz        | 1.05  | 1.06  | 1.11  | 1.18   | 1.33   | 1.2   | 1.2   | 1.3   | 1.4    | 1.7    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2                 | 4 MHz        | 0.6   | 0.62  | 0.66  | 0.73   | 0.87   | 0.7   | 0.7   | 0.8   | 0.9    | 1.2    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2                 | 2 MHz        | 0.36  | 0.37  | 0.34  | 0.48   | 0.62   | 0.4   | 0.4   | 0.5   | 0.6    | 0.9    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2                 | 1 MHz        | 0.23  | 0.25  | 0.25  | 0.36   | 0.5    | 0.3   | 0.3   | 0.4   | 0.5    | 0.8    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2                 | 100 kHz      | 0.12  | 0.14  | 0.17  | 0.25   | 0.39   | 0.1   | 0.2   | 0.2   | 0.4    | 0.7    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 1                 | 80 MHz       | 8.56  | 8.61  | 8.69  | 8.79   | 8.97   | 9.6   | 9.7   | 9.8   | 10.0   | 10.3   |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 1                 | 72 MHz       | 7.74  | 7.79  | 7.86  | 7.96   | 8.14   | 8.7   | 8.7   | 8.8   | 9.0    | 9.4    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 1                 | 64 MHz       | 7.63  | 7.68  | 7.75  | 7.85   | 8.04   | 8.6   | 8.6   | 8.7   | 8.9    | 9.3    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 1                 | 48 MHz       | 6.36  | 6.4   | 6.48  | 6.58   | 6.76   | 7.2   | 7.3   | 7.4   | 7.6    | 7.9    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 1                 | 32 MHz       | 4.56  | 4.6   | 4.66  | 4.76   | 4.93   | 5.2   | 5.2   | 5.3   | 5.5    | 5.8    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 1                 | 24 MHz       | 3.45  | 3.48  | 3.54  | 3.64   | 3.8    | 3.9   | 4.0   | 4.1   | 4.2    | 4.6    |
| I DD_ALL (Run)   | Supply current in Run mode      | 48MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 1                 | 16 MHz       | 2.48  | 2.51  | 2.56  | 2.65   | 2.82   | 2.8   | 2.9   | 3.0   | 3.1    | 3.5    |
| I DD_ALL (LPRun) | Supply current in Low-power run |                                                                        |                         | 2 MHz        | 310   | 317   | 364   | 440    | 593    | 375.3 | 400.9 | 456.7 | 595.3  | 909.6  |
| I DD_ALL (LPRun) | Supply current in Low-power run | f HCLK = f MSI                                                         | f HCLK = f MSI          | 1 MHz        | 157   | 173   | 226   | 296    | 448    | 204.8 | 234.2 | 298.2 | 445.8  | 758.9  |
| I DD_ALL (LPRun) | Supply current in Low-power run | peripherals disable 400                                                | peripherals disable 400 | kHz          | 72.6  | 89    | 130   | 206    | 356    | 99.7  | 131.2 | 199.7 | 349.3  | 663.7  |
| I DD_ALL (LPRun) | Supply current in Low-power run |                                                                        |                         | 100 kHz      | 32.3  | 46    | 89.7  | 164    | 314    | 52.4  | 82.1  | 153.3 | 301.2  | 616.9  |

1. Guaranteed by characterization results, unless otherwise specified.

96/208

<!-- image -->

|                  |                                      |         | Conditions TYP   | Conditions TYP   | Conditions TYP   | Conditions TYP   | Conditions TYP   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   |
|------------------|--------------------------------------|---------|------------------|------------------|------------------|------------------|------------------|-----------|-----------|-----------|-----------|-----------|
|                  |                                      | f HCLK  | 25 °C            | 55 °C            | 85 °C            | 105 °C           | 125 °C           | 25 °C     | 55 °C     | 85 °C     | 105 °C    | 125 °C    |
|                  |                                      | 26 MHz  | 2.42             | 2.43             | 2.49             | 2.56             | 2.71             | 2.7       | 2.7       | 2.8       | 3.0       | 3.3       |
|                  |                                      | 16 MHz  | 1.54             | 1.55             | 1.6              | 1.67             | 1.82             | 1.7       | 1.7       | 1.8       | 2.0       | 2.3       |
|                  |                                      | 8 MHz   | 0.82             | 0.84             | 0.88             | 0.95             | 1.1              | 0.9       | 1.0       | 1.0       | 1.2       | 1.5       |
|                  |                                      | 4 MHz   | 0.47             | 0.48             | 0.52             | 0.59             | 0.73             | 0.5       | 0.6       | 0.6       | 0.8       | 1.1       |
|                  |                                      | 2 MHz   | 0.29             | 0.3              | 0.34             | 0.41             | 0.55             | 0.3       | 0.4       | 0.4       | 0.6       | 0.9       |
|                  |                                      | 1 MHz   | 0.2              | 0.21             | 0.25             | 0.32             | 0.46             | 0.2       | 0.3       | 0.3       | 0.5       | 0.8       |
|                  |                                      | 100 kHz | 0.12             | 0.13             | 0.17             | 0.24             | 0.38             | 0.1       | 0.2       | 0.2       | 0.4       | 0.7       |
|                  |                                      | 80 MHz  | 8.63             | 8.68             | 8.74             | 8.84             | 9.01             | 9.5       | 9.6       | 9.7       | 9.9       | 10.2      |
|                  |                                      | 72 MHz  | 7.79             | 7.83             | 7.9              | 7.99             | 8.17             | 8.6       | 8.6       | 8.8       | 8.9       | 9.3       |
|                  |                                      | 64 MHz  | 6.95             | 6.99             | 7.05             | 7.15             | 7.32             | 7.7       | 7.7       | 7.9       | 8.0       | 8.4       |
|                  |                                      | 48 MHz  | 5.19             | 5.22             | 5.29             | 5.38             | 5.55             | 5.8       | 5.8       | 5.9       | 6.1       | 6.5       |
|                  |                                      | 32 MHz  | 3.51             | 3.53             | 3.6              | 3.68             | 3.85             | 3.9       | 4.0       | 4.1       | 4.2       | 4.6       |
|                  |                                      | 24 MHz  | 2.66             | 2.68             | 2.74             | 2.83             | 2.99             | 3.0       | 3.0       | 3.1       | 3.3       | 3.6       |
|                  |                                      | 16 MHz  | 1.82             | 1.84             | 1.89             | 1.98             | 2.14             | 2.0       | 2.1       | 2.2       | 2.3       | 2.7       |
| I DD_ALL (LPRun) | Supply current in low-power run mode | 2 MHz   | 205              | 228              | 275              | 352              | 501              | 276.5     | 302.3     | 358.4     | 502.5     | 816.4     |
| I DD_ALL (LPRun) | Supply current in low-power run mode | 1 MHz   | 111              | 126              | 175              | 248              | 397              | 151.3     | 180.9     | 245.3     | 390.7     | 703.4     |
| I DD_ALL (LPRun) | Supply current in low-power run mode | 400 kHz | 49.2             | 62.7             | 108              | 181              | 330              | 73.3      | 104.0     | 170.8     | 321.0     | 632.4     |
| I DD_ALL (LPRun) | Supply current in low-power run mode | 100 kHz | 21.5             | 33.3             | 76.6             | 151              | 299              | 36.4      | 67.7      | 137.2     | 287.8     | 600.8     |

1. Guaranteed by characterization results, unless otherwise specified.

Table 29. Typical current consumption in Run and Low-power run modes, with different codes running from Flash, ART enable (Cache ON Prefetch OFF)

| Symbol           | Parameter                       | Conditions                                                                                   |                         |                  | TYP   | Unit   | TYP   | Unit   |
|------------------|---------------------------------|----------------------------------------------------------------------------------------------|-------------------------|------------------|-------|--------|-------|--------|
|                  |                                 | -                                                                                            | Voltage scaling         | Code             | 25 °C |        | 25 °C |        |
| I DD_ALL (Run)   | Supply current in Run mode      | f HCLK = f HSE up to 48 MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2 f HCLK = 26 MHz | Reduced code (1) | 2.37  | mA     | 91    | µA/MHz |
|                  |                                 |                                                                                              |                         | Coremark         | 2.69  |        | 103   |        |
|                  |                                 |                                                                                              |                         | Dhrystone 2.1    | 2.74  |        | 105   |        |
|                  |                                 |                                                                                              |                         | Fibonacci        | 2.58  |        | 99    |        |
|                  |                                 |                                                                                              |                         | While(1)         | 2.30  |        | 88    |        |
|                  |                                 |                                                                                              | Range 1 HCLK = 80 MHz   | Reduced code (1) | 8.53  | mA     | 107   | µA/MHz |
|                  |                                 |                                                                                              |                         | Coremark         | 9.68  |        | 121   |        |
|                  |                                 |                                                                                              |                         | Dhrystone 2.1    | 9.76  |        | 122   |        |
|                  |                                 |                                                                                              |                         | Fibonacci        | 9.27  |        | 116   |        |
|                  |                                 |                                                                                              | f                       | While(1)         | 8.20  |        | 103   |        |
| I DD_ALL (LPRun) | Supply current in Low-power run | f = f = 2                                                                                    |                         | Reduced code (1) | 211   | µA     | 106   | µA/MHz |
|                  |                                 |                                                                                              | MHz                     | Coremark         | 251   |        | 126   |        |
|                  |                                 | HCLK MSI all peripherals                                                                     | disable                 | Dhrystone 2.1    | 269   |        | 135   |        |
|                  |                                 |                                                                                              |                         | Fibonacci        | 230   |        | 115   |        |
|                  |                                 |                                                                                              |                         | While(1)         | 286   |        | 143   |        |

1. Reduced code used for characterization results provided in Table 26 , Table 27 , Table 28 .

<!-- image -->

176

Table 30. Typical current consumption in Run and Low-power run modes, with different codes running from Flash, ART disable

| Symbol           | Parameter                       | Conditions                                                                                   |                               |                  | TYP   | Unit   | TYP   | Unit   |
|------------------|---------------------------------|----------------------------------------------------------------------------------------------|-------------------------------|------------------|-------|--------|-------|--------|
|                  |                                 | -                                                                                            | Voltage scaling               | Code             | 25 °C |        | 25 °C |        |
| I DD_ALL (Run)   | Supply current in Run mode      | f HCLK = f HSE up to 48 MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2 f HCLK = 26 MHz 1 MHz | Reduced code (1) | 2.66  | mA     | 102   | µA/MHz |
|                  |                                 |                                                                                              |                               | Coremark         | 2.44  |        | 94    |        |
|                  |                                 |                                                                                              |                               | Dhrystone 2.1    | 2.46  |        | 95    |        |
|                  |                                 |                                                                                              |                               | Fibonacci        | 2.27  |        | 87    |        |
|                  |                                 |                                                                                              |                               | While(1)         | 2.20  |        | 84.6  |        |
|                  |                                 |                                                                                              | Range HCLK = 80               | Reduced code (1) | 8.56  | mA     | 107   | µA/MHz |
|                  |                                 |                                                                                              |                               | Coremark         | 8.00  |        | 100   |        |
|                  |                                 |                                                                                              |                               | Dhrystone 2.1    | 7.98  |        | 100   |        |
|                  |                                 |                                                                                              |                               | Fibonacci        | 7.41  |        | 93    |        |
|                  |                                 |                                                                                              | f                             | While(1)         | 7.83  |        | 98    |        |
| I DD_ALL (LPRun) | Supply current in Low-power run | f HCLK = f MSI = 2                                                                           |                               | Reduced code (1) | 310   | µA     | 155   | µA/MHz |
|                  |                                 |                                                                                              | MHz                           | Coremark         | 342   |        | 171   |        |
|                  |                                 | all peripherals disable                                                                      |                               | Dhrystone 2.1    | 324   |        | 162   |        |
|                  |                                 |                                                                                              |                               | Fibonacci        | 324   |        | 162   |        |
|                  |                                 |                                                                                              |                               | While(1)         | 384   |        | 192   |        |

1. Reduced code used for characterization results provided in Table 26 , Table 27 , Table 28 .

Table 31. Typical current consumption in Run and Low-power run modes, with different codes running from SRAM1

| Symbol           | Parameter                       | Conditions                                                                                   |                         |                  | TYP   | Unit   | TYP   | Unit   |
|------------------|---------------------------------|----------------------------------------------------------------------------------------------|-------------------------|------------------|-------|--------|-------|--------|
|                  |                                 | -                                                                                            | Voltage scaling         | Code             | 25 °C |        | 25 °C |        |
| I DD_ALL (Run)   | Supply current in Run mode      | f HCLK = f HSE up to 48 MHz included, bypass mode PLLON above 48 MHz all peripherals disable | Range 2 f HCLK = 26 MHz | Reduced code (1) | 2.42  | mA     | 93    | µA/MHz |
|                  |                                 |                                                                                              |                         | Coremark         | 2.18  |        | 84    |        |
|                  |                                 |                                                                                              |                         | Dhrystone 2.1    | 2.40  |        | 92    |        |
|                  |                                 |                                                                                              |                         | Fibonacci        | 2.40  |        | 92    |        |
|                  |                                 |                                                                                              |                         | While(1)         | 2.29  |        | 88    |        |
|                  |                                 |                                                                                              | Range 1 HCLK = 80 MHz   | Reduced code (1) | 8.63  | mA     | 108   | µA/MHz |
|                  |                                 |                                                                                              |                         | Coremark         | 7.76  |        | 97    |        |
|                  |                                 |                                                                                              |                         | Dhrystone 2.1    | 8.55  |        | 107   |        |
|                  |                                 |                                                                                              |                         | Fibonacci        | 8.56  |        | 107   |        |
|                  |                                 |                                                                                              | f                       | While(1)         | 8.12  |        | 102   |        |
| I DD_ALL (LPRun) | Supply current in Low-power run | f HCLK = f MSI = 2 MHz                                                                       |                         | Reduced code (1) | 205   | µA     | 103   | µA/MHz |
|                  |                                 |                                                                                              |                         | Coremark         | 188   |        | 94    |        |
|                  |                                 | all peripherals disable                                                                      |                         | Dhrystone 2.1    | 222   |        | 111   |        |
|                  |                                 |                                                                                              |                         | Fibonacci        | 204   |        | 102   |        |
|                  |                                 |                                                                                              |                         | While(1)         | 211   |        | 106   |        |

1. Reduced code used for characterization results provided in Table 26 , Table 27 , Table 28 .

<!-- image -->

<!-- image -->

Table 32. Current consumption in Sleep and Low-power sleep modes, Flash ON

|                    | Parameter                     | Conditions                                                              | Conditions      | Conditions   | TYP   | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   |    |
|--------------------|-------------------------------|-------------------------------------------------------------------------|-----------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|-----------|-----------|-----------|----|
|                    | Parameter                     | -                                                                       | Voltage scaling | f HCLK       | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     | 85 °C     | 105 °C    | 125 °C    |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | Range 2         | 26 MHz       | 0.68  | 0.69  | 0.74  | 0.81   | 0.95   | 0.8       | 0.8       | 0.9       | 1.0       | 1.3       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | Range 2         | 16 MHz       | 0.46  | 0.48  | 0.52  | 0.59   | 0.73   | 0.5       | 0.6       | 0.6       | 0.8       | 1.1       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | Range 2         | 8 MHz        | 0.29  | 0.30  | 0.34  | 0.41   | 0.55   | 0.3       | 0.4       | 0.4       | 0.6       | 0.9       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | Range 2         | 4 MHz        | 0.20  | 0.21  | 0.25  | 0.32   | 0.46   | 0.2       | 0.3       | 0.3       | 0.5       | 0.8       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | Range 2         | 2 MHz        | 0.16  | 0.17  | 0.21  | 0.28   | 0.42   | 0.2       | 0.2       | 0.3       | 0.4       | 0.7       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | Range 2         | 1 MHz        | 0.13  | 0.15  | 0.19  | 0.26   | 0.40   | 0.1       | 0.2       | 0.3       | 0.4       | 0.7       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range |                 | 100 kHz      | 0.11  | 0.13  | 0.17  | 0.24   | 0.38   | 0.1       | 0.2       | 0.2       | 0.4       | 0.7       | mA |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | 1               | 80 MHz       | 2.23  | 2.25  | 2.30  | 2.38   | 2.54   | 2.5       | 2.5       | 2.6       | 2.8       | 3.1       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | 1               | 72 MHz       | 2.02  | 2.04  | 2.10  | 2.18   | 2.34   | 2.2       | 2.3       | 2.4       | 2.5       | 2.9       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | 1               | 64 MHz       | 1.82  | 1.84  | 1.89  | 1.98   | 2.14   | 2.0       | 2.1       | 2.1       | 2.3       | 2.6       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | 1               | 48 MHz       | 1.34  | 1.36  | 1.42  | 1.50   | 1.66   | 1.5       | 1.6       | 1.7       | 1.8       | 2.2       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | 1               | 32 MHz       | 0.93  | 0.95  | 1.01  | 1.09   | 1.25   | 1.1       | 1.1       | 1.2       | 1.4       | 1.7       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | 1               | 24 MHz       | 0.73  | 0.75  | 0.80  | 0.88   | 1.04   | 0.8       | 0.9       | 1.0       | 1.1       | 1.4       |    |
| I DD_ALL (Sleep)   | Supply current in sleep mode, | = f HSE up MHz included, bypass above MHz all peripherals disable Range | 1               | 16 MHz       | 0.53  | 0.55  | 0.60  | 0.68   | 0.84   | 0.6       | 0.6       | 0.7       | 0.9       | 1.2       |    |
| I DD_ALL (LPSleep) | Supply current in             | = f MSI peripherals disable                                             |                 | 2 MHz        | 71.8  | 80.7  | 125   | 200    | 350    | 91.1      | 122.7     | 191.3     | 341.5     | 653.5     | µA |
| I DD_ALL (LPSleep) |                               |                                                                         |                 | 1 MHz        | 45.0  | 57.3  | 101   | 176    | 325    | 63.2      | 95.4      | 165.4     | 316.5     | 628.7     |    |
| I DD_ALL (LPSleep) | low-power sleep               |                                                                         |                 | 400 kHz      | 27.0  | 40.7  | 84.6  | 158    | 308    | 43.9      | 75.8      | 147.2     | 297.6     | 609.2     |    |
| I DD_ALL (LPSleep) | mode                          |                                                                         |                 | 100 kHz      | 22.8  | 30.9  | 63.3  | 113.2  | 207.7  | 35.2      | 67.9      | 140.9     | 290.8     | 602.4     |    |

1. Guaranteed by characterization results, unless otherwise specified.

<!-- image -->

Table 33. Current consumption in Low-power sleep modes, Flash in power-down

| Symbol             | Parameter                              | Conditions              | Conditions              | Conditions   | TYP   | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   |
|--------------------|----------------------------------------|-------------------------|-------------------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|-----------|-----------|-----------|-----------|
| Symbol             | Parameter                              | -                       | Voltage scaling         | f HCLK       | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     |           | 85 °C     | 105 °C    | 125 °C    |
| I DD_ALL (LPSleep) | Supply current in low-power sleep mode |                         |                         | 2 MHz        | 58.7  | 70.7  | 103.2 | 153.7  | 248.5  | 80        | 113       | 180       | 330       |           | 641       |
| I DD_ALL (LPSleep) | Supply current in low-power sleep mode | f HCLK = f MSI          | f HCLK = f MSI          | 1 MHz        | 39.4  | 47.2  | 79.3  | 129.6  | 224.8  | 53        | 86        |           | 154       | 304       | 616       |
| I DD_ALL (LPSleep) | Supply current in low-power sleep mode | all peripherals disable | all peripherals disable | 400 kHz      | 20.8  | 30.8  | 62.1  | 112.5  | 207.8  | 35        | 67        |           | 137       | 286       | 597       |
| I DD_ALL (LPSleep) | Supply current in low-power sleep mode |                         |                         | 100 kHz      | 14.3  | 23.1  | 55.1  | 105.7  | 201.5  | 27        | 58        | 130       |           | 279       | 590       |

1. Guaranteed by characterization results, unless otherwise specified.

Table 34. Current consumption in Stop 2 mode

| Symbol                     | Parameter                                   | Conditions                                      | Conditions   | TYP   | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   |    |
|----------------------------|---------------------------------------------|-------------------------------------------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|-----------|-----------|-----------|----|
| Symbol                     | Parameter                                   | -                                               | V DD         | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     | 85 °C     | 105 °C    | 125 °C    |    |
| I DD_ALL (Stop 2)          | Supply current in Stop 2 mode, RTC disabled | -                                               | 1.8 V        | 1     | 2.54  | 8.74  | 19.8   | 43.4   | 2.0       | 5.6       | 21.1      | 50.8      | 116.0     | µA |
| I DD_ALL (Stop 2)          | Supply current in Stop 2 mode, RTC disabled | -                                               | 2.4 V        | 1.02  | 2.59  | 8.89  | 20.2   | 44.3   | 2.1       | 5.8       | 21.6      | 52.3      | 119.6     | µA |
| I DD_ALL (Stop 2)          | Supply current in Stop 2 mode, RTC disabled | -                                               | 3 V          | 1.06  | 2.67  | 9.11  | 20.7   | 45.5   | 2.1       | 5.9       | 22.2      | 53.7      | 123.2     | µA |
| I DD_ALL (Stop 2)          | Supply current in Stop 2 mode, RTC disabled | -                                               | 3.6 V        | 1.23  | 2.88  | 9.56  | 21.6   | 47.3   | 2.3       | 6.1       | 23.0      | 55.8      | 127.9     | µA |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSI                              | 1.8 V        | 1.3   | 2.82  | 9.02  | 20.1   | 43.6   | 2.5       | 6.2       | 21.6      | 51.3      | 116.3     |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSI                              | 2.4 V        | 1.39  | 2.95  | 9.24  | 20.5   | 44.6   | 2.8       | 6.4       | 22.3      | 52.8      | 120.0     |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSI                              | 3 V          | 1.5   | 3.11  | 9.55  | 21.1   | 45.8   | 3.0       | 6.8       | 23.0      | 54.5      | 123.8     |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSI                              | 3.6 V        | 1.76  | 3.42  | 10.1  | 22.1   | 47.8   | 3.3       | 7.2       | 24.1      | 56.7      | 128.7     |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSE bypassed at 32768 Hz         | 1.8 V        | 1.36  | 2.9   | 9.1   | 20.1   | 43.7   | -         | -         | -         | -         | -         |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSE bypassed at 32768 Hz         | 2.4 V        | 1.48  | 3.09  | 9.44  | 20.8   | 45     | -         | -         | -         | -         | -         |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSE bypassed at 32768 Hz         | 3 V          | 1.83  | 3.67  | 10.4  | 22.3   | 47.3   | -         | -         | -         | -         | -         |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSE bypassed at 32768 Hz         | 3.6 V        | 3.58  | 6.17  | 13.9  | 26.6   | 53     | -         | -         | -         | -         | -         |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSE quartz (2) in low drive mode | 1.8 V        | 1.28  | 2.81  | 9.13  | 20.8   | -      | -         | -         | -         | -         | -         |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSE quartz (2) in low drive mode | 2.4 V        | 1.39  | 2.93  | 9.34  | 21.3   | -      | -         | -         | -         | -         | -         |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSE quartz (2) in low drive mode | 3 V          | 1.59  | 3.1   | 9.64  | 21.8   | -      | -         | -         | -         | -         | -         |    |
| I DD_ALL (Stop 2 with RTC) | Supply current in Stop 2 mode, RTC enabled  | RTC clocked by LSE quartz (2) in low drive mode | 3.6 V        | 1.86  | 3.45  | 10.2  | 22.8   | -      | -         | -         | -         | -         | -         |    |

<!-- image -->

Table 34. Current consumption in Stop 2 mode (continued)

| Symbol                       | Parameter                                | Conditions                                                 | Conditions   | TYP   | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | Unit   |
|------------------------------|------------------------------------------|------------------------------------------------------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|-----------|-----------|-----------|--------|
| Symbol                       | Parameter                                | -                                                          | V DD         | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     | 85 °C     | 105 °C    | 125 °C    | Unit   |
| I DD_ALL (wakeup from Stop2) | Supply current during wakeup from Stop 2 | Wakeup clock is MSI = 48 MHz, voltage Range 1. See (3) .   | 3 V          | 1.85  | -     | -     | -      | -      | -         | -         | -         | -         | -         |        |
| I DD_ALL (wakeup from Stop2) | mode                                     | Wakeup clock is MSI = 4 MHz, voltage Range 2. See (3) .    | 3 V          | 1.52  | -     | -     | -      | -      | -         | -         | -         | -         | -         | mA     |
| I DD_ALL (wakeup from Stop2) |                                          | Wakeup clock is HSI16 = 16 MHz, voltage Range 1. See (3) . | 3 V          | 1.54  | -     | -     | -      | -      | -         | -         | -         | -         | -         |        |

1. Guaranteed based on test during characterization, unless otherwise specified.
2. Based on characterization done with a 32.768 kHz crystal (MC306-G-06Q-32.768, manufacturer JFVNY) with two 6.8 pF loading capacitors.
3. Wakeup with code execution from Flash. Average value given for a typical wakeup time as specified in Table 41: Low-power mode wakeup timings .

<!-- image -->

Table 35. Current consumption in Stop 1 mode

| Symbol                       | Parameter                                  | Conditions                                              | Conditions   | TYP   | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | Unit   |
|------------------------------|--------------------------------------------|---------------------------------------------------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|-----------|-----------|-----------|--------|
| Symbol                       | Parameter                                  | -                                                       | V DD         | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     | 85 °C     | 105 °C    | 125 °C    | Unit   |
| I DD_ALL (Stop 1)            | Supply current in Stop 1 mode, RTCdisabled | -                                                       | 1.8 V        | 4.34  | 12.4  | 43.6  | 96.4   | 204    | 9.3       | 27.4      | 98.9      | 198.7     | 397.5     | µA     |
| I DD_ALL (Stop 1)            | Supply current in Stop 1 mode, RTCdisabled | -                                                       | 2.4 V        | 4.35  | 12.5  | 43.8  | 97     | 205    | 9.4       | 27.6      | 99.5      | 199.0     | 398.0     | µA     |
| I DD_ALL (Stop 1)            | Supply current in Stop 1 mode, RTCdisabled | -                                                       | 3 V          | 4.41  | 12.6  | 44.1  | 97.7   | 207    | 9.5       | 27.8      | 100.3     | 200.4     | 400.8     | µA     |
| I DD_ALL (Stop 1)            | Supply current in Stop 1 mode, RTCdisabled | -                                                       | 3.6 V        | 4.56  | 12.9  | 44.8  | 98.9   | 210    | 9.7       | 28.3      | 101.7     | 202.1     | 404.2     | µA     |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSI                                      | 1.8 V        | 4.63  | 12.7  | 43.9  | 96.8   | 205    | 9.9       | 28.0      | 99.5      | 198.9     | 397.8     |        |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSI                                      | 2.4 V        | 4.78  | 12.8  | 44.2  | 97.4   | 206    | 10.1      | 28.3      | 100.3     | 199.5     | 399.0     |        |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSI                                      | 3 V          | 4.93  | 13    | 44.6  | 98.1   | 207    | 10.4      | 28.7      | 101.2     | 200.9     | 401.9     |        |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSI                                      | 3.6 V        | 5.05  | 13.4  | 45.3  | 99.5   | 210    | 10.8      | 29.4      | 102.8     | 202.5     | 405.0     |        |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSE bypassed, at 32768 Hz                | 1.8 V        | 4.7   | 12.8  | 44    | 96.9   | 205    | -         | -         | -         | -         | -         | µA     |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSE bypassed, at 32768 Hz                | 2.4 V        | 4.95  | 13    | 44.4  | 97.6   | 206    | -         | -         | -         | -         | -         | µA     |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSE bypassed, at 32768 Hz                | 3 V          | 5.33  | 13.6  | 45.4  | 99.1   | 209    | -         | -         | -         | -         | -         | µA     |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             |                                                         | 3.6 V        | 6.91  | 16.1  | 48.8  | 103    | 216    | -         | -         | -         | -         | -         |        |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSE quartz (2) in low drive mode         | 1.8 V        | 4.76  | 12.3  | 43.7  | 99.1   | -      | -         | -         | -         | -         | -         |        |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSE quartz (2) in low drive mode         | 2.4 V        | 4.95  | 12.4  | 43.8  | 99.3   | -      | -         | -         | -         | -         | -         |        |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSE quartz (2) in low drive mode         | 3 V          | 5.1   | 12.6  | 44.1  | 99.6   | -      | -         | -         | -         | -         | -         |        |
| I DD_ALL (Stop 1 with RTC)   | Supply current in stop 1 mode,             | RTC clocked by LSE quartz (2) in low drive mode         | 3.6 V        | 5.65  | 13    | 44.8  | 101    | -      | -         | -         | -         | -         | -         |        |
| I DD_ALL (wakeup from Stop1) | Supply current during wakeup from Stop 1   | Wakeup clock MSI = 48 MHz, voltage Range 1. See (3) .   | 3 V          | 1.14  | -     | -     | -      | -      | -         | -         | -         | -         | -         |        |
| I DD_ALL (wakeup from Stop1) | Supply current during wakeup from Stop 1   | Wakeup clock MSI = 4 MHz, voltage Range 2. See (3) .    | 3 V          | 1.22  | -     | -     | -      | -      | -         | -         | -         | -         | -         | mA     |
| I DD_ALL (wakeup from Stop1) | Supply current during wakeup from Stop 1   | Wakeup clock HSI16 = 16 MHz, voltage Range 1. See (3) . | 3 V          | 1.20  | -     | -     | -      | -      | -         | -         | -         | -         | -         |        |

1. Guaranteed based on test during characterization, unless otherwise specified.

2. Based on characterization done with a 32.768 kHz crystal (MC306-G-06Q-32.768, manufacturer JFVNY) with two 6.8 pF loading capacitors.
3. Wakeup with code execution from Flash. Average value given for a typical wakeup time as specified in Table 41: Low-power mode wakeup timings .

<!-- image -->

Table 36. Current consumption in Stop 0

| Symbol            | Parameter                                  | Conditions   | TYP   | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   |    |
|-------------------|--------------------------------------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|-----------|-----------|-----------|----|
| Symbol            | Parameter                                  | V DD         | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     | 85 °C     | 105 °C    | 125 °C    |    |
| I DD_ALL (Stop 0) | Supply current in Stop 0 mode, RTCdisabled | 1.8 V        | 108   | 119   | 158   | 221    | 347    | 133       | 158       | 244       | 395       | 704       | µA |
| I DD_ALL (Stop 0) | Supply current in Stop 0 mode, RTCdisabled | 2.4 V        | 110   | 121   | 160   | 223    | 349    | 136       | 161       | 248       | 399       | 710       | µA |
| I DD_ALL (Stop 0) | Supply current in Stop 0 mode, RTCdisabled | 3 V          | 111   | 123   | 161   | 224    | 352    | 139       | 164       | 251       | 403       | 716       | µA |
| I DD_ALL (Stop 0) | Supply current in Stop 0 mode, RTCdisabled | 3.6 V        | 114   | 125   | 163   | 227    | 355    | 142       | 167       | 254       | 408       | 722 (2)   | µA |

1. Guaranteed by characterization results, unless otherwise specified.
2. Guaranteed by test in production.

<!-- image -->

Table 37. Current consumption in Standby mode

| Symbol   | Parameter   | Conditions                                          | Conditions   | TYP   | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   |
|----------|-------------|-----------------------------------------------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|-----------|-----------|-----------|
| Symbol   | Parameter   | -                                                   | V DD         | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     | 85 °C     | 105 °C    | 125 °C    |
|          |             | independent watchdog 2.4 V 3 V                      | 1.8 V        | 27.7  | 144   | 758   | 2 072  | 5 425  | 119       | 425       | 2866      | 7524      | 20510     |
|          |             | independent watchdog 2.4 V 3 V                      |              | 50.9  | 187   | 892   | 2 408  | 6 247  | 183       | 564       | 3383      | 8778      | 23768     |
|          |             | independent watchdog 2.4 V 3 V                      |              | 90.2  | 253   | 1 090 | 2 884  | 7 409  | 225       | 681       | 3912      | 10071     | 26976     |
|          |             | independent watchdog 2.4 V 3 V                      | 3.6 V        | 253   | 459   | 1 474 | 3 575  | 8 836  | 292       | 877       | 4638      | 11659     | 30758     |
|          |             | independent 2.4 V 3 V                               | 1.8 V        | 216   | -     | -     | -      | -      | -         | -         | -         | -         | -         |
|          |             |                                                     |              | 342   | -     | -     | -      | -      | -         | -         | -         | -         | -         |
|          |             |                                                     |              | 416   | -     | -     | -      | -      | -         | -         | -         | -         | -         |
|          |             |                                                     | 3.6 V        | 551   | -     | -     | -      | -      | -         | -         | -         | -         | -         |
|          |             | clocked by LSI, no independent watchdog 2.4 V 3 V   | 1.8 V        | 287   | 407   | 989   | 2 230  | 5 396  | 585       | 944       | 3344      | 7866      | 20504     |
|          |             | clocked by LSI, no independent watchdog 2.4 V 3 V   |              | 386   | 526   | 1 201 | 2 638  | 6 274  | 811       | 1230      | 4007      | 9246      | 23824     |
|          |             | clocked by LSI, no independent watchdog 2.4 V 3 V   |              | 513   | 679   | 1 478 | 3 167  | 7 414  | 1022      | 1521      | 4683      | 10671     | 27124     |
|          |             | clocked by LSI, no independent watchdog 2.4 V 3 V   | 3.6 V        | 771   | 978   | 1 963 | 3 992  | 9 039  | 1284      | 1924      | 5577      | 12383     | 30954 (2) |
|          |             | clocked by LSI, with independent watchdog 2.4 V 3 V | 1.8 V        | 342   | -     | -     | -      | -      | -         | -         | -         | -         | -         |
|          |             | clocked by LSI, with independent watchdog 2.4 V 3 V |              | 521   | -     | -     | -      | -      | -         | -         | -         | -         | -         |
|          |             | clocked by LSI, with independent watchdog 2.4 V 3 V |              | 655   | -     | -     | -      | -      | -         | -         | -         | -         | -         |
|          |             | clocked by LSI, with independent watchdog 2.4 V 3 V | 3.6 V        | 865   | -     | -     | -      | -      | -         | -         | -         | -         | -         |
|          |             | clocked by LSE at 32768Hz 2.4 V 3 V                 | 1.8 V        | 142   | 126   | 865   | 2 220  | 5 650  | -         | -         | -         | -         | -         |
|          |             | clocked by LSE at 32768Hz 2.4 V 3 V                 |              | 249   | 219   | 1 090 | 2 660  | 6 600  | -         | -         | -         | -         | -         |
|          |             | clocked by LSE at 32768Hz 2.4 V 3 V                 |              | 404   | 364   | 1 410 | 3 260  | 7 850  | -         | -         | -         | -         | -         |
|          |             | clocked by LSE at 32768Hz 2.4 V 3 V                 | 3.6 V        | 742   | 670   | 2 000 | 4 230  | 9 700  | -         | -         | -         | -         | -         |
|          |             | clocked by LSE low drive mode 1.8 V 2.4 V           |              | 281   | 423   | 1 046 | 2 410  | 5 700  | -         | -         | -         | -         | -         |
|          |             | clocked by LSE low drive mode 1.8 V 2.4 V           |              | 388   | 548   | 1 268 | 2 847  | 6 564  | -         | -         | -         | -         | -         |
|          |             | clocked by LSE low drive mode 1.8 V 2.4 V           | 3 V          | 535   | 715   | 1 565 | 3 420  | 7 694  | -         | -         | -         | -         | -         |
|          |             | clocked by LSE low drive mode 1.8 V 2.4 V           | 3.6 V        | 836   | 1 048 | 2 081 | 4 311  | 9 338  | -         | -         | -         | -         | -         |

<!-- image -->

Table 37. Current consumption in Standby mode (continued)

| Symbol                         | Parameter                                                         | Conditions                             | Conditions   | TYP   | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | Unit   |
|--------------------------------|-------------------------------------------------------------------|----------------------------------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|-----------|-----------|-----------|--------|
| Symbol                         | Parameter                                                         | -                                      | V DD         | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     | 85 °C     | 105 °C    | 125 °C    | Unit   |
| I DD_ALL (SRAM2) (4)           | Supply current to be added in Standby mode when SRAM2 is retained | -                                      | 1.8 V        | 173   | 349   | 1 009 | 2 158  | 4 542  | 249       | 527       | 1604      | 3402      | 6908      | nA     |
| I DD_ALL (SRAM2) (4)           | Supply current to be added in Standby mode when SRAM2 is retained | -                                      | 2.4 V        | 174   | 345   | 1 015 | 2 163  | 4 535  | 271       | 589       | 1623      | 3438      | 6924      | nA     |
| I DD_ALL (SRAM2) (4)           | Supply current to be added in Standby mode when SRAM2 is retained | -                                      | 3 V          | 178   | 350   | 1 019 | 2 148  | 4 419  | 277       | 594       | 1628      | 3467      | 6935      | nA     |
| I DD_ALL (SRAM2) (4)           | Supply current to be added in Standby mode when SRAM2 is retained | -                                      | 3.6 V        | 184   | 352   | 1 033 | 2 208  | 4 610  | 293       | 611       | 1631      | 3480      | 6948      | nA     |
| I DD_ALL (wakeup from Standby) | Supply current during wakeup from Standby mode                    | Wakeup clock is MSI = 4 MHz. See (5) . | 3 V          | 1.23  | -     | -     | -      | -      | -         | -         | -         | -         | -         | mA     |

1. Guaranteed by characterization results, unless otherwise specified.

2. Guaranteed by test in production.

3. Based on characterization done with a 32.768 kHz crystal (MC306-G-06Q-32.768, manufacturer JFVNY) with two 6.8 pF loading capacitors.
4. The supply current in Standby with SRAM2 mode is: I DD\_ALL (Standby) + I DD\_ALL (SRAM2). The supply current in Standby with RTC with SRAM2 mode is: I DD\_ALL (Standby + RTC) + I DD\_ALL (SRAM2).
5. Wakeup with code execution from Flash. Average value given for a typical wakeup time as specified in Table 41: Low-power mode wakeup timings .

Table 38. Current consumption in Shutdown mode

| Symbol   | Parameter                        | Conditions   | Conditions   | Conditions   |   TYP | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)      | MAX (1)   | Unit   |
|----------|----------------------------------|--------------|--------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|--------------|-----------|--------|
| Symbol   | Parameter                        | -            | V DD         | 25 °C        |    55 | °C    | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     | 85 °C 105 °C | 125 °C    | Unit   |
|          | Supply current                   | -            | 1.8 V        | 7.82         |   190 | 386   | 1 286 | 3 854  | 25.0   | 255       | 1721      | 5052         | 15543     |        |
|          | in Shutdown mode                 | -            | 2.4 V        | 23           |   229 | 485   | 1 517 | 4 431  | 34.9   | 270       | 2085      | 5878         | 17639     |        |
|          | (backup                          | -            | 3 V          | 44.3         |   290 | 634   | 1 878 | 5 310  | 70.1   | 345       | 2454      | 6755         | 19984     | nA     |
|          | registers retained) RTC disabled | -            | 3.6 V        | 212          |   397 | 977   | 2 516 | 6 656  | 119.1  | 496       | 2992      | 7939         | 22860     |        |

<!-- image -->

Table 38. Current consumption in Shutdown mode (continued)

| Symbol                          | Parameter                                         | Conditions                                      | Conditions   | TYP   | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | Unit   |
|---------------------------------|---------------------------------------------------|-------------------------------------------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|-----------|-----------|-----------|--------|
| Symbol                          | Parameter                                         | -                                               | V DD         | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     | 85 °C     | 105 °C    | 125 °C    | Unit   |
| I DD_ALL (Shutdown with RTC)    | Supply current in Shutdown mode (backup registers | RTC clocked by LSE bypassed at 32768 Hz         | 1.8 V        | 63    | 133   | 522   | 1 490  | 4 270  | -         | -         | -         | -         | -         |        |
| I DD_ALL (Shutdown with RTC)    | Supply current in Shutdown mode (backup registers | RTC clocked by LSE bypassed at 32768 Hz         | 2.4 V        | 165   | 253   | 710   | 1 830  | 4 980  | -         | -         | -         | -         | -         |        |
| I DD_ALL (Shutdown with RTC)    | Supply current in Shutdown mode (backup registers | RTC clocked by LSE bypassed at 32768 Hz         | 3 V          | 316   | 423   | 990   | 2 340  | 6 050  | -         | -         | -         | -         | -         |        |
| I DD_ALL (Shutdown with RTC)    | Supply current in Shutdown mode (backup registers | RTC clocked by LSE bypassed at 32768 Hz         | 3.6 V        | 649   | 787   | 1 530 | 3 220  | 7 710  | -         | -         | -         | -         | -         | nA     |
| I DD_ALL (Shutdown with RTC)    | retained) RTC enabled                             | RTC clocked by LSE quartz (2) in low drive mode | 1.8 V        | 203   | 293   | 700   | 1 675  | -      | -         | -         | -         | -         | -         | nA     |
| I DD_ALL (Shutdown with RTC)    | retained) RTC enabled                             | RTC clocked by LSE quartz (2) in low drive mode | 2.4 V        | 303   | 411   | 880   | 2 001  | -      | -         | -         | -         | -         | -         |        |
| I DD_ALL (Shutdown with RTC)    | retained) RTC enabled                             | RTC clocked by LSE quartz (2) in low drive mode | 3 V          | 448   | 567   | 1 136 | 2 479  | -      | -         | -         | -         | -         | -         |        |
| I DD_ALL (Shutdown with RTC)    | retained) RTC enabled                             | RTC clocked by LSE quartz (2) in low drive mode | 3.6 V        | 744   | 887   | 1 609 | 3 256  | -      | -         | -         | -         | -         | -         |        |
| I DD_ALL (wakeup from Shutdown) | Supply current during wakeup from Shutdown mode   | Wakeup clock is MSI = 4 MHz. See (3) .          | 3 V          | 0.780 | -     | -     | -      | -      | -         | -         | -         | -         | -         | mA     |

1. Guaranteed by characterization results, unless otherwise specified.

2. Based on characterization done with a 32.768 kHz crystal (MC306-G-06Q-32.768, manufacturer JFVNY) with two 6.8 pF loading capacitors.
3. Wakeup with code execution from Flash. Average value given for a typical wakeup time as specified in Table 41: Low-power mode wakeup timings .

<!-- image -->

Table 39. Current consumption in VBAT mode

| Symbol           | Parameter                    | Conditions                                          | Conditions   | TYP   | TYP   | TYP   | TYP    | TYP    | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   | MAX (1)   |    |
|------------------|------------------------------|-----------------------------------------------------|--------------|-------|-------|-------|--------|--------|-----------|-----------|-----------|-----------|-----------|----|
| Symbol           | Parameter                    | -                                                   | V BAT        | 25 °C | 55 °C | 85 °C | 105 °C | 125 °C | 25 °C     | 55 °C     | 85 °C     | 105 °C    | 125 °C    |    |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC disabled                                        | 1.8 V        | 2     | 12    | 66    | 193    | 540    | 5         | 30        | 165       | 482       | 1350      |    |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC disabled                                        | 2.4 V        | 1     | 12    | 73    | 217    | 600    | 6         | 30        | 182       | 542       | 1500      |    |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC disabled                                        | 3 V          | 5     | 16    | 92    | 266    | 731    | 12.5      | 40        | 230       | 665       | 1928      |    |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC disabled                                        | 3.6 V        | 6     | 30    | 161   | 459    | 1 269  | 15        | 75        | 402       | 1147      | 3173      |    |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC enabled and clocked by LSE bypassed at 32768 Hz | 1.8 V        | 154   | 175   | 247   | 430    | -      | -         | -         | -         | -         | -         |    |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC enabled and clocked by LSE bypassed at 32768 Hz | 2.4 V        | 228   | 246   | 335   | 542    | -      | -         | -         | -         | -         | -         | nA |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC enabled and clocked by LSE bypassed at 32768 Hz | 3 V          | 316   | 340   | 459   | 714    | -      | -         | -         | -         | -         | -         | nA |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC enabled and clocked by LSE bypassed at 32768 Hz | 3.6 V        | 419   | 462   | 684   | 1 140  | -      | -         | -         | -         | -         | -         |    |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC enabled and clocked by LSE quartz (2)           | 1.8 V        | 256   | 297   | 385   | 558    | 823    | -         | -         | -         | -         | -         |    |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC enabled and clocked by LSE quartz (2)           | 2.4 V        | 345   | 381   | 477   | 673    | 906    | -         | -         | -         | -         | -         |    |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC enabled and clocked by LSE quartz (2)           | 3 V          | 455   | 495   | 603   | 836    | 1 085  | -         | -         | -         | -         | -         |    |
| I DD_VBAT (VBAT) | Backup domain supply current | RTC enabled and clocked by LSE quartz (2)           | 3.6 V        | 591   | 642   | 824   | 1 207  | 1 733  | -         | -         | -         | -         | -         |    |

1. Guaranteed by characterization results, unless otherwise specified.

2. Based on characterization done with a 32.768 kHz crystal (MC306-G-06Q-32.768, manufacturer JFVNY) with two 6.8 pF loading capacitors.

Caution:

## I/O system current consumption

The current consumption of the I/O system has two components: static and dynamic.

## I/O static current consumption

All the I/Os used as inputs with pull-up generate current consumption when the pin is externally held low. The value of this current consumption can be simply computed by using the pull-up/pull-down resistors values given in Table 60: I/O static characteristics .

For the output pins, any external pull-down or external load must also be considered to estimate the current consumption.

Additional I/O current consumption is due to I/Os configured as inputs if an intermediate voltage level is externally applied. This current consumption is caused by the input Schmitt trigger circuits used to discriminate the input value. Unless this specific configuration is required by the application, this supply current consumption can be avoided by configuring these I/Os in analog mode. This is notably the case of ADC input pins which should be configured as analog inputs.

Any floating input pin can also settle to an intermediate voltage level or switch inadvertently, as a result of external electromagnetic noise. To avoid current consumption related to floating pins, they must either be configured in analog mode, or forced internally to a definite digital value. This can be done either by using pull-up/down resistors or by configuring the pins in output mode.

## I/O dynamic current consumption

In addition to the internal peripheral current consumption measured previously (see Table 40: Peripheral current consumption ), the I/Os used by an application also contribute to the current consumption. When an I/O pin switches, it uses the current from the I/O supply voltage to supply the I/O pin circuitry and to charge/discharge the capacitive load (internal or external) connected to the pin:

<!-- formula-not-decoded -->

where

I SW is the current sunk by a switching I/O to charge/discharge the capacitive load VDDIOx  is the I/O supply voltage f SW is the I/O switching frequency C is the total capacitance seen by the I/O pin: C = C INT + C EXT +   CS CS  is the PCB board capacitance including the pad pin.

The test pin is configured in push-pull output mode and is toggled by software at a fixed frequency.

<!-- image -->

## On-chip peripheral current consumption

The current consumption of the on-chip peripherals is given in Table 40 . The MCU is placed under the following conditions:

- All I/O pins are in Analog mode
- The given value is calculated by measuring the difference of the current consumptions:
- -when the peripheral is clocked on
- -when the peripheral is clocked off
- Ambient operating temperature and supply voltage conditions summarized in Table 19: Voltage characteristics
- The power consumption of the digital part of the on-chip peripherals is given in Table 40 . The power consumption of the analog part of the peripherals (where applicable) is indicated in each related section of the datasheet.

Table 40. Peripheral current consumption

| Peripheral   | Peripheral                   | Range 1   | Range 2   | Low-power run and sleep   | Unit   |
|--------------|------------------------------|-----------|-----------|---------------------------|--------|
|              | Bus Matrix (1)               | 3.2       | 2.9       | 3.1                       | µA/MHz |
|              | ADC independent clock domain | 0.4       | 0.1       | 0.2                       |        |
|              | ADC clock domain             | 2.1       | 1.9       | 1.9                       |        |
|              | CRC                          | 0.4       | 0.2       | 0.3                       |        |
|              | DMA1                         | 1.4       | 1.3       | 1.4                       |        |
|              | DMA2                         | 1.5       | 1.3       | 1.4                       |        |
|              | FLASH                        | 6.2       | 5.2       | 5.8                       |        |
|              | GPIOA (2)                    | 1.7       | 1.4       | 1.6                       |        |
|              | GPIOB (2) )                  | 1.6       | 1.3       | 1.6                       |        |
|              | GPIOC (2)                    | 1.7       | 1.5       | 1.6                       |        |
|              | GPIOD (2)                    | 1.8       | 1.6       | 1.7                       |        |
|              | GPIOE (2)                    | 1.7       | 1.6       | 1.6                       |        |
|              | GPIOH (2)                    | 0.6       | 0.6       | 0.5                       |        |
|              | QSPI                         | 7.0       | 5.8       | 7.3                       |        |
|              | RNG independent clock domain | 2.2       | N/A       | N/A                       |        |
|              | RNG clock domain             | 0.5       | N/A       | N/A                       |        |
|              | SRAM1                        | 0.8       | 0.9       | 0.7                       |        |
|              | SRAM2                        | 1.0       | 0.8       | 0.8                       |        |
|              | TSC                          | 1.6       | 1.3       | 1.3                       |        |
|              | AllAHB Peripherals           | 25.2      | 21.7      | 23.6                      |        |
|              | AHB to APB1 bridge (3)       | 0.9       | 0.7       | 0.9                       |        |
| APB1         |                              |           |           |                           |        |
| APB1         | CAN1                         | 4.1       | 3.2       | 3.9                       |        |
| APB1         | DAC1                         | 2.4       | 1.8       | 2.2                       |        |

<!-- image -->

176

Table 40. Peripheral current consumption (continued)

| Peripheral   | Peripheral                       |   Range 1 |   Range 2 | Low-power run and sleep   | Unit   |
|--------------|----------------------------------|-----------|-----------|---------------------------|--------|
| APB1         | RTCA                             |       1.7 |       1.1 | 2.1 0.8 1.8 0.6           | µA/MHz |
|              | CRS                              |       0.3 |       0.3 | 0.6                       |        |
|              | I2C1 independent clock domain    |       3.5 |       2.8 | 3.4                       |        |
|              | I2C1 clock domain                |       1.1 |       0.9 | 1.0                       |        |
|              | I2C2 independent clock domain    |       3.5 |       3   | 3.4                       |        |
|              | I2C2 clock domain                |       1.1 |       0.7 | 0.9                       |        |
|              | I2C3 independent clock domain    |       2.9 |       2.3 | 2.5                       |        |
|              | I2C3 clock domain                |       0.9 |       0.4 |                           |        |
|              | LPUART1 independent clock domain |       1.9 |       1.6 |                           |        |
|              | LPUART1 clock domain             |       0.6 |       0.6 |                           |        |
|              | LPTIM1 independent clock domain  |       2.9 |       2.4 | 2.8                       |        |
|              | LPTIM1 clock domain              |       0.8 |       0.4 | 0.7                       |        |
|              | LPTIM2 independent clock domain  |       3.1 |       2.7 | 3.9                       |        |
|              | LPTIM2 clock domain              |       0.8 |       0.7 | 0.8                       |        |
|              | OPAMP                            |       0.4 |       0.2 | 0.4                       |        |
|              | PWR                              |       0.4 |       0.1 | 0.4                       |        |
|              | SPI2                             |       1.8 |       1.6 | 1.6                       |        |
|              | SPI3                             |       1.7 |       1.3 | 1.6                       |        |
|              | SWPMI1 independent clock domain  |       1.9 |       1.6 | 1.9                       |        |
|              | SWPMI1 clock domain              |       0.9 |       0.7 | 0.8                       |        |
|              | TIM2                             |       6.2 |       5   | 5.9                       |        |
|              | TIM6                             |       1   |       0.6 | 0.9                       |        |
|              | TIM7                             |       1   |       0.6 | 0.6                       |        |
|              | USART2 independent clock domain  |       4.1 |       3.6 | 3.8                       |        |
|              | USART2 clock domain              |       1.3 |       0.9 | 1.1                       |        |
|              | USART3 independent clock domain  |       4.3 |       3.5 | 4.2                       |        |
|              | USART3 clock domain              |       1.5 |       1.1 | 1.3                       |        |
|              | WWDG                             |       0.5 |       0.5 | 0.5                       |        |
|              | All APB1 on                      |      45.4 |      35   | 47.8                      |        |
| APB2         | AHB to APB2 (4)                  |       1   |       0.9 | 0.9                       |        |

<!-- image -->

Table 40. Peripheral current consumption (continued)

| Peripheral   | Peripheral                      |   Range 1 |   Range 2 |   Low-power run and sleep | Unit   |
|--------------|---------------------------------|-----------|-----------|---------------------------|--------|
| APB2         | FW                              |       0.2 |       0.2 |                       0.2 | µA/MHz |
| APB2         | SAI1 independent clock domain   |       2.3 |       1.8 |                       1.9 | µA/MHz |
| APB2         | SAI1 clock domain               |       2.1 |       1.8 |                       2   | µA/MHz |
| APB2         | SDMMC1 independent clock domain |       4.7 |       3.9 |                       3.9 | µA/MHz |
| APB2         | SDMMC1 clock domain             |       2.5 |       1.9 |                       1.9 | µA/MHz |
| APB2         | SPI1                            |       1.8 |       1.6 |                       1.7 | µA/MHz |
| APB2         | SYSCFG/VREFBUF/COMP             |       0.6 |       0.5 |                       0.6 | µA/MHz |
| APB2         | TIM1                            |       8.1 |       6.5 |                       7.6 | µA/MHz |
| APB2         | TIM15                           |       3.7 |       3   |                       3.4 | µA/MHz |
| APB2         | TIM16                           |       2.7 |       2.1 |                       2.6 | µA/MHz |
| APB2         | USART1 independent clock domain |       4.8 |       4.2 |                       4.6 | µA/MHz |
| APB2         | USART1 clock domain             |       1.5 |       1.3 |                       1.7 | µA/MHz |
| All APB2 on  |                                 |      24.2 |      19.9 |                      22.6 | µA/MHz |
| ALL          | ALL                             |      94.8 |      76.5 |                      94   | µA/MHz |

1. The BusMatrix is automatically active when at least one master is ON (CPU, DMA).

2. The GPIOx (x= A…H) dynamic current consumption is approximately divided by a factor two versus this table values when the GPIO port is locked thanks to LCKK and LCKy bits in the GPIOx\_LCKR register. In order to save the full GPIOx current consumption, the GPIOx clock should be disabled in the RCC when all port I/Os are used in alternate function or analog mode (clock is only required to read or write into GPIO registers, and is not used in AF or analog modes).

3. The AHB to APB1 Bridge is automatically active when at least one peripheral is ON on the APB1.
4. The AHB to APB2 Bridge is automatically active when at least one peripheral is ON on the APB2.

## 6.3.6 Wakeup time from low-power modes and voltage scaling transition times

The wakeup times given in Table 41 are the latency between the event and the execution of the first user instruction.

The device goes in low-power mode after the WFE (Wait For Event) instruction.

Table 41. Low-power mode wakeup timings (1)

| Symbol      | Parameter                                                     | Conditions                                                                                                                |   Typ |   Max | Unit      |
|-------------|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|-------|-------|-----------|
| t WUSLEEP   | Wakeup time from Sleep mode to Run mode                       | -                                                                                                                         |     6 |   6   | Nb of CPU |
| t WULPSLEEP | Wakeup time from Low- power sleep mode to Low- power run mode | Wakeup in Flash with Flash in power-down during low-power sleep mode (SLEEP_PD=1 in FLASH_ACR) and with clock MSI = 2 MHz |     6 |   8.3 | cycles    |

<!-- image -->

176

Table 41. Low-power mode wakeup timings (1)  (continued)

| Symbol    | Parameter                                                    | Conditions                                     |                             |   Typ |   Max | Unit   |
|-----------|--------------------------------------------------------------|------------------------------------------------|-----------------------------|-------|-------|--------|
| t WUSTOP0 | Wake up time from Stop 0 mode to Run mode in Flash           | Range 1                                        | Wakeup clock MSI = 48 MHz   |  3.8  |  5.7  | µs     |
| t WUSTOP0 | Wake up time from Stop 0 mode to Run mode in Flash           | Range 1                                        | Wakeup clock HSI16 = 16 MHz |  4.1  |  6.9  | µs     |
| t WUSTOP0 | Wake up time from Stop 0 mode to Run mode in Flash           | Range 2                                        | Wakeup clock MSI = 24 MHz   |  4.07 |  6.2  | µs     |
| t WUSTOP0 | Wake up time from Stop 0 mode to Run mode in Flash           | Range 2                                        | Wakeup clock HSI16 = 16 MHz |  4.1  |  6.8  | µs     |
| t WUSTOP0 | Wake up time from Stop 0 mode to Run mode in Flash           | Range 2                                        | Wakeup clock MSI = 4 MHz    |  8.45 | 11.8  | µs     |
| t WUSTOP0 | Wake up time from Stop 0 mode to Run mode in SRAM1           | Range 1                                        | Wakeup clock MSI = 48 MHz   |  1.5  |  2.9  | µs     |
| t WUSTOP0 | Wake up time from Stop 0 mode to Run mode in SRAM1           | Range 1                                        | Wakeup clock HSI16 = 16 MHz |  2.4  |  2.76 | µs     |
| t WUSTOP0 | Wake up time from Stop 0 mode to Run mode in SRAM1           | Range 2                                        | Wakeup clock MSI = 24 MHz   |  2.4  |  3.48 | µs     |
| t WUSTOP0 | Wake up time from Stop 0 mode to Run mode in SRAM1           | Range 2                                        | Wakeup clock HSI16 = 16 MHz |  2.4  |  2.76 | µs     |
| t WUSTOP0 | Wake up time from Stop 0 mode to Run mode in SRAM1           | Range 2                                        | Wakeup clock MSI = 4 MHz    |  8.16 | 10.94 | µs     |
| t WUSTOP1 | Wake up time from Stop 1 mode to Run in Flash                | Range 1                                        | Wakeup clock MSI = 48 MHz   |  6.34 |  7.86 |        |
| t WUSTOP1 | Wake up time from Stop 1 mode to Run in Flash                | Range 1                                        | Wakeup clock HSI16 = 16 MHz |  6.84 |  8.23 |        |
| t WUSTOP1 | Wake up time from Stop 1 mode to Run in Flash                | Range 2                                        | Wakeup clock MSI = 24 MHz   |  6.74 |  8.1  |        |
| t WUSTOP1 | Wake up time from Stop 1 mode to Run in Flash                | Range 2                                        | Wakeup clock HSI16 = 16 MHz |  6.89 |  8.21 |        |
| t WUSTOP1 | Wake up time from Stop 1 mode to Run in Flash                | Range 2                                        | Wakeup clock MSI = 4 MHz    | 10.47 | 12.1  |        |
| t WUSTOP1 | Wake up time from Stop 1 mode to Run mode in SRAM1           | Range 1                                        | Wakeup clock MSI = 48 MHz   |  4.7  |  5.97 |        |
| t WUSTOP1 | Wake up time from Stop 1 mode to Run mode in SRAM1           | Range 1                                        | Wakeup clock HSI16 = 16 MHz |  5.9  |  6.92 |        |
| t WUSTOP1 | Wake up time from Stop 1 mode to Run mode in SRAM1           | Range 2                                        | Wakeup clock MSI = 24 MHz   |  5.4  |  6.51 | µs     |
| t WUSTOP1 | Wake up time from Stop 1 mode to Run mode in SRAM1           | Range 2                                        | Wakeup clock HSI16 = 16 MHz |  5.9  |  6.92 |        |
| t WUSTOP1 | Wake up time from Stop 1 mode to Run mode in SRAM1           | Range 2                                        | Wakeup clock MSI = 4 MHz    | 11.1  | 12.2  |        |
| t WUSTOP1 | Wake up time from Stop 1 mode to Low-power run mode in Flash | Regulator in low-power mode (LPR=1 in PWR_CR1) | Wakeup clock MSI = 2 MHz    | 16.4  | 17.73 |        |
| t WUSTOP1 | Wake up time from Stop 1 mode to Low-power run mode in SRAM1 | Regulator in low-power mode (LPR=1 in PWR_CR1) | Wakeup clock MSI = 2 MHz    | 17.3  | 18.82 |        |

<!-- image -->

Table 41. Low-power mode wakeup timings (1)  (continued)

| Symbol         | Parameter                                          | Conditions   | Conditions                  |    Typ |    Max | Unit   |
|----------------|----------------------------------------------------|--------------|-----------------------------|--------|--------|--------|
| t WUSTOP2      | Wake up time from Stop 2                           | Range 1      | Wakeup clock MSI = 48 MHz   |   8.02 |   9.24 | µs     |
| t WUSTOP2      |                                                    | Range 1      | Wakeup clock HSI16 = 16 MHz |   7.66 |   8.95 | µs     |
| t WUSTOP2      | mode to Run mode in                                | Range 2      | Wakeup clock MSI = 24 MHz   |   8.5  |   9.54 | µs     |
| t WUSTOP2      | Flash                                              | Range 2      | Wakeup clock HSI16 = 16 MHz |   7.75 |   8.95 | µs     |
| t WUSTOP2      |                                                    | Range 2      | Wakeup clock MSI = 4 MHz    |  12.06 |  13.16 | µs     |
| t WUSTOP2      | Wake up time from Stop 2 mode to Run mode in SRAM1 | Range 1      | Wakeup clock MSI = 48 MHz   |   5.45 |   6.79 | µs     |
| t WUSTOP2      |                                                    | Range 1      | Wakeup clock HSI16 = 16 MHz |   6.9  |   7.98 | µs     |
| t WUSTOP2      |                                                    | Range 2      | Wakeup clock MSI = 24 MHz   |   6.3  |   7.36 | µs     |
| t WUSTOP2      |                                                    | Range 2      | Wakeup clock HSI16 = 16 MHz |   6.9  |   7.9  | µs     |
| t WUSTOP2      |                                                    | Range 2      | Wakeup clock MSI = 4 MHz    |  13.1  |  13.31 | µs     |
| t WUSTBY       | Wakeup time from Standby                           | Range 1      | Wakeup clock MSI = 8 MHz    |  12.2  |  18.35 | µs     |
| t WUSTBY       | mode to Run mode                                   | Range 1      | Wakeup clock MSI = 4 MHz    |  19.14 |  25.8  | µs     |
| t WUSTBY SRAM2 | Wakeup time from Standby with SRAM2 to Run mode    | Range 1      | Wakeup clock MSI = 8 MHz    |  12.1  |  18.3  | µs     |
| t WUSTBY SRAM2 |                                                    | Range 1      | Wakeup clock MSI = 4 MHz    |  19.2  |  25.87 | µs     |
| t WUSHDN       | Wakeup time from Shutdown mode to Run mode         | Range 1      | Wakeup clock MSI = 4 MHz    | 261.5  | 315.7  | µs     |

1. Guaranteed by characterization results.

Table 42. Regulator modes transition times (1)

| Symbol    | Parameter                                                                   | Conditions               |   Typ |   Max | Unit   |
|-----------|-----------------------------------------------------------------------------|--------------------------|-------|-------|--------|
| t WULPRUN | Wakeup time from Low-power run mode to Run mode (2)                         | Code run with MSI 2 MHz  |     5 |     7 | µs     |
| t VOST    | Regulator transition time from Range 2 to Range 1 or Range 1 to Range 2 (3) | Code run with MSI 24 MHz |    20 |    40 | µs     |

1. Guaranteed by characterization results.

2. Time until REGLPF flag is cleared in PWR\_SR2.

3. Time until VOSF flag is cleared in PWR\_SR2.

Table 43. Wakeup time using USART/LPUART (1)

| Symbol               | Parameter                                                                                                                                      | Conditions                            | Typ   | Max     | Unit   |
|----------------------|------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|-------|---------|--------|
| t WUUSART t WULPUART | Wakeup time needed to calculate the maximum USART/LPUART baudrate allowing to wakeup up from stop mode when USART/LPUART clock source is HSI16 | Stop 0 mode Stop 1 mode and Stop mode | - -   | 1.7 8.5 | µs     |

1. Guaranteed by design.

<!-- image -->

176

## 6.3.7 External clock source characteristics

## High-speed external user clock generated from an external source

In bypass mode the HSE oscillator is switched off and the input pin is a standard GPIO.

The external clock signal has to respect the I/O characteristics in Section 6.3.14 . However, the recommended clock input waveform is shown in Figure 21: High-speed external clock source AC timing diagram .

Table 44. High-speed external user clock characteristics (1)

| Symbol              | Parameter                            | Conditions              | Min         | Typ   | Max         | Unit   |
|---------------------|--------------------------------------|-------------------------|-------------|-------|-------------|--------|
| f HSE_ext           | User external clock source frequency | Voltage scaling Range 1 | -           | 8     | 48          | MHz    |
| f HSE_ext           | User external clock source frequency | Voltage scaling Range 2 | -           | 8     | 26          | MHz    |
| V HSEH              | OSC_IN input pin high level voltage  | -                       | 0.7 V DDIOx | -     | V DDIOx     | V      |
| V HSEL              | OSC_IN input pin low level voltage   | -                       | V SS        | -     | 0.3 V DDIOx | V      |
| t w(HSEH) t w(HSEL) | OSC_IN high or low time              | Voltage scaling Range 1 | 7           | -     | -           | ns     |
| t w(HSEH) t w(HSEL) | OSC_IN high or low time              | Voltage scaling Range 2 | 18          | -     | -           | ns     |

1. Guaranteed by design.

Figure 21. High-speed external clock source AC timing diagram

<!-- image -->

<!-- image -->

<!-- image -->

## Low-speed external user clock generated from an external source

In bypass mode the LSE oscillator is switched off and the input pin is a standard GPIO.

The external clock signal has to respect the I/O characteristics in Section 6.3.14 . However, the recommended clock input waveform is shown in Figure 22 .

Table 45. Low-speed external user clock characteristics (1)

| Symbol              | Parameter                             | Conditions   | Min         | Typ    | Max         | Unit   |
|---------------------|---------------------------------------|--------------|-------------|--------|-------------|--------|
| f LSE_ext           | User external clock source frequency  | -            | -           | 32.768 | 1000        | kHz    |
| V LSEH              | OSC32_IN input pin high level voltage | -            | 0.7 V DDIOx | -      | V DDIOx     | V      |
| V LSEL              | OSC32_IN input pin low level voltage  | -            | V SS        | -      | 0.3 V DDIOx | V      |
| t w(LSEH) t w(LSEL) | OSC32_IN high or low time             | -            | 250         | -      | -           | ns     |

1. Guaranteed by design.

Figure 22. Low-speed external clock source AC timing diagram

<!-- image -->

176

## High-speed external clock generated from a crystal/ceramic resonator

The high-speed external (HSE) clock can be supplied with a 4 to 48 MHz crystal/ceramic resonator oscillator. All the information given in this paragraph are based on design simulation results obtained with typical external components specified in Table 46 . In the application, the resonator and the load capacitors have to be placed as close as possible to the oscillator pins in order to minimize output distortion and startup stabilization time. Refer to the crystal resonator manufacturer for more details on the resonator characteristics (frequency, package, accuracy).

Table 46. HSE oscillator characteristics (1)

| Symbol        | Parameter                                 | Conditions (2)                            | Min   | Typ   | Max   | Unit   |
|---------------|-------------------------------------------|-------------------------------------------|-------|-------|-------|--------|
| f OSC_IN      | Oscillator frequency                      | -                                         | 4     | 8     | 48    | MHz    |
| R F           | Feedback resistor                         | -                                         | -     | 200   | -     | k Ω    |
| I DD(HSE)     |                                           | During startup (3)                        | -     | -     | 5.5   |        |
| I DD(HSE)     |                                           | V DD = 3 V, Rm = 30 Ω , CL = 10 pF@8 MHz  | -     | 0.44  | -     |        |
| I DD(HSE)     |                                           | V DD = 3 V, Rm = 45 Ω , CL = 10 pF@8 MHz  | -     | 0.45  | -     |        |
| I DD(HSE)     | HSE current consumption                   | V DD = 3 V, Rm = 30 Ω , CL = 5 pF@48 MHz  | -     | 0.68  | -     | mA     |
| I DD(HSE)     |                                           | V DD = 3 V, Rm = 30 Ω , CL = 10 pF@48 MHz | -     | 0.94  | -     |        |
| I DD(HSE)     |                                           | V DD = 3 V, Rm = 30 Ω , CL = 20 pF@48 MHz | -     | 1.77  | -     |        |
| G m           | Maximum critical crystal transconductance | Startup                                   | -     | -     | 1.5   | mA/V   |
| t SU(HSE) (4) | Startup time                              | V DD is stabilized                        | -     | 2     | -     | ms     |

1. Guaranteed by design.

2. Resonator characteristics given by the crystal/ceramic resonator manufacturer.

3. This consumption level occurs during the first 2/3 of the t SU(HSE)  startup time

4. t SU(HSE)  is the startup time measured from the moment it is enabled (by software) to a stabilized 8 MHz oscillation is reached. This value is measured for a standard crystal resonator and it can vary significantly with the crystal manufacturer

For C L1  and C L2 , it is recommended to use high-quality external ceramic capacitors in the 5 pF to 20 pF range (typ.), designed for high-frequency applications, and selected to match the requirements of the crystal or resonator (see Figure 23 ). C L1  and C L2 are usually the same size. The crystal manufacturer typically specifies a load capacitance which is the series combination of C L1  and C L2 . PCB and MCU pin capacitance must be included (10 pF can be used as a rough estimate of the combined pin and board capacitance) when sizing CL1  and C L2 .

<!-- image -->

Note:

For information on selecting the crystal, refer to the application note AN2867 'Oscillator design guide for ST microcontrollers' available from the ST website www.st.com.

Figure 23. Typical application with an 8 MHz crystal

<!-- image -->

## Low-speed external clock generated from a crystal resonator

The low-speed external (LSE) clock can be supplied with a 32.768 kHz crystal resonator oscillator. All the information given in this paragraph are based on design simulation results obtained with typical external components specified in Table 47 . In the application, the resonator and the load capacitors have to be placed as close as possible to the oscillator pins in order to minimize output distortion and startup stabilization time. Refer to the crystal resonator manufacturer for more details on the resonator characteristics (frequency, package, accuracy).

Table 47. LSE oscillator characteristics (f LSE = 32.768 kHz) (1)

| Symbol        | Parameter                   | Conditions (2)                                | Min   | Typ   | Max   | Unit   |
|---------------|-----------------------------|-----------------------------------------------|-------|-------|-------|--------|
| I DD(LSE)     | LSE current consumption     | LSEDRV[1:0] = 00 Low drive capability         | -     | 250   | -     | nA     |
| I DD(LSE)     | LSE current consumption     | LSEDRV[1:0] = 01 Medium low drive capability  | -     | 315   | -     | nA     |
| I DD(LSE)     | LSE current consumption     | LSEDRV[1:0] = 10 Medium high drive capability | -     | 500   | -     | nA     |
| I DD(LSE)     | LSE current consumption     | LSEDRV[1:0] = 11 High drive capability        | -     | 630   | -     | nA     |
| Gm critmax    | Maximum critical crystal gm | LSEDRV[1:0] = 00 Low drive capability         | -     | -     | 0.5   | µA/V   |
| Gm critmax    | Maximum critical crystal gm | LSEDRV[1:0] = 01 Medium low drive capability  | -     | -     | 0.75  | µA/V   |
| Gm critmax    | Maximum critical crystal gm | LSEDRV[1:0] = 10 Medium high drive capability | -     | -     | 1.7   | µA/V   |
| Gm critmax    | Maximum critical crystal gm | LSEDRV[1:0] = 11 High drive capability        | -     | -     | 2.7   | µA/V   |
| t SU(LSE) (3) | Startup time                | V DD is stabilized                            | -     | 2     | -     | s      |

<!-- image -->

176

1. Guaranteed by design.
2. Refer to the note and caution paragraphs below the table, and to the application note AN2867 'Oscillator design guide for ST microcontrollers'.
3. t SU(LSE)  is the startup time measured from the moment it is enabled (by software) to a stabilized 32.768 kHz oscillation is reached. This value is measured for a standard crystal and it can vary significantly with the crystal manufacturer

Note: For information on selecting the crystal, refer to the application note AN2867 'Oscillator design guide for ST microcontrollers' available from the ST website www.st.com.

Figure 24. Typical application with a 32.768 kHz crystal

<!-- image -->

Note: An external resistor is not required between OSC32\_IN and OSC32\_OUT and it is forbidden to add one.

<!-- image -->

## 6.3.8 Internal clock source characteristics

The parameters given in Table 48 are derived from tests performed under ambient temperature and supply voltage conditions summarized in Table 22: General operating conditions . The provided curves are characterization results, not tested in production.

## High-speed internal (HSI16) RC oscillator

Table 48. HSI16 oscillator characteristics (1)

| Symbol             | Parameter                                         | Conditions                            | Min   | Typ   |    Max | Unit   |
|--------------------|---------------------------------------------------|---------------------------------------|-------|-------|--------|--------|
| f HSI16            | HSI16 Frequency                                   | V DD =3.0 V, T A =30 °C               | 15.88 | -     |  16.08 | MHz    |
| TRIM               | HSI16 user trimming step                          | Trimming code is not a multiple of 64 | 0.2   | 0.3   |   0.4  | %      |
| TRIM               | HSI16 user trimming step                          | Trimming code is a multiple of 64     | -4    | -6    |  -8    | %      |
| DuCy(HSI16) (2)    | Duty Cycle                                        | -                                     | 45    | -     |  55    | %      |
| ∆ Temp (HSI16)     | HSI16 oscillator frequency drift over temperature | T A = 0 to 85 °C                      | -1    | -     |   1    | %      |
| ∆ Temp (HSI16)     | HSI16 oscillator frequency drift over temperature | T A = -40 to 125 °C                   | -2    | -     |   1.5  | %      |
| ∆ VDD (HSI16)      | HSI16 oscillator frequency drift over V DD        | V DD =1.62 V to 3.6 V                 | -0.1  | -     |   0.05 | %      |
| t su (HSI16) (2)   | HSI16 oscillator start-up time                    | -                                     | -     | 0.8   |   1.2  | μ s    |
| t stab (HSI16) (2) | HSI16 oscillator stabilization time               | -                                     | -     | 3     |   5    | μ s    |
| I DD (HSI16) (2)   | HSI16 oscillator power consumption                | -                                     | -     | 155   | 190    | μ A    |

1. Guaranteed by characterization results.

2. Guaranteed by design.

<!-- image -->

176

Figure 25. HSI16 frequency versus temperature

<!-- image -->

<!-- image -->

## Multi-speed internal (MSI) RC oscillator

## Table 49. MSI oscillator characteristics (1)

| Symbol           | Parameter                                     | Conditions     |                     | Min   | Typ     | Max   | Unit   |
|------------------|-----------------------------------------------|----------------|---------------------|-------|---------|-------|--------|
| f MSI            | MSI frequency after factory calibration, done | MSI mode       | Range 0             | 98.7  | 100     | 101.3 | kHz    |
|                  |                                               |                | Range 1             | 197.4 | 200     | 202.6 | kHz    |
|                  |                                               |                | Range 2             | 394.8 | 400     | 405.2 | kHz    |
|                  |                                               |                | Range 3             | 789.6 | 800     | 810.4 | kHz    |
|                  |                                               |                | Range 4             | 0.987 | 1       | 1.013 |        |
|                  |                                               |                | Range 5             | 1.974 | 2       | 2.026 |        |
|                  |                                               |                | Range 6             | 3.948 | 4       | 4.052 |        |
|                  |                                               |                | Range 7             | 7.896 | 8       | 8.104 | MHz    |
|                  |                                               |                | Range 8             | 15.79 | 16      | 16.21 |        |
|                  |                                               |                | Range 9             | 23.69 | 24      | 24.31 |        |
|                  |                                               |                | Range 10            | 31.58 | 32      | 32.42 |        |
|                  |                                               |                | Range 11            | 47.38 | 48      | 48.62 |        |
|                  | V DD =3 V and                                 |                | Range 0             | -     | 98.304  | -     | kHz    |
|                  | =30 °C                                        |                | Range 1             | -     | 196.608 | -     | kHz    |
|                  |                                               |                | Range 2             | -     | 393.216 | -     | kHz    |
|                  |                                               |                | Range 3             | -     | 786.432 | -     | kHz    |
|                  |                                               |                | Range 4             | -     | 1.016   | -     | kHz    |
|                  |                                               | PLL mode XTAL= | Range 5             | -     | 1.999   | -     | kHz    |
|                  |                                               | 32.768 kHz     | Range 6             | -     | 3.998   | -     | kHz    |
|                  |                                               |                | Range 7             | -     | 7.995   | -     | MHz    |
|                  |                                               |                | Range 8             | -     | 15.991  | -     | kHz    |
|                  |                                               |                | Range 9             | -     | 23.986  | -     | kHz    |
|                  |                                               |                | Range 10            | -     | 32.014  | -     | kHz    |
|                  |                                               |                | Range 11            | -     | 48.005  | -     | kHz    |
| ∆ TEMP (MSI) (2) | MSI oscillator                                | MSI mode       | T A = -0 to 85 °C   | -3.5  | -       | 3     | %      |
| ∆ TEMP (MSI) (2) | frequency drift over temperature              |                | T A = -40 to 125 °C | -8    | -       | 6     | %      |

<!-- image -->

176

Table 49. MSI oscillator characteristics (1)  (continued)

| Symbol                    | Parameter                         | Conditions        | Conditions               | Conditions               | Min   | Typ   | Max     | Unit   |
|---------------------------|-----------------------------------|-------------------|--------------------------|--------------------------|-------|-------|---------|--------|
| ∆ VDD (MSI) (2)           | MSI oscillator frequency drift    |                   | Range 0 to 3             | V DD =1.62 V to 3.6 V    | -1.2  | -     | 0.5 0.7 | %      |
| ∆ VDD (MSI) (2)           |                                   |                   | Range 0 to 3             | V DD =2.4 V to 3.6 V     | -0.5  | -     | 0.5 0.7 | %      |
| ∆ VDD (MSI) (2)           |                                   |                   | Range 4 to 7             | V DD =1.62 V to 3.6 V    | -2.5  | -     |         | %      |
| ∆ VDD (MSI) (2)           | over V DD (reference is 3 V)      |                   | Range 4 to 7             | V DD =2.4 V to 3.6 V     | -0.8  | -     |         | %      |
| ∆ VDD (MSI) (2)           |                                   |                   | Range 8 to 11            | V DD =1.62 V to 3.6 V    | -5    | -     | 1       | %      |
| ∆ VDD (MSI) (2)           |                                   |                   | Range 8 to 11            | V DD =2.4 V to 3.6 V     | -1.6  | -     | 1       | %      |
| ∆ F SAMPLING (MSI) (2)(4) | Frequency variation in            |                   | T A = -40 to 85 °C       | T A = -40 to 85 °C       | -     | 1     | 2       | %      |
| ∆ F SAMPLING (MSI) (2)(4) | sampling mode (3)                 |                   | mode T A = -40 to 125 °C | mode T A = -40 to 125 °C | -     | 2     | 4       | %      |
| CC jitter(MSI) (4)        | RMS cycle-to- cycle jitter        | PLL mode Range 11 | PLL mode Range 11        | -                        | -     | 60    | -       | ps     |
| P jitter(MSI) (4)         | RMS Period jitter                 | PLL mode Range 11 | PLL mode Range 11        | -                        | -     | 50    | -       | ps     |
| t SU (MSI) (4)            | MSI oscillator start-up time      | Range 0           | Range 0                  | -                        | -     | 10    | 20      | us     |
| t SU (MSI) (4)            |                                   | Range 1           | Range 1                  | -                        | -     | 5     | 10      | us     |
| t SU (MSI) (4)            |                                   | Range 2           | Range 2                  | -                        | -     | 4     | 8       | us     |
| t SU (MSI) (4)            |                                   | Range 3           | Range 3                  | -                        | -     | 3     | 7       | us     |
| t SU (MSI) (4)            |                                   | Range 4 to 7      | Range 4 to 7             | -                        | -     | 3     | 6       | us     |
| t SU (MSI) (4)            |                                   | Range 8 to 11     | Range 8 to 11            | -                        | -     | 2.5   | 6       | us     |
| (4)                       | MSI oscillator stabilization time |                   | 10 %of final frequency   | -                        | -     | 0.25  | 0.5     | ms     |
| (4)                       |                                   |                   | 5 %of final frequency    | -                        | -     | 0.5   | 1.25    | ms     |
| (4)                       |                                   |                   | 1 %of final frequency    | -                        | -     | -     | 2.5     | ms     |

<!-- image -->

[MA]

256

128

64

32

16

8

4

2

1

0.5

0.1

Figure 26. Typical current consumption versus MSI frequency

- Range 0 to 3

- Range 4 to 7 -

- Range 8 to 11

100KHz

16MHz

Table 49. MSI oscillator characteristics (1)  (continued)

| Symbol         | Parameter                        | Conditions       | Conditions   | Conditions   | Min   |   Typ |   Max | Unit   |
|----------------|----------------------------------|------------------|--------------|--------------|-------|-------|-------|--------|
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 0      | -            | -     |   0.6 |   1   | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 1      | -            | -     |   0.8 |   1.2 | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 2      | -            | -     |   1.2 |   1.7 | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 3      | -            | -     |   1.9 |   2.5 | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 4      | -            | -     |   4.7 |   6   | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 5      | -            | -     |   6.5 |   9   | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 6      | -            | -     |  11   |  15   | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 7      | -            | -     |  18.5 |  25   | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 8      | -            | -     |  62   |  80   | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 9      | -            | -     |  85   | 110   | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 10     | -            | -     | 110   | 130   | µA     |
| I DD (MSI) (4) | MSI oscillator power consumption | MSI and PLL mode | Range 11     | -            | -     | 155   | 190   | µA     |

1. Guaranteed by characterization results.
2. This is a deviation for an individual part once the initial frequency has been measured.
3. Sampling mode means Low-power run/Low-power sleep modes with Temperature sensor disable.
4. Guaranteed by design.

<!-- image -->

<!-- image -->

48MHz

Figure 26. Typical current consumption versus MSI frequency

176

## High-speed internal 48 MHz (HSI48) RC oscillator

Table 50. HSI48 oscillator characteristics (1)

| Symbol             | Parameter                                                              | Conditions                                  | Min    | Typ         | Max      | Unit   |
|--------------------|------------------------------------------------------------------------|---------------------------------------------|--------|-------------|----------|--------|
| f HSI48            | HSI48 Frequency                                                        | V DD =3.0V, T A =30°C                       | -      | 48          | -        | MHz    |
| TRIM               | HSI48 user trimming step                                               | -                                           | -      | 0.11 (2)    | 0.18 (2) | %      |
| USER TRIM COVERAGE | HSI48 user trimming coverage                                           | ±32 steps                                   | ±3 (3) | ±3.5 (3)    | -        | %      |
| DuCy(HSI48)        | Duty Cycle                                                             | -                                           | 45 (2) | -           | 55 (2)   | %      |
| ACC HSI48_REL      | Accuracy of the HSI48 oscillator over temperature (factory calibrated) | V DD = 3.0 V to 3.6 V, T A = -15 to 85 °C   | -      | -           | ±3 (3)   | %      |
| ACC HSI48_REL      | Accuracy of the HSI48 oscillator over temperature (factory calibrated) | V DD = 1.65 V to 3.6 V, T A = -40 to 125 °C | -      | -           | ±4.5 (3) | %      |
| D VDD (HSI48)      | HSI48 oscillator frequency drift with V DD                             | V DD = 3 V to 3.6 V                         | -      | 0.025 (3)   | 0.05 (3) | %      |
| D VDD (HSI48)      | HSI48 oscillator frequency drift with V DD                             | V DD = 1.65 V to 3.6 V                      | -      | 0.05 (3)    | 0.1 (3)  | %      |
| t su (HSI48)       | HSI48 oscillator start-up time                                         | -                                           | -      | 2.5 (2)     | 6 (2)    | μ s    |
| I DD (HSI48)       | HSI48 oscillator power consumption                                     | -                                           | -      | 340 (2)     | 380 (2)  | μ A    |
| N T jitter         | Next transition jitter Accumulated jitter on 28 cycles (4)             | -                                           | -      | +/-0.15 (2) | -        | ns     |
| P T jitter         | Paired transition jitter Accumulated jitter on 56 cycles (4)           | -                                           | -      | +/-0.25 (2) | -        | ns     |

1. VDD  = 3 V, T A  = -40 to 125°C unless otherwise specified.

2. Guaranteed by design.

3. Guaranteed by characterization results.
4. Jitter measurement are performed without clock source activated in parallel.

<!-- image -->

Figure 27. HSI48 frequency versus temperature

<!-- image -->

## Low-speed internal (LSI) RC oscillator

Table 51. LSI oscillator characteristics (1)

| Symbol           | Parameter                         | Conditions                                | Min   | Typ   |    Max | Unit   |
|------------------|-----------------------------------|-------------------------------------------|-------|-------|--------|--------|
| f LSI            | LSI Frequency                     | V DD = 3.0 V, T A = 30 °C                 | 31.04 | -     |  32.96 | kHz    |
| f LSI            | LSI Frequency                     | V DD = 1.62 to 3.6 V, T A = -40 to 125 °C | 29.5  | -     |  34    | kHz    |
| t SU (LSI) (2)   | LSI oscillator start- up time     | -                                         | -     | 80    | 130    | μ s    |
| t STAB (LSI) (2) | LSI oscillator stabilization time | 5% of final frequency                     | -     | 125   | 180    | μ s    |
| I DD (LSI) (2)   | LSI oscillator power consumption  | -                                         | -     | 110   | 180    | nA     |

1. Guaranteed by characterization results.

2. Guaranteed by design.

## 6.3.9 PLL characteristics

The parameters given in Table 52 are derived from tests performed under temperature and VDD  supply voltage conditions summarized in Table 22: General operating conditions .

Table 52. PLL, PLLSAI1 characteristics (1)

| Symbol   | Parameter                  | Conditions   |   Min | Typ   |   Max | Unit   |
|----------|----------------------------|--------------|-------|-------|-------|--------|
| f PLL_IN | PLL input clock (2)        | -            |     4 | -     |    16 | MHz    |
| f PLL_IN | PLL input clock duty cycle | -            |    45 | -     |    55 | %      |

<!-- image -->

176

Table 52. PLL, PLLSAI1 characteristics (1)  (continued)

| Symbol      | Parameter                         | Conditions              | Min    | Typ   | Max   | Unit   |
|-------------|-----------------------------------|-------------------------|--------|-------|-------|--------|
| f PLL_P_OUT | PLL multiplier output clock P     | Voltage scaling Range 1 | 3.0968 | -     | 80    | MHz    |
| f PLL_P_OUT |                                   | Voltage scaling Range 2 | 3.0968 | -     | 26    | MHz    |
| f PLL_Q_OUT | PLL multiplier output clock Q     | Voltage scaling Range 1 | 12     | -     | 80    | MHz    |
| f PLL_Q_OUT |                                   | Voltage scaling Range 2 | 12     | -     | 26    | MHz    |
| f PLL_R_OUT | PLL multiplier output clock R     | Voltage scaling Range 1 | 12     | -     | 80    | MHz    |
| f PLL_R_OUT |                                   | Voltage scaling Range 2 | 12     | -     | 26    | MHz    |
| f VCO_OUT   | PLL VCO output                    | Voltage scaling Range 1 | 96     | -     | 344   | MHz    |
| f VCO_OUT   | PLL VCO output                    | Voltage scaling Range 2 | 96     | -     | 128   | MHz    |
| t LOCK      | PLL lock time                     | -                       | -      | 15    | 40    | μ s    |
| Jitter      | RMS cycle-to-cycle jitter         | System clock 80 MHz     | -      | 40    | -     | ±ps    |
| Jitter      | RMS period jitter                 | System clock 80 MHz     | -      | 30    | -     | ±ps    |
| I DD (PLL)  | PLL power consumption on V DD (1) | VCO freq = 96 MHz       | -      | 200   | 260   | μ A    |
| I DD (PLL)  | PLL power consumption on V DD (1) | VCO freq = 192 MHz      | -      | 300   | 380   | μ A    |
| I DD (PLL)  | PLL power consumption on V DD (1) | VCO freq = 344 MHz      | -      | 520   | 650   | μ A    |

1. Guaranteed by design.

2. Take care of using the appropriate division factor M to obtain the specified PLL input clock values. The M factor is shared between the 2 PLLs.

<!-- image -->

## 6.3.10 Flash memory characteristics

Table 53. Flash memory characteristics (1)

| Symbol      | Parameter                                 | Conditions         | Typ            | Max   | Unit   |
|-------------|-------------------------------------------|--------------------|----------------|-------|--------|
| t prog      | 64-bit programming time                   | -                  | 81.69          | 90.76 | µs     |
| t prog_row  | one row (32 double word) programming time | normal programming | 2.61           | 2.90  | ms     |
| t prog_row  | one row (32 double word) programming time | fast programming   | 1.91           | 2.12  | ms     |
| t prog_page | one page (2 Kbyte) programming time       | normal programming | 20.91          | 23.24 | ms     |
| t prog_page | one page (2 Kbyte) programming time       | fast programming   | 15.29          | 16.98 | ms     |
| t ERASE     | Page (2 KB) erase time                    | -                  | 22.02          | 24.47 | ms     |
| t prog_bank | one bank (512 Kbyte) programming time     | normal programming | 5.35           | 5.95  | s      |
| t prog_bank | one bank (512 Kbyte) programming time     | fast programming   | 3.91           | 4.35  | s      |
| t ME        | Mass erase time (one or two banks)        | -                  | 22.13          | 24.59 | ms     |
| I DD        | Average consumption from V DD             | Write mode         | 3.4            | -     | mA     |
| I DD        | Average consumption from V DD             | Erase mode         | 3.4            | -     | mA     |
| I DD        | Maximum current (peak)                    | Write mode         | 7 (for 2 μ s)  | -     | mA     |
| I DD        | Maximum current (peak)                    | Erase mode         | 7 (for 41 μ s) | -     | mA     |

1. Guaranteed by design.

Table 54. Flash memory endurance and data retention

| Symbol   | Parameter      | Conditions                     |   Min (1) | Unit    |
|----------|----------------|--------------------------------|-----------|---------|
| N END    | Endurance      | T A = -40 to +105 °C           |        10 | kcycles |
| t RET    | Data retention | 1 kcycle (2) at T A = 85 °C    |        30 | Years   |
| t RET    | Data retention | 1 kcycle (2) at T A = 105 °C   |        15 | Years   |
| t RET    | Data retention | 1 kcycle (2) at T A = 125 °C   |         7 | Years   |
| t RET    | Data retention | 10 kcycles (2) at T A = 55 °C  |        30 | Years   |
| t RET    | Data retention | 10 kcycles (2) at T A = 85 °C  |        15 | Years   |
| t RET    | Data retention | 10 kcycles (2) at T A = 105 °C |        10 | Years   |

1. Guaranteed by characterization results.

2. Cycling performed over the whole temperature range.

<!-- image -->

176

## 6.3.11 EMC characteristics

Susceptibility tests are performed on a sample basis during device characterization.

## Functional EMS (electromagnetic susceptibility)

While a simple application is executed on the device (toggling 2 LEDs through I/O ports). the device is stressed by two electromagnetic events until a failure occurs. The failure is indicated by the LEDs:

- Electrostatic discharge (ESD) (positive and negative) is applied to all device pins until a functional disturbance occurs. This test is compliant with the IEC 61000-4-2 standard.
- FTB : A Burst of Fast Transient voltage (positive and negative) is applied to V DD  and VSS  through a 100 pF capacitor, until a functional disturbance occurs. This test is compliant with the IEC 61000-4-4 standard.

A device reset allows normal operations to be resumed.

The test results are given in Table 55 . They are based on the EMS levels and classes defined in application note AN1709.

Table 55. EMS characteristics

| Symbol   | Parameter                                                                                                                 | Conditions                                                               | Level/ Class   |
|----------|---------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|----------------|
| V FESD   | Voltage limits to be applied on any I/O pin to induce a functional disturbance                                            | V DD = 3.3 V, T A = +25 °C, f HCLK = 80 MHz, conforming to IEC 61000-4-2 | 3B             |
| V EFTB   | Fast transient voltage burst limits to be applied through 100 pF on V DD and V SS pins to induce a functional disturbance | V DD = 3.3 V, T A = +25 °C, f HCLK = 80 MHz, conforming to IEC 61000-4-4 | 5A             |

## Designing hardened software to avoid noise problems

EMC characterization and optimization are performed at component level with a typical application environment and simplified MCU software. It should be noted that good EMC performance is highly dependent on the user application and the software in particular.

Therefore it is recommended that the user applies EMC software optimization and prequalification tests in relation with the EMC level requested for his application.

## Software recommendations

The software flowchart must include the management of runaway conditions such as:

- Corrupted program counter
- Unexpected reset
- Critical Data corruption (control registers...)

<!-- image -->

<!-- image -->

## Prequalification trials

Most of the common failures (unexpected reset and program counter corruption) can be reproduced by manually forcing a low state on the NRST pin or the Oscillator pins for 1 second.

To complete these trials, ESD stress can be applied directly on the device, over the range of specification values. When unexpected behavior is detected, the software can be hardened to prevent unrecoverable errors occurring (see application note AN1015).

## Electromagnetic Interference (EMI)

The electromagnetic field emitted by the device are monitored while a simple application is executed (toggling 2 LEDs through the I/O ports). This emission test is compliant with IEC 61967-2 standard which specifies the test board and the pin loading.

Table 56. EMI characteristics

| Symbol   | Parameter   | Conditions                                                            | Monitored frequency band   |   Max vs. [f HSE /f HCLK ] 8 MHz/ 80 MHz | Unit   |
|----------|-------------|-----------------------------------------------------------------------|----------------------------|------------------------------------------|--------|
| S EMI    | Peak level  | V DD = 3.6 V, T A = 25 °C, LQFP100 package compliant with IEC 61967-2 | 0.1 MHz to 30 MHz          |                                     -8   | dBµV   |
| S EMI    | Peak level  | V DD = 3.6 V, T A = 25 °C, LQFP100 package compliant with IEC 61967-2 | 30 MHz to 130 MHz          |                                      2   | dBµV   |
| S EMI    | Peak level  | V DD = 3.6 V, T A = 25 °C, LQFP100 package compliant with IEC 61967-2 | 130 MHz to 1 GHz           |                                      5   | dBµV   |
| S EMI    | Peak level  | V DD = 3.6 V, T A = 25 °C, LQFP100 package compliant with IEC 61967-2 | 1 GHz to 2 GHz             |                                      8   | dBµV   |
| S EMI    | Peak level  | V DD = 3.6 V, T A = 25 °C, LQFP100 package compliant with IEC 61967-2 | EMI Level                  |                                      2.5 | -      |

## 6.3.12 Electrical sensitivity characteristics

Based on three different tests (ESD, LU) using specific measurement methods, the device is stressed in order to determine its performance in terms of electrical sensitivity.

## Electrostatic discharge (ESD)

Electrostatic discharges (a positive then a negative pulse separated by 1 second) are applied to the pins of each sample according to each pin combination. The sample size depends on the number of supply pins in the device (3 parts × (n+1) supply pins). This test conforms to the ANSI/JEDEC standard.

Table 57. ESD absolute maximum ratings

| Symbol     | Ratings                                               | Conditions                                         | Class   |   Maximum value (1) | Unit   |
|------------|-------------------------------------------------------|----------------------------------------------------|---------|---------------------|--------|
| V ESD(HBM) | Electrostatic discharge voltage (human body model)    | T A = +25 °C, conforming to ANSI/ESDA/JEDEC JS-001 | 2       |                2000 | V      |
| V ESD(CDM) | Electrostatic discharge voltage (charge device model) | T A = +25 °C, conformingtoANSI/ESD STM5.3.1        | C3      |                 250 | V      |

1. Guaranteed by characterization results.

176

## Static latch-up

Two complementary static tests are required on six parts to assess the latch-up performance:

- A supply overvoltage is applied to each power supply pin.
- A current injection is applied to each input, output and configurable I/O pin.

These tests are compliant with EIA/JESD 78A IC latch-up standard.

Table 58. Electrical sensitivities

| Symbol   | Parameter             | Conditions                          | Class   |
|----------|-----------------------|-------------------------------------|---------|
| LU       | Static latch-up class | T A = +105 °C conforming to JESD78A | II      |

## 6.3.13 I/O current injection characteristics

As a general rule, current injection to the I/O pins, due to external voltage below V SS  or above V DDIOx  (for standard, 3.3 V-capable I/O pins) should be avoided during normal product operation. However, in order to give an indication of the robustness of the microcontroller in cases when abnormal injection accidentally happens, susceptibility tests are performed on a sample basis during device characterization.

## Functional susceptibility to I/O current injection

While a simple application is executed on the device, the device is stressed by injecting current into the I/O pins programmed in floating input mode. While current is injected into the I/O pin, one at a time, the device is checked for functional failures.

The failure is indicated by an out of range parameter: ADC error above a certain limit (higher than 5 LSB TUE), out of conventional limits of induced leakage current on adjacent pins (out of the -5 µA/+0 µA range) or other functional failure (for example reset occurrence or oscillator frequency deviation).

The characterization results are given in Table 59 .

Negative induced leakage current is caused by negative injection and positive induced leakage current is caused by positive injection.

Table 59. I/O current injection susceptibility (1)

| Symbol   | Description                                                              | Functional susceptibility   | Functional susceptibility   | Unit   |
|----------|--------------------------------------------------------------------------|-----------------------------|-----------------------------|--------|
|          |                                                                          | Negative injection          | Positive injection          |        |
| I INJ    | Injected current on all pins except PA4, PA5, PE8, PE9, PE10, PE11, PE12 | -5                          | N/A (2)                     | mA     |
| I INJ    | Injected current on PE8, PE9, PE10, PE11, PE12                           | -0                          | N/A (2)                     | mA     |
| I INJ    | Injected current on PA4, PA5 pins                                        | -5                          | 0                           | mA     |

1. Guaranteed by characterization results.

2. Injection is not possible.

<!-- image -->

## 6.3.14 I/O port characteristics

## General input/output characteristics

Unless otherwise specified, the parameters given in Table 60 are derived from tests performed under the conditions summarized in Table 22: General operating conditions . All I/Os are designed as CMOS- and TTL-compliant.

Table 60. I/O static characteristics

| Symbol    | Parameter                                   | Conditions                                      | Min                    | Typ   | Max                    | Unit   |
|-----------|---------------------------------------------|-------------------------------------------------|------------------------|-------|------------------------|--------|
| V IL (1)  | I/O input low level voltage                 | 1.62 V<V DDIOx <3.6 V                           | -                      | -     | 0.3xV DDIOx (2)        | V      |
| V IL (1)  | I/O input low level voltage                 | 1.62 V<V DDIOx <3.6 V                           | -                      | -     | 0.39xV DDIOx -0.06 (3) | V      |
| V IL (1)  | I/O input low level voltage                 | 1.08 V<V DDIOx <1.62 V                          | -                      | -     | 0.43xV DDIOx -0.1 (3)  | V      |
| V IH (1)  | I/O input high level voltage                | 1.62 V<V DDIOx <3.6 V                           | 0.7xV DDIOx (2)        | -     | -                      | V      |
| V IH (1)  | I/O input high level voltage                | 1.62 V<V DDIOx <3.6 V                           | 0.49xV DDIOX +0.26 (3) | -     | -                      | V      |
| V IH (1)  | I/O input high level voltage                | 1.08 V<V DDIOx <1.62 V                          | 0.61xV DDIOX +0.05 (3) | -     | -                      | V      |
| V hys (3) | TT_xx, FT_xxx and NRST I/O input hysteresis | 1.62 V<V DDIOx <3.6 V                           | -                      | 200   | -                      | mV     |
| I lkg (4) | FT_xx input leakage current (3)(5)          | V IN ≤ Max(V DDXXX ) (6)(7)                     | -                      | -     | ±100                   | nA     |
| I lkg (4) | FT_xx input leakage current (3)(5)          | Max(V DDXXX ) ≤ V IN ≤ Max(V DDXXX )+1 V (6)(7) | -                      | -     | 650                    | nA     |
| I lkg (4) | FT_xx input leakage current (3)(5)          | Max(V DDXXX )+1 V < V IN ≤ 5.5 V (6)(7)         | -                      | -     | 200                    | nA     |
| I lkg (4) | PA11, PA12, and PC3 I/Os                    | V IN ≤ Max(V DDXXX ) (6)(7)                     | -                      | -     | ±150                   | nA     |
| I lkg (4) | PA11, PA12, and PC3 I/Os                    | Max(V DDXXX ) ≤ V IN ≤ Max(V DDXXX )+1 V (6)(7) | -                      | -     | 2500 (3)               | nA     |
| I lkg (4) | PA11, PA12, and PC3 I/Os                    | Max(V DDXXX )+1 V < V IN ≤ 5.5 V (6)(7)         | -                      | -     | 250                    | nA     |
| I lkg (4) | TT_xx input leakage current                 | V IN ≤ Max(V DDXXX ) (6)                        | -                      | -     | ±150                   | nA     |
| I lkg (4) | TT_xx input leakage current                 | Max(V DDXXX ) ≤ V IN < 3.6 V (6)                | -                      | -     | 2000 (3)               | nA     |
| R PU      | Weak pull-up equivalent resistor (8)        | V IN = V SS                                     | 25                     | 40    | 55                     | k Ω    |
| R PD      | Weak pull-down equivalent resistor (8)      | V IN = V DDIOx                                  | 25                     | 40    | 55                     | k Ω    |
| C IO      | I/O pin capacitance                         | -                                               | -                      | 5     | -                      | pF     |

<!-- image -->

176

Voltage

3

2.5

2

1.5

1

0.5

1

Figure 28. I/O input characteristics

Vil-Vih all IO except BOOTO

1. Refer to Figure 28: I/O input characteristics .
2. Tested in production.
3. Guaranteed by design.

TTL requirement Vih min = 2V

—vil spec 30%

- vih spec 70%

4. This value represents the pad leakage of the IO itself. The total product pad leakage is provided by this formula: I Total\_Ileak\_max  = 10 µA + [number of IOs where V IN  is applied on the pad] ₓ I lkg (Max). - Vih spec ttl
5. All FT\_xx GPIOs except PA11, PA12 and PC3 I/Os.
6. Max(V DDXXX )   is the maximum value of all the I/O supplies.

— Vil\_rule

- Vih\_rule

7. To sustain a voltage higher than Min(V DD , V DDA ) +0.3 V, the internal Pull-up and Pull-Down resistors must be disabled.
8. Pull-up and pull-down resistors are designed with a true resistance in series with a switchable PMOS/NMOS. This PMOS/NMOS contribution to the series resistance is minimal (~10% order).

1.5

All I/Os are CMOS- and TTL-compliant (no software configuration required). Their characteristics cover more than the strict CMOS-technology or TTL parameters. The coverage of these requirements is shown in Figure 28 for standard I/Os, and in Figure 28 for 5 V tolerant I/Os.

Figure 28. I/O input characteristics

<!-- image -->

## Output driving current

The GPIOs (general purpose input/outputs) can sink or source up to ±8 mA, and sink or source up to ± 20 mA (with a relaxed V OL /V OH ).

<!-- image -->

<!-- image -->

In the user application, the number of I/O pins which can drive current must be limited to respect the absolute maximum rating specified in Section 6.2 :

- The sum of the currents sourced by all the I/Os on V DDIOx,  plus the maximum consumption of the MCU sourced on V DD,  cannot exceed the absolute maximum rating Σ I VDD  (see Table 19: Voltage characteristics ).
- The sum of the currents sunk by all the I/Os on V SS , plus the maximum consumption of the MCU sunk on V SS , cannot exceed the absolute maximum rating Σ I VSS  (see Table 19: Voltage characteristics ).

## Output voltage levels

Unless otherwise specified, the parameters given in the table below are derived from tests performed under the ambient temperature and supply voltage conditions summarized in Table 22: General operating conditions . All I/Os are CMOS- and TTL-compliant (FT OR TT unless otherwise specified).

Table 61. Output voltage characteristics (1)

| Symbol      | Parameter                                                                       | Conditions                                   | Min            | Max            | Unit   |
|-------------|---------------------------------------------------------------------------------|----------------------------------------------|----------------|----------------|--------|
| V OL        | Output low level voltage for an I/O pin                                         | CMOS port (2) |I IO | = 8 mA V DDIOx ≥ 2.7 V | -              | 0.4            | V      |
| V OH        | Output high level voltage for an I/O pin                                        | CMOS port (2) |I IO | = 8 mA V DDIOx ≥ 2.7 V | V DDIOx -0.4   | -              | V      |
| V OL (3)    | Output low level voltage for an I/O pin                                         | TTL port (2) |I IO | = 8 mA V DDIOx ≥ 2.7 V  | -              | 0.4            | V      |
| V OH (3)    | Output high level voltage for an I/O pin                                        | TTL port (2) |I IO | = 8 mA V DDIOx ≥ 2.7 V  | 2.4            | -              | V      |
| V OL (3)    | Output low level voltage for an I/O pin                                         | |I IO | = 20 mA V DDIOx ≥ 2.7 V              | -              | 1.3            | V      |
| V OH (3)    | Output high level voltage for an I/O pin                                        | |I IO | = 20 mA V DDIOx ≥ 2.7 V              | V DDIOx -1.3   | -              | V      |
| V OL (3)    | Output low level voltage for an I/O pin                                         | |I IO | = 4 mA V DDIOx ≥ 1.62 V              | -              | 0.45           | V      |
| V OH (3)    | Output high level voltage for an I/O pin                                        | |I IO | = 4 mA V DDIOx ≥ 1.62 V              | V DDIOx -0.45  | -              | V      |
| V OL (3)    | Output low level voltage for an I/O pin                                         | |I IO | = 2 mA 1.62 V ≥ V DDIOx ≥ 1.08 V     | -              | 0.35 ₓ V DDIOx | V      |
| V OH (3)    | Output high level voltage for an I/O pin                                        | |I IO | = 2 mA 1.62 V ≥ V DDIOx ≥ 1.08 V     | 0.65 ₓ V DDIOx | -              | V      |
| V OLFM+ (3) | Output low level voltage for an FT I/O pin in FM+ mode (FT I/O with "f" option) | |I IO | = 20 mA V DDIOx ≥ 2.7 V              | -              | 0.4            | V      |
| V OLFM+ (3) | Output low level voltage for an FT I/O pin in FM+ mode (FT I/O with "f" option) | |I IO | = 10 mA V DDIOx ≥ 1.62 V             | -              | 0.4            | V      |
| V OLFM+ (3) | Output low level voltage for an FT I/O pin in FM+ mode (FT I/O with "f" option) | |I IO | = 2 mA 1.62 V ≥ V DDIOx ≥ 1.08 V     | -              | 0.4            | V      |

1. The I IO  current sourced or sunk by the device must always respect the absolute maximum rating specified in Table 19: Voltage characteristics , and the sum of the currents sourced or sunk by all the I/Os (I/O ports and control pins) must always respect the absolute maximum ratings Σ I IO .

2. TTL and CMOS outputs are compatible with JEDEC standards JESD36 and JESD52.

3. Guaranteed by design.

## Input/output AC characteristics

The definition and values of input/output AC characteristics are given in Figure 29 and Table 62 , respectively.

176

Unless otherwise specified, the parameters given are derived from tests performed under the ambient temperature and supply voltage conditions summarized in Table 22: General operating conditions .

Table 62. I/O AC characteristics (1)(2)

|   Speed | Symbol   | Parameter          | Conditions                         | Min   |   Max | Unit   |
|---------|----------|--------------------|------------------------------------|-------|-------|--------|
|      00 | Fmax     | Maximum frequency  | C=50 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     |   5   | MHz    |
|      00 |          |                    | C=50 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     |   1   | MHz    |
|      00 |          |                    | C=50 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     |   0.1 | MHz    |
|      00 |          |                    | C=10 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     |  10   | MHz    |
|      00 |          |                    | C=10 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     |   1.5 | MHz    |
|      00 |          |                    | C=10 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     |   0.1 | MHz    |
|      00 | Tr/Tf    | rise and fall time | C=50 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     |  25   | ns     |
|      00 |          | rise and fall time | C=50 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     |  52   | ns     |
|      00 |          |                    | C=50 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     | 140   | ns     |
|      00 |          |                    | C=10 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     |  17   | ns     |
|      00 |          |                    | C=10 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     |  37   | ns     |
|      00 |          |                    | C=10 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     | 110   | ns     |
|      01 | Fmax     | Maximum frequency  | C=50 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     |  25   | MHz    |
|      01 |          | Maximum frequency  | C=50 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     |  10   | MHz    |
|      01 |          | Maximum frequency  | C=50 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     |   1   | MHz    |
|      01 |          | Maximum frequency  | C=10 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     |  50   | MHz    |
|      01 |          | Maximum frequency  | C=10 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     |  15   | MHz    |
|      01 |          | Maximum frequency  | C=10 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     |   1   | MHz    |
|      01 | Tr/Tf    | rise and fall time | C=50 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     |   9   | ns     |
|      01 |          | rise and fall time | C=50 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     |  16   | ns     |
|      01 |          | rise and fall time | C=50 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     |  40   | ns     |
|      01 |          |                    | C=10 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     |   4.5 | ns     |
|      01 |          |                    | C=10 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     |   9   | ns     |
|      01 |          |                    | C=10 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     |  21   | ns     |

<!-- image -->

Table 62. I/O AC characteristics (1)(2)  (continued)

| Speed   | Symbol   | Parameter                 | Conditions                         | Min   | Max     | Unit   |
|---------|----------|---------------------------|------------------------------------|-------|---------|--------|
| 10      |          | Maximum frequency         | C=50 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     | 50      | MHz    |
| 10      |          |                           | C=50 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     | 25      | MHz    |
| 10      |          |                           | C=50 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     | 5       | MHz    |
| 10      | Fmax     |                           | C=10 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     | 100 (3) | MHz    |
| 10      |          |                           | C=10 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     | 37.5    | MHz    |
| 10      |          |                           | C=10 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     | 5       | MHz    |
| 10      | Tr/Tf    | Output rise and fall time | C=50 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     | 5.8     | ns     |
| 10      |          | Output rise and fall time | C=50 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     | 11      | ns     |
| 10      |          |                           | C=50 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     | 28      | ns     |
| 10      |          |                           | C=10 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     | 2.5     | ns     |
| 10      |          |                           | C=10 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     | 5       | ns     |
| 10      |          |                           | C=10 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     | 12      | ns     |
| 11      | Fmax     | Maximum frequency         | C=30 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     | 120 (3) | MHz    |
| 11      |          | Maximum frequency         | C=30 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     | 50      | MHz    |
| 11      |          | Maximum frequency         | C=30 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     | 10      | MHz    |
| 11      |          | Maximum frequency         | C=10 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     | 180 (3) | MHz    |
| 11      |          |                           | C=10 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     | 75      | MHz    |
| 11      |          |                           | C=10 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     | 10      | MHz    |
| 11      |          | Output rise and fall      | C=30 pF, 2.7 V ≤ V DDIOx ≤ 3.6 V   | -     | 3.3     | ns     |
| 11      | Tr/Tf    | time                      | C=30 pF, 1.62 V ≤ V DDIOx ≤ 2.7 V  | -     | 6       | ns     |
| 11      |          |                           | C=30 pF, 1.08 V ≤ V DDIOx ≤ 1.62 V | -     | 16      | ns     |
| Fm+     | Fmax     | Maximum frequency         | C=50 pF, 1.6 V ≤ V DDIOx ≤ 3.6 V   | -     | 1       | MHz    |
| Fm+     | Tf       | Output fall time (4)      | C=50 pF, 1.6 V ≤ V DDIOx ≤ 3.6 V   | -     | 5       | ns     |

1. The I/O speed is configured using the OSPEEDRy[1:0] bits. The Fm+ mode is configured in the SYSCFG\_CFGR1 register. Refer to the RM0394 reference manual for a description of GPIO Port configuration register.

2. Guaranteed by design.

3. This value represents the I/O capability but the maximum system frequency is limited to 80 MHz.
4. The fall time is defined between 70% and 30% of the output waveform accordingly to I 2 C specification.

<!-- image -->

176

Figure 29. I/O AC characteristics definition (1)

<!-- image -->

1. Refer to Table 62: I/O AC characteristics .

## 6.3.15 NRST pin characteristics

The NRST pin input driver uses the CMOS technology. It is connected to a permanent pullup resistor, R PU .

Unless otherwise specified, the parameters given in the table below are derived from tests performed under the ambient temperature and supply voltage conditions summarized in Table 22: General operating conditions .

Table 63. NRST pin characteristics (1)

| Symbol      | Parameter                               | Conditions            | Min           | Typ   | Max           | Unit   |
|-------------|-----------------------------------------|-----------------------|---------------|-------|---------------|--------|
| V IL(NRST)  | NRST input low level voltage            | -                     | -             | -     | 0.3 ₓ V DDIOx | V      |
| V IH(NRST)  | NRST input high level voltage           | -                     | 0.7 ₓ V DDIOx | -     | -             | V      |
| V hys(NRST) | NRST Schmitt trigger voltage hysteresis | -                     | -             | 200   | -             | mV     |
| R PU        | Weak pull-up equivalent resistor (2)    | V IN = V SS           | 25            | 40    | 55            | k Ω    |
| V F(NRST)   | NRST input filtered pulse               | -                     | -             | -     | 70            | ns     |
| V NF(NRST)  | NRSTinput not filtered pulse            | 1.71 V ≤ V DD ≤ 3.6 V | 350           | -     | -             | ns     |

1. Guaranteed by design.

2. The pull-up is designed with a true resistance in series with a switchable PMOS. This PMOS contribution to the series resistance is minimal (~10% order).

<!-- image -->

<!-- image -->

Figure 30. Recommended NRST pin protection

<!-- image -->

1. The reset network protects the device against parasitic resets.
2. The user must ensure that the level on the NRST pin can go below the V IL(NRST)  max level specified in Table 63: NRST pin characteristics . Otherwise the reset will not be taken into account by the device.
3. The external capacitor on NRST must be placed as close as possible to the device.

## 6.3.16 Extended interrupt and event controller input (EXTI) characteristics

The pulse on the interrupt input must have a minimal length in order to guarantee that it is detected by the event controller.

Table 64. EXTI Input Characteristics (1)

| Symbol   | Parameter                        | Conditions   |   Min | Typ   | Max   | Unit   |
|----------|----------------------------------|--------------|-------|-------|-------|--------|
| PLEC     | Pulse length to event controller | -            |    20 | -     | -     | ns     |

1. Guaranteed by design.

## 6.3.17 Analog switches booster

Table 65. Analog switches booster characteristics (1)

| Symbol      | Parameter                                     | Min   | Typ   |   Max | Unit   |
|-------------|-----------------------------------------------|-------|-------|-------|--------|
| V DD        | Supply voltage                                | 1.62  | -     |   3.6 | V      |
| t SU(BOOST) | Booster startup time                          | -     | -     | 240   | µs     |
| I DD(BOOST) | Booster consumption for 1.62 V ≤ V DD ≤ 2.0 V | -     | -     | 250   | µA     |
| I DD(BOOST) | Booster consumption for 2.0 V ≤ V DD ≤ 2.7 V  | -     | -     | 500   | µA     |
| I DD(BOOST) | Booster consumption for 2.7 V ≤ V DD ≤ 3.6 V  | -     | -     | 900   | µA     |

1. Guaranteed by design.

176

## 6.3.18 Analog-to-Digital converter characteristics

Unless otherwise specified, the parameters given in Table 66 are preliminary values derived from tests performed under ambient temperature, f PCLK  frequency and V DDA  supply voltage conditions summarized in Table 22: General operating conditions .

Note:

It is recommended to perform a calibration after each power-up.

Table 66. ADC characteristics (1) (2)

| Symbol    | Parameter                          | Conditions                          | Min                         | Typ                  | Max                         | Unit             |
|-----------|------------------------------------|-------------------------------------|-----------------------------|----------------------|-----------------------------|------------------|
| V DDA     | Analog supply voltage              | -                                   | 1.62                        | -                    | 3.6                         | V                |
| V REF+    | Positive reference voltage         | V DDA ≥ 2 V                         | 2                           | -                    | V DDA                       | V                |
| V REF+    | Positive reference voltage         | V DDA < 2 V                         |                             | V DDA                |                             | V                |
| V REF-    | Negative reference voltage         | -                                   |                             | V SSA                |                             | V                |
| f ADC     | ADC clock frequency                | Range 1                             | 0.14                        | -                    | 80                          | MHz              |
| f ADC     | ADC clock frequency                | Range 2                             | 0.14                        | -                    | 26                          | MHz              |
| f s       | Sampling rate for FAST channels    | Resolution = 12 bits                | -                           | -                    | 5.33                        | Msps             |
| f s       | Sampling rate for FAST channels    | Resolution = 10 bits                | -                           | -                    | 6.15                        | Msps             |
| f s       | Sampling rate for FAST channels    | Resolution = 8 bits                 | -                           | -                    | 7.27                        | Msps             |
| f s       | Sampling rate for FAST channels    | Resolution = 6 bits                 | -                           | -                    | 8.88                        | Msps             |
| f s       | Sampling rate for SLOW channels    | Resolution = 12 bits                | -                           | -                    | 4.21                        | Msps             |
| f s       | Sampling rate for SLOW channels    | Resolution = 10 bits                | -                           | -                    | 4.71                        | Msps             |
| f s       | Sampling rate for SLOW channels    | Resolution = 8 bits                 | -                           | -                    | 5.33                        | Msps             |
| f s       | Sampling rate for SLOW channels    | Resolution = 6 bits                 | -                           | -                    | 6.15                        | Msps             |
| f TRIG    | External trigger frequency         | f ADC = 80 MHz Resolution = 12 bits | -                           | -                    | 5.33                        | MHz              |
| f TRIG    | External trigger frequency         | Resolution = 12 bits                | -                           | -                    | 15                          | 1/f ADC          |
| V CMIN    | Input common mode                  | Differential mode                   | (V REF+ + V REF- )/2 - 0.18 | (V REF+ + V REF- )/2 | (V REF+ + V REF- )/2 + 0.18 | V                |
| V AIN (3) | Conversion voltage range(2)        | -                                   | 0                           | -                    | V REF+                      | V                |
| R AIN     | External input impedance           | -                                   | -                           | -                    | 50                          | k Ω              |
| C ADC     | Internal sample and hold capacitor | -                                   | -                           | 5                    | -                           | pF               |
| t STAB    | Power-up time                      | -                                   |                             | 1                    |                             | conversion cycle |
| t CAL     | Calibration time                   | f ADC = 80 MHz                      |                             | 1.45                 |                             | µs               |
| t CAL     | Calibration time                   | -                                   |                             | 116                  |                             | 1/f ADC          |

<!-- image -->

Table 66. ADC characteristics (1) (2)  (continued)

| Symbol         | Parameter                                                                  | Conditions                          | Min                                                       | Typ                                                       | Max                                                       | Unit    |
|----------------|----------------------------------------------------------------------------|-------------------------------------|-----------------------------------------------------------|-----------------------------------------------------------|-----------------------------------------------------------|---------|
| t LATR         | Trigger conversion                                                         | CKMODE = 00                         | 1.5                                                       | 2                                                         | 2.5                                                       | 1/f ADC |
| t LATR         | latency Regular and                                                        | CKMODE = 01                         | -                                                         | -                                                         | 2.0                                                       | 1/f ADC |
| t LATR         | injected channels without conversion abort                                 | CKMODE = 10                         | -                                                         | -                                                         | 2.25                                                      | 1/f ADC |
| t LATR         | Trigger conversion                                                         | CKMODE = 11                         | -                                                         | -                                                         | 2.125                                                     | 1/f ADC |
| t LATRINJ      | Trigger conversion latency Injected channels aborting a regular conversion | CKMODE = 00                         | 2.5                                                       | 3                                                         | 3.5                                                       | 1/f ADC |
| t LATRINJ      | Trigger conversion latency Injected channels aborting a regular conversion | CKMODE = 01                         | -                                                         | -                                                         | 3.0                                                       | 1/f ADC |
| t LATRINJ      | Trigger conversion latency Injected channels aborting a regular conversion | CKMODE = 10                         | -                                                         | -                                                         | 3.25                                                      | 1/f ADC |
| t LATRINJ      | Trigger conversion latency Injected channels aborting a regular conversion | CKMODE = 11                         | -                                                         | -                                                         | 3.125                                                     | 1/f ADC |
| t s            | Sampling time                                                              | f ADC = 80 MHz                      | 0.03125                                                   | -                                                         | 8.00625                                                   | µs      |
| t s            | Sampling time                                                              | -                                   | 2.5                                                       | -                                                         | 640.5                                                     | 1/f ADC |
| t ADCVREG_STUP | ADC voltage regulator start-up time                                        | -                                   | -                                                         | -                                                         | 20                                                        | µs      |
| t CONV         | Total conversion time (including sampling time)                            | f ADC = 80 MHz Resolution = 12 bits | 0.1875                                                    | -                                                         | 8.1625                                                    | µs      |
| t CONV         | Total conversion time (including sampling time)                            | Resolution = 12 bits                | ts + 12.5 cycles for successive approximation = 15 to 653 | ts + 12.5 cycles for successive approximation = 15 to 653 | ts + 12.5 cycles for successive approximation = 15 to 653 | 1/f ADC |
| I DDA (ADC)    | ADC consumption from the V DDA supply                                      | fs = 5 Msps                         | -                                                         | 730                                                       | 830                                                       | µA      |
| I DDA (ADC)    | ADC consumption from the V DDA supply                                      | fs = 1 Msps                         | -                                                         | 160                                                       | 220                                                       | µA      |
| I DDA (ADC)    | ADC consumption from the V DDA supply                                      | fs = 10 ksps                        | -                                                         | 16                                                        | 50                                                        | µA      |
| I DDV_S (ADC)  | ADC consumption from the V REF+ single ended mode                          | fs = 5 Msps                         | -                                                         | 130                                                       | 160                                                       | µA      |
| I DDV_S (ADC)  | ADC consumption from the V REF+ single ended mode                          | fs = 1 Msps                         | -                                                         | 30                                                        | 40                                                        | µA      |
| I DDV_S (ADC)  | ADC consumption from the V REF+ single ended mode                          | fs = 10 ksps                        | -                                                         | 0.6                                                       | 2                                                         | µA      |
| I DDV_D (ADC)  | ADC consumption from the V REF+ differential mode                          | fs = 5 Msps                         | -                                                         | 260                                                       | 310                                                       | µA      |
| I DDV_D (ADC)  | ADC consumption from the V REF+ differential mode                          | fs = 1 Msps                         | -                                                         | 60                                                        | 70                                                        | µA      |
| I DDV_D (ADC)  | ADC consumption from the V REF+ differential mode                          | fs = 10 ksps                        | -                                                         | 1.3                                                       | 3                                                         | µA      |

1. Guaranteed by design

2. The I/O analog switch voltage booster is enable when V DDA  &lt; 2.4 V (BOOSTEN = 1 in the SYSCFG\_CFGR1 when VDDA  &lt; 2.4V). It is disable when V DDA ≥ 2.4 V.

3. VREF+  can be internally connected to V DDA  and V REF-  can be internally connected to V SSA , depending on the package. Refer to Section 4: Pinouts and pin description for further details.

The maximum value of R AIN  can be found in Table 67: Maximum ADC RAIN .

<!-- image -->

176

Table 67. Maximum ADC R AIN (1)(2)

| Sampling cycle @80 MHz   | Sampling time [ns] @80 MHz   | R AIN max ( Ω )   | R AIN max ( Ω )   |
|--------------------------|------------------------------|-------------------|-------------------|
| Sampling cycle @80 MHz   | Sampling time [ns] @80 MHz   | Fast channels (3) | Slow channels (4) |
| 2.5                      | 31.25                        | 100               | N/A               |
| 6.5                      | 81.25                        | 330               | 100               |
| 12.5                     | 156.25                       | 680               | 470               |
| 24.5                     | 306.25                       | 1500              | 1200              |
| 47.5                     | 593.75                       | 2200              | 1800              |
| 92.5                     | 1156.25                      | 4700              | 3900              |
| 247.5                    | 3093.75                      | 12000             | 10000             |
| 640.5                    | 8006.75                      | 39000             | 33000             |
| 2.5                      | 31.25                        | 120               | N/A               |
| 6.5                      | 81.25                        | 390               | 180               |
| 12.5                     | 156.25                       | 820               | 560               |
| 24.5                     | 306.25                       | 1500              | 1200              |
| 47.5                     | 593.75                       | 2200              | 1800              |
| 92.5                     | 1156.25                      | 5600              | 4700              |
| 247.5                    | 3093.75                      | 12000             | 10000             |
| 640.5                    | 8006.75                      | 47000             | 39000             |
| 2.5                      | 31.25                        | 180               | N/A               |
| 6.5                      | 81.25                        | 470               | 270               |
| 12.5                     | 156.25                       | 1000              | 680               |
| 24.5                     | 306.25                       | 1800              | 1500              |
| 47.5                     | 593.75                       | 2700              | 2200              |
| 92.5                     | 1156.25                      | 6800              | 5600              |
| 247.5                    | 3093.75                      | 15000             | 12000             |
| 640.5                    | 8006.75                      | 50000             | 50000             |
| 2.5                      | 31.25                        | 220               | N/A               |
| 6.5                      | 81.25                        | 560               | 330               |
| 12.5                     | 156.25                       | 1200              | 1000              |
| 24.5                     | 306.25                       | 2700              | 2200              |
| 47.5                     | 593.75                       | 3900              | 3300              |
| 92.5                     | 1156.25                      | 8200              | 6800              |
| 247.5                    | 3093.75                      | 18000             | 15000             |
| 640.5                    | 8006.75                      | 50000             | 50000             |

1. Guaranteed by design.

<!-- image -->

2. The I/O analog switch voltage booster is enable when V DDA  &lt; 2.4 V (BOOSTEN = 1 in the SYSCFG\_CFGR1 when VDDA  &lt; 2.4V). It is disable when V DDA ≥ 2.4 V.
3. Fast channels are: PC0, PC1, PC2, PC3, PA0, PA1.
4. Slow channels are: all ADC inputs except the fast channels.

<!-- image -->

176

Table 68. ADC accuracy - limited test conditions 1 (1)(2)(3)

| Sym- bol   | Parameter                             | Conditions (4)                                                            | Conditions (4)            | Conditions (4)           | Min   |   Typ | Max   | Unit   |
|------------|---------------------------------------|---------------------------------------------------------------------------|---------------------------|--------------------------|-------|-------|-------|--------|
| ET         | Total unadjusted error                | ADC clock frequency ≤ 80 MHz, Sampling rate ≤ 5.33 Msps, V = VREF+ = 3 V, | Single ended              | Fast channel (max speed) | -     |   4   | 5     |        |
| ET         | Total unadjusted error                |                                                                           | Single ended              | Slow channel (max speed) | -     |   4   | 5     |        |
| ET         | Total unadjusted error                |                                                                           | Differential              | Fast channel (max speed) | -     |   3.5 | 4.5   |        |
| ET         | Total unadjusted error                |                                                                           | Differential              | Slow channel (max speed) | -     |   3.5 | 4.5   |        |
| EO         | Offset error                          |                                                                           | Single ended              | Fast channel (max speed) | -     |   1   | 2.5   |        |
| EO         | Offset error                          |                                                                           | Single ended              | Slow channel (max speed) | -     |   1   | 2.5   |        |
| EO         | Offset error                          |                                                                           | Differential              | Fast channel (max speed) | -     |   1.5 | 2.5   |        |
| EO         | Offset error                          |                                                                           | Differential              | Slow channel (max speed) | -     |   1.5 | 2.5   |        |
| EG         | Gain error                            |                                                                           | Single ended              | Fast channel (max speed) | -     |   2.5 | 4.5   |        |
| EG         | Gain error                            |                                                                           | Single ended              | Slow channel (max speed) | -     |   2.5 | 4.5   |        |
| EG         | Gain error                            |                                                                           | Differential              | Fast channel (max speed) | -     |   2.5 | 3.5   | LSB    |
| EG         | Gain error                            |                                                                           | Differential              | Slow channel (max speed) | -     |   2.5 | 3.5   |        |
| ED         | Differential linearity error          |                                                                           | Single ended              | Fast channel (max speed) | -     |   1   | 1.5   |        |
| ED         | Differential linearity error          |                                                                           | Single ended              | Slow channel (max speed) | -     |   1   | 1.5   |        |
| ED         | Differential linearity error          |                                                                           | Differential              | Fast channel (max speed) | -     |   1   | 1.2   |        |
| ED         | Differential linearity error          |                                                                           | Differential              | Slow channel (max speed) | -     |   1   | 1.2   |        |
| EL         | Integral linearity error              | DDA                                                                       | Single ended              | Fast channel (max speed) | -     |   1.5 | 2.5   |        |
| EL         | Integral linearity error              | TA = 25 °C                                                                | Single ended              | Slow channel (max speed) | -     |   1.5 | 2.5   |        |
| EL         | Integral linearity error              |                                                                           | Differential              | Fast channel (max speed) | -     |   1   | 2     |        |
| EL         | Integral linearity error              |                                                                           | Differential              | Slow channel (max speed) | -     |   1   | 2     |        |
| ENOB       | Effective number of bits              |                                                                           | Single ended Differential | Fast channel (max speed) | 10.4  |  10.5 | -     | bits   |
| ENOB       | Effective number of bits              |                                                                           | Single ended Differential | Slow channel (max speed) | 10.4  |  10.5 | -     | bits   |
| ENOB       | Effective number of bits              |                                                                           |                           | Fast channel (max speed) | 10.8  |  10.9 | -     | bits   |
| ENOB       | Effective number of bits              |                                                                           |                           | Slow channel (max speed) | 10.8  |  10.9 | -     | bits   |
| SINAD      | Signal-to- noise and distortion ratio |                                                                           | Single ended              | Fast channel (max speed) | 64.4  |  65   | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                                                                           | Single ended              | Slow channel (max speed) | 64.4  |  65   | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                                                                           | Single ended              | Fast channel (max speed) | 66.8  |  67.4 | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                                                                           | Differential              | Slow channel (max speed) | 66.8  |  67.4 | -     | dB     |
| SNR        | Signal-to- noise ratio                |                                                                           | Single ended              | Fast channel (max speed) | 65    |  66   | -     | dB     |
| SNR        | Signal-to- noise ratio                |                                                                           | Single ended              | Slow channel (max speed) | 65    |  66   | -     | dB     |
| SNR        | Signal-to- noise ratio                |                                                                           | Differential              | Fast channel (max speed) | 67    |  68   | -     | dB     |
| SNR        | Signal-to- noise ratio                |                                                                           |                           | Slow channel (max speed) | 67    |  68   | -     | dB     |

<!-- image -->

Table 68. ADC accuracy - limited test conditions 1 (1)(2)(3)  (continued)

| Sym- bol   | Parameter                 | Conditions (4)                                              | Conditions (4)   | Conditions (4)           | Min   |   Typ |   Max | Unit   |
|------------|---------------------------|-------------------------------------------------------------|------------------|--------------------------|-------|-------|-------|--------|
| THD        | Total harmonic distortion | ADC clock frequency ≤ 80 MHz,                               | Single ended     | Fast channel (max speed) | -     |   -74 |   -73 | dB     |
| THD        | Total harmonic distortion | ADC clock frequency ≤ 80 MHz,                               | Single ended     | Slow channel (max speed) | -     |   -74 |   -73 | dB     |
| THD        | Total harmonic distortion | Sampling rate ≤ 5.33 Msps, V DDA = V REF+ = 3 V, TA = 25 °C | Differential     | Fast channel (max speed) | -     |   -79 |   -76 | dB     |
| THD        | Total harmonic distortion | Sampling rate ≤ 5.33 Msps, V DDA = V REF+ = 3 V, TA = 25 °C | Differential     | Slow channel (max speed) | -     |   -79 |   -76 | dB     |

1. Guaranteed by design.

2. ADC DC accuracy values are measured after internal calibration.
3. ADC accuracy vs. negative Injection Current: Injecting negative current on any analog input pins should be avoided as this significantly reduces the accuracy of the conversion being performed on another analog input. It is recommended to add a Schottky diode (pin to ground) to analog pins which may potentially inject negative current.
4. The I/O analog switch voltage booster is enable when V DDA  &lt; 2.4 V (BOOSTEN = 1 in the SYSCFG\_CFGR1 when VDDA  &lt; 2.4 V). It is disable when V DDA ≥ 2.4 V. No oversampling.

<!-- image -->

176

Table 69. ADC accuracy - limited test conditions 2 (1)(2)(3)

| Sym- bol   | Parameter                             | Conditions (4)                | Conditions (4)     | Conditions (4)           | Min   |   Typ | Max   | Unit   |
|------------|---------------------------------------|-------------------------------|--------------------|--------------------------|-------|-------|-------|--------|
| ET         | Total unadjusted error                | ADC clock frequency ≤ 80 MHz, | Single ended       | Fast channel (max speed) | -     |   4   | 6.5   |        |
| ET         | Total unadjusted error                |                               | Single ended       | Slow channel (max speed) | -     |   4   | 6.5   |        |
| ET         | Total unadjusted error                |                               | Differential       | Fast channel (max speed) | -     |   3.5 | 5.5   |        |
| ET         | Total unadjusted error                |                               | Differential       | Slow channel (max speed) | -     |   3.5 | 5.5   |        |
| EO         | Offset error                          |                               | Single ended       | Fast channel (max speed) | -     |   1   | 4.5   |        |
| EO         | Offset error                          |                               | Single ended       | Slow channel (max speed) | -     |   1   | 5     |        |
| EO         | Offset error                          |                               | Differential       | Fast channel (max speed) | -     |   1.5 | 3     |        |
| EO         | Offset error                          |                               | Differential       | Slow channel (max speed) | -     |   1.5 | 3     |        |
| EG         | Gain error                            |                               | Single ended       | Fast channel (max speed) | -     |   2.5 | 6     |        |
| EG         | Gain error                            |                               | Single ended       | Slow channel (max speed) | -     |   2.5 | 6     |        |
| EG         | Gain error                            |                               | Differential       | Fast channel (max speed) | -     |   2.5 | 3.5   | LSB    |
| EG         | Gain error                            |                               | Differential       | Slow channel (max speed) | -     |   2.5 | 3.5   |        |
| ED         | Differential linearity error          |                               | Single ended       | Fast channel (max speed) | -     |   1   | 1.5   |        |
| ED         | Differential linearity error          |                               | Single ended       | Slow channel (max speed) | -     |   1   | 1.5   |        |
| ED         | Differential linearity error          |                               | Differential       | Fast channel (max speed) | -     |   1   | 1.2   |        |
| ED         | Differential linearity error          |                               | Differential       | Slow channel (max speed) | -     |   1   | 1.2   |        |
| EL         | Integral linearity error              | Sampling rate ≤ 5.33          | Msps, Single ended | Fast channel (max speed) | -     |   1.5 | 3.5   |        |
| EL         | Integral linearity error              | 2 V ≤ V DDA                   | Msps, Single ended | Slow channel (max speed) | -     |   1.5 | 3.5   |        |
| EL         | Integral linearity error              |                               | Differential       | Fast channel (max speed) | -     |   1   | 3     |        |
| EL         | Integral linearity error              |                               | Differential       | Slow channel (max speed) | -     |   1   | 2.5   |        |
| ENOB       | Effective number of bits              |                               | Single ended       | Fast channel (max speed) | 10    |  10.5 | -     | bits   |
| ENOB       | Effective number of bits              |                               | Single ended       | Slow channel (max speed) | 10    |  10.5 | -     | bits   |
| ENOB       | Effective number of bits              |                               | Differential       | Fast channel (max speed) | 10.7  |  10.9 | -     | bits   |
| ENOB       | Effective number of bits              |                               | Differential       | Slow channel (max speed) | 10.7  |  10.9 | -     | bits   |
| SINAD      | Signal-to- noise and distortion ratio |                               | Single ended       | Fast channel (max speed) | 62    |  65   | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                               | Single ended       | Slow channel (max speed) | 62    |  65   | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                               | Differential       | Fast channel (max speed) | 66    |  67.4 | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                               | Differential       | Slow channel (max speed) | 66    |  67.4 | -     | dB     |
| SNR        | Signal-to- noise ratio                |                               | Single ended       | Fast channel (max speed) | 64    |  66   | -     | dB     |
| SNR        | Signal-to- noise ratio                |                               | Single ended       | Slow channel (max speed) | 64    |  66   | -     | dB     |
| SNR        | Signal-to- noise ratio                |                               | Differential       | Fast channel (max speed) | 66.5  |  68   | -     | dB     |
| SNR        | Signal-to- noise ratio                |                               |                    | Slow channel (max speed) | 66.5  |  68   | -     | dB     |

<!-- image -->

Table 69. ADC accuracy - limited test conditions 2 (1)(2)(3)  (continued)

| Sym- bol   | Parameter                 | Conditions (4)                                                       | Conditions (4)   | Conditions (4)           | Min   |   Typ |   Max | Unit   |
|------------|---------------------------|----------------------------------------------------------------------|------------------|--------------------------|-------|-------|-------|--------|
| THD        | Total harmonic distortion | ADC clock frequency ≤ 80 MHz, Sampling rate ≤ 5.33 Msps, 2 V ≤ V DDA | Single ended     | Fast channel (max speed) | -     |   -74 |   -65 | dB     |
| THD        | Total harmonic distortion | ADC clock frequency ≤ 80 MHz, Sampling rate ≤ 5.33 Msps, 2 V ≤ V DDA | Single ended     | Slow channel (max speed) | -     |   -74 |   -67 | dB     |
| THD        | Total harmonic distortion | ADC clock frequency ≤ 80 MHz, Sampling rate ≤ 5.33 Msps, 2 V ≤ V DDA | Differential     | Fast channel (max speed) | -     |   -79 |   -70 | dB     |
| THD        | Total harmonic distortion | ADC clock frequency ≤ 80 MHz, Sampling rate ≤ 5.33 Msps, 2 V ≤ V DDA | Differential     | Slow channel (max speed) | -     |   -79 |   -71 | dB     |

1. Guaranteed by design.

2. ADC DC accuracy values are measured after internal calibration.
3. ADC accuracy vs. negative Injection Current: Injecting negative current on any analog input pins should be avoided as this significantly reduces the accuracy of the conversion being performed on another analog input. It is recommended to add a Schottky diode (pin to ground) to analog pins which may potentially inject negative current.
4. The I/O analog switch voltage booster is enable when V DDA  &lt; 2.4 V (BOOSTEN = 1 in the SYSCFG\_CFGR1 when VDDA  &lt; 2.4 V). It is disable when V DDA ≥ 2.4 V. No oversampling.

<!-- image -->

176

Table 70. ADC accuracy - limited test conditions 3 (1)(2)(3)

| Sym- bol   | Parameter                             | Conditions (4)                                           | Conditions (4)            | Conditions (4)           | Min   |   Typ | Max   | Unit   |
|------------|---------------------------------------|----------------------------------------------------------|---------------------------|--------------------------|-------|-------|-------|--------|
| ET         | Total unadjusted error                | ADC clock frequency ≤ 80 MHz, Sampling rate ≤ 5.33 Msps, | Single ended              | Fast channel (max speed) | -     |   5.5 | 7.5   |        |
| ET         | Total unadjusted error                | 1.65 V ≤ V DDA = V REF+ ≤                                | Single ended              | Slow channel (max speed) | -     |   4.5 | 6.5   |        |
| ET         | Total unadjusted error                |                                                          | Differential              | Fast channel (max speed) | -     |   4.5 | 7.5   |        |
| ET         | Total unadjusted error                |                                                          | Differential              | Slow channel (max speed) | -     |   4.5 | 5.5   |        |
| EO         | Offset error                          |                                                          | Single ended              | Fast channel (max speed) | -     |   2   | 5     |        |
| EO         | Offset error                          |                                                          | Single ended              | Slow channel (max speed) | -     |   2.5 | 5     |        |
| EO         | Offset error                          |                                                          | Differential              | Fast channel (max speed) | -     |   2   | 3.5   |        |
| EO         | Offset error                          |                                                          | Differential              | Slow channel (max speed) | -     |   2.5 | 3     |        |
| EG         | Gain error                            |                                                          | Single ended              | Fast channel (max speed) | -     |   4.5 | 7     |        |
| EG         | Gain error                            |                                                          | Single ended              | Slow channel (max speed) | -     |   3.5 | 6     |        |
| EG         | Gain error                            |                                                          | Differential              | Fast channel (max speed) | -     |   3.5 | 4     | LSB    |
| EG         | Gain error                            |                                                          | Differential              | Slow channel (max speed) | -     |   3.5 | 5     |        |
| ED         | Differential linearity error          |                                                          | Single ended              | Fast channel (max speed) | -     |   1.2 | 1.5   |        |
| ED         | Differential linearity error          |                                                          | Single ended              | Slow channel (max speed) | -     |   1.2 | 1.5   |        |
| ED         | Differential linearity error          |                                                          | Differential              | Fast channel (max speed) | -     |   1   | 1.2   |        |
| ED         | Differential linearity error          |                                                          | Differential              | Slow channel (max speed) | -     |   1   | 1.2   |        |
| EL         | Integral linearity error              |                                                          | Single ended              | Fast channel (max speed) | -     |   3   | 3.5   |        |
| EL         | Integral linearity error              | 3.6 V, Voltage scaling Range 1                           | Single ended              | Slow channel (max speed) | -     |   2.5 | 3.5   |        |
| EL         | Integral linearity error              |                                                          | Differential              | Fast channel (max speed) | -     |   2   | 2.5   |        |
| EL         | Integral linearity error              |                                                          | Differential              | Slow channel (max speed) | -     |   2   | 2.5   |        |
| ENOB       | Effective number of bits              |                                                          | Single ended Differential | Fast channel (max speed) | 10    |  10.4 | -     | bits   |
| ENOB       | Effective number of bits              |                                                          | Single ended Differential | Slow channel (max speed) | 10    |  10.4 | -     | bits   |
| ENOB       | Effective number of bits              |                                                          |                           | Fast channel (max speed) | 10.6  |  10.7 | -     | bits   |
| ENOB       | Effective number of bits              |                                                          |                           | Slow channel (max speed) | 10.6  |  10.7 | -     | bits   |
| SINAD      | Signal-to- noise and distortion ratio |                                                          | Single ended              | Fast channel (max speed) | 62    |  64   | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                                                          | Single ended              | Slow channel (max speed) | 62    |  64   | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                                                          | Single ended              | Fast channel (max speed) | 65    |  66   | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                                                          | Differential              | Slow channel (max speed) | 65    |  66   | -     | dB     |
| SNR        | Signal-to- noise ratio                |                                                          | Single ended              | Fast channel (max speed) | 63    |  65   | -     |        |
| SNR        | Signal-to- noise ratio                |                                                          | Single ended              | Slow channel (max speed) | 63    |  65   | -     |        |
| SNR        | Signal-to- noise ratio                |                                                          | Differential              | Fast channel (max speed) | 66    |  67   | -     |        |
| SNR        | Signal-to- noise ratio                |                                                          |                           | Slow channel (max speed) | 66    |  67   | -     |        |

<!-- image -->

Table 70. ADC accuracy - limited test conditions 3 (1)(2)(3)  (continued)

| Sym- bol   | Parameter                 | Conditions (4)                                                                            | Conditions (4)   | Conditions (4)           | Min   |   Typ |   Max | Unit   |
|------------|---------------------------|-------------------------------------------------------------------------------------------|------------------|--------------------------|-------|-------|-------|--------|
| THD        | Total harmonic distortion | ADC clock frequency ≤ 80 MHz, Sampling rate ≤ 5.33 Msps, 1.65 V ≤ V DDA = V REF+ ≤ 3.6 V, | Single ended     | Fast channel (max speed) | -     |   -69 |   -67 | dB     |
| THD        | Total harmonic distortion |                                                                                           | Single ended     | Slow channel (max speed) | -     |   -71 |   -67 | dB     |
| THD        | Total harmonic distortion |                                                                                           | Single ended     | Fast channel (max speed) | -     |   -72 |   -71 | dB     |
| THD        | Total harmonic distortion | Voltage scaling Range 1                                                                   | Single ended     | Slow channel (max speed) | -     |   -72 |   -71 | dB     |

1. Guaranteed by design.

2. ADC DC accuracy values are measured after internal calibration.
3. ADC accuracy vs. negative Injection Current: Injecting negative current on any analog input pins should be avoided as this significantly reduces the accuracy of the conversion being performed on another analog input. It is recommended to add a Schottky diode (pin to ground) to analog pins which may potentially inject negative current.
4. The I/O analog switch voltage booster is enable when V DDA  &lt; 2.4 V (BOOSTEN = 1 in the SYSCFG\_CFGR1 when VDDA  &lt; 2.4 V). It is disable when V DDA ≥ 2.4 V. No oversampling.

<!-- image -->

176

Table 71. ADC accuracy - limited test conditions 4 (1)(2)(3)

| Sym- bol   | Parameter                             | Conditions (4)                                                | Conditions (4)            | Conditions (4)           | Min   |   Typ | Max   | Unit   |
|------------|---------------------------------------|---------------------------------------------------------------|---------------------------|--------------------------|-------|-------|-------|--------|
| ET         | Total unadjusted error                | ADC clock frequency ≤ 26 MHz, 1.65 V ≤ V DDA = VREF+ ≤ 3.6 V, | Single ended              | Fast channel (max speed) | -     |   5   | 5.4   |        |
| ET         | Total unadjusted error                |                                                               | Single ended              | Slow channel (max speed) | -     |   4   | 5     |        |
| ET         | Total unadjusted error                |                                                               | Differential              | Fast channel (max speed) | -     |   4   | 5     |        |
| ET         | Total unadjusted error                |                                                               | Differential              | Slow channel (max speed) | -     |   3.5 | 4.5   |        |
| EO         | Offset error                          |                                                               | Single ended              | Fast channel (max speed) | -     |   2   | 4     |        |
| EO         | Offset error                          |                                                               | Single ended              | Slow channel (max speed) | -     |   2   | 4     |        |
| EO         | Offset error                          |                                                               | Differential              | Fast channel (max speed) | -     |   2   | 3.5   |        |
| EO         | Offset error                          |                                                               | Differential              | Slow channel (max speed) | -     |   2   | 3.5   |        |
| EG         | Gain error                            |                                                               | Single ended              | Fast channel (max speed) | -     |   4   | 4.5   |        |
| EG         | Gain error                            |                                                               | Single ended              | Slow channel (max speed) | -     |   4   | 4.5   |        |
| EG         | Gain error                            |                                                               | Differential              | Fast channel (max speed) | -     |   3   | 4     | LSB    |
| EG         | Gain error                            |                                                               | Differential              | Slow channel (max speed) | -     |   3   | 4     |        |
| ED         | Differential linearity error          |                                                               | Single ended              | Fast channel (max speed) | -     |   1   | 1.5   |        |
| ED         | Differential linearity error          |                                                               | Single ended              | Slow channel (max speed) | -     |   1   | 1.5   |        |
| ED         | Differential linearity error          |                                                               | Differential              | Fast channel (max speed) | -     |   1   | 1.2   |        |
| ED         | Differential linearity error          |                                                               | Differential              | Slow channel (max speed) | -     |   1   | 1.2   |        |
| EL         | Integral linearity error              |                                                               | Single ended              | Fast channel (max speed) | -     |   2.5 | 3     |        |
| EL         | Integral linearity error              | Voltage scaling Range 2                                       | Single ended              | Slow channel (max speed) | -     |   2.5 | 3     |        |
| EL         | Integral linearity error              |                                                               | Differential              | Fast channel (max speed) | -     |   2   | 2.5   |        |
| EL         | Integral linearity error              |                                                               | Differential              | Slow channel (max speed) | -     |   2   | 2.5   |        |
| ENOB       | Effective number of bits              |                                                               | Single ended Differential | Fast channel (max speed) | 10.2  |  10.5 | -     | bits   |
| ENOB       | Effective number of bits              |                                                               | Single ended Differential | Slow channel (max speed) | 10.2  |  10.5 | -     | bits   |
| ENOB       | Effective number of bits              |                                                               |                           | Fast channel (max speed) | 10.6  |  10.7 | -     | bits   |
| ENOB       | Effective number of bits              |                                                               |                           | Slow channel (max speed) | 10.6  |  10.7 | -     | bits   |
| SINAD      | Signal-to- noise and distortion ratio |                                                               | Single ended              | Fast channel (max speed) | 63    |  65   | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                                                               | Single ended              | Slow channel (max speed) | 63    |  65   | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                                                               | Single ended              | Fast channel (max speed) | 65    |  66   | -     | dB     |
| SINAD      | Signal-to- noise and distortion ratio |                                                               | Single ended              | Slow channel (max speed) | 65    |  66   | -     | dB     |
| SNR        | Signal-to- noise ratio                |                                                               | Single ended              | Fast channel (max speed) | 64    |  65   | -     |        |
| SNR        | Signal-to- noise ratio                |                                                               | Single ended              | Slow channel (max speed) | 64    |  65   | -     |        |
| SNR        | Signal-to- noise ratio                |                                                               | Differential              | Fast channel (max speed) | 66    |  67   | -     |        |
| SNR        | Signal-to- noise ratio                |                                                               | Differential              | Slow channel (max speed) | 66    |  67   | -     |        |

<!-- image -->

Table 71. ADC accuracy - limited test conditions 4 (1)(2)(3)  (continued)

| Sym- bol   | Parameter                 | Conditions (4)                  | Conditions (4)   | Conditions (4)           | Min   |   Typ |   Max | Unit   |
|------------|---------------------------|---------------------------------|------------------|--------------------------|-------|-------|-------|--------|
| THD        | Total harmonic distortion | ADC clock frequency ≤ 26 MHz,   | Single ended     | Fast channel (max speed) | -     |   -71 |   -69 | dB     |
| THD        | Total harmonic distortion | ADC clock frequency ≤ 26 MHz,   | Single ended     | Slow channel (max speed) | -     |   -71 |   -69 | dB     |
| THD        | Total harmonic distortion | 1.65 V ≤ V DDA = VREF+ ≤ 3.6 V, | Differential     | Fast channel (max speed) | -     |   -73 |   -72 | dB     |
| THD        | Total harmonic distortion | 1.65 V ≤ V DDA = VREF+ ≤ 3.6 V, | Differential     | Slow channel (max speed) | -     |   -73 |   -72 | dB     |

1. Guaranteed by design.
2. ADC DC accuracy values are measured after internal calibration.
3. ADC accuracy vs. negative Injection Current: Injecting negative current on any analog input pins should be avoided as this significantly reduces the accuracy of the conversion being performed on another analog input. It is recommended to add a Schottky diode (pin to ground) to analog pins which may potentially inject negative current.
4. The I/O analog switch voltage booster is enable when V DDA  &lt; 2.4 V (BOOSTEN = 1 in the SYSCFG\_CFGR1 when VDDA  &lt; 2.4 V). It is disable when V DDA ≥ 2.4 V. No oversampling.

Figure 31. ADC accuracy characteristics

<!-- image -->

<!-- image -->

176

Figure 32. Typical connection diagram using the ADC

<!-- image -->

1. Refer to Table 66: ADC characteristics for the values of R AIN  and C ADC .
2. Cparasitic  represents the capacitance of the PCB (dependent on soldering and PCB layout quality) plus the pad capacitance (refer to Table 60: I/O static characteristics for the value of the pad capacitance). A high Cparasitic  value will downgrade conversion accuracy. To remedy this, f ADC  should be reduced.
3. Refer to Table 60: I/O static characteristics for the values of Ilkg.

## General PCB design guidelines

Power supply decoupling should be performed as shown in Figure 18: Power supply scheme . The 10 nF capacitor should be ceramic (good quality) and it should be placed as close as possible to the chip.

<!-- image -->

## 6.3.19 Digital-to-Analog converter characteristics

## Table 72. DAC characteristics (1)

| Symbol       | Parameter                                                                                                                                                                          | Conditions                                                                       | Conditions                                                                       | Min   | Typ   | Max          | Unit   |
|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------|-------|-------|--------------|--------|
| V DDA        | Analog supply voltage for DAC ON                                                                                                                                                   | DACoutput buffer OFF (no resistive load on DAC1_OUTx pin or internal connection) | DACoutput buffer OFF (no resistive load on DAC1_OUTx pin or internal connection) | 1.71  | -     | 3.6          | V      |
| V DDA        | Analog supply voltage for DAC ON                                                                                                                                                   | Other modes                                                                      | Other modes                                                                      | 1.80  | -     | 3.6          | V      |
| V REF+       | Positive reference voltage                                                                                                                                                         | DACoutput buffer OFF (no resistive load on DAC1_OUTx pin or internal connection) | DACoutput buffer OFF (no resistive load on DAC1_OUTx pin or internal connection) | 1.71  | -     | V DDA        | V      |
| V REF+       | Positive reference voltage                                                                                                                                                         | Other modes                                                                      | Other modes                                                                      | 1.80  | -     | V DDA        | V      |
| V REF-       | Negative reference voltage                                                                                                                                                         | -                                                                                | -                                                                                | V SSA | V SSA | V SSA        | V      |
| R L          | Resistive load                                                                                                                                                                     | DAC output buffer ON                                                             | connected to V SSA                                                               | 5     | -     | -            | k Ω    |
| R L          | Resistive load                                                                                                                                                                     | DAC output buffer ON                                                             | connected to V DDA                                                               | 25    | -     | -            | k Ω    |
| R O          | Output Impedance                                                                                                                                                                   | DAC output buffer OFF                                                            | DAC output buffer OFF                                                            | 9.6   | 11.7  | 13.8         | k Ω    |
| R BON        | Output impedance sample and hold mode, output buffer ON                                                                                                                            | V DD = 2.7 V                                                                     | V DD = 2.7 V                                                                     | -     | -     | 2            | k Ω    |
| R BON        | Output impedance sample and hold mode, output buffer ON                                                                                                                            | V DD = 2.0 V                                                                     | V DD = 2.0 V                                                                     | -     | -     | 3.5          | k Ω    |
| R BOFF       | Output impedance sample and hold mode, output buffer OFF                                                                                                                           | V DD = 2.7 V                                                                     | V DD = 2.7 V                                                                     | -     | -     | 16.5         | k Ω    |
| R BOFF       | Output impedance sample and hold mode, output buffer OFF                                                                                                                           | V DD = 2.0 V                                                                     | V DD = 2.0 V                                                                     | -     | -     | 18.0         | k Ω    |
| C L          | Capacitive load                                                                                                                                                                    | DAC output buffer ON                                                             | DAC output buffer ON                                                             | -     | -     | 50           | pF     |
| C SH         | Capacitive load                                                                                                                                                                    | Sample and hold mode                                                             | Sample and hold mode                                                             | -     | 0.1   | 1            | µF     |
| V DAC_OUT    | Voltage on DAC1_OUTx output                                                                                                                                                        | DAC output buffer ON                                                             | DAC output buffer ON                                                             | 0.2   | -     | V REF+ - 0.2 | V      |
| V DAC_OUT    | Voltage on DAC1_OUTx output                                                                                                                                                        | DAC output buffer OFF                                                            | DAC output buffer OFF                                                            | 0     | -     | V REF+       | V      |
| t SETTLING   | Settling time (full scale: for a 12-bit code transition between the lowest and the highest input codes when DAC1_OUTx reaches final value ±0.5LSB, ±1 LSB, ±2 LSB, ±4 LSB, ±8 LSB) | Normal mode DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                          | ±0.5 LSB                                                                         | -     | 1.7   | 3            | µs     |
| t SETTLING   | Settling time (full scale: for a 12-bit code transition between the lowest and the highest input codes when DAC1_OUTx reaches final value ±0.5LSB, ±1 LSB, ±2 LSB, ±4 LSB, ±8 LSB) | Normal mode DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                          | ±1 LSB                                                                           | -     | 1.6   | 2.9          | µs     |
| t SETTLING   | Settling time (full scale: for a 12-bit code transition between the lowest and the highest input codes when DAC1_OUTx reaches final value ±0.5LSB, ±1 LSB, ±2 LSB, ±4 LSB, ±8 LSB) | Normal mode DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                          | ±2 LSB                                                                           | -     | 1.55  | 2.85         | µs     |
| t SETTLING   | Settling time (full scale: for a 12-bit code transition between the lowest and the highest input codes when DAC1_OUTx reaches final value ±0.5LSB, ±1 LSB, ±2 LSB, ±4 LSB, ±8 LSB) | Normal mode DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                          | ±4 LSB                                                                           | -     | 1.48  | 2.8          | µs     |
| t SETTLING   | Settling time (full scale: for a 12-bit code transition between the lowest and the highest input codes when DAC1_OUTx reaches final value ±0.5LSB, ±1 LSB, ±2 LSB, ±4 LSB, ±8 LSB) | Normal mode DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                          | ±8 LSB                                                                           | -     | 1.4   | 2.75         | µs     |
| t SETTLING   | Settling time (full scale: for a 12-bit code transition between the lowest and the highest input codes when DAC1_OUTx reaches final value ±0.5LSB, ±1 LSB, ±2 LSB, ±4 LSB, ±8 LSB) | Normal mode DAC output buffer OFF, ±1LSB, CL = 10 pF                             | Normal mode DAC output buffer OFF, ±1LSB, CL = 10 pF                             | -     | 2     | 2.5          | µs     |
| t WAKEUP (2) | Wakeup time from off state (setting the ENx bit in the DAC Control register) until final value ±1 LSB                                                                              | Normal mode DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                          | Normal mode DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                          | -     | 4.2   | 7.5          | µs     |
| t WAKEUP (2) | Wakeup time from off state (setting the ENx bit in the DAC Control register) until final value ±1 LSB                                                                              | Normal mode DAC output buffer OFF, CL ≤ 10 pF                                    | Normal mode DAC output buffer OFF, CL ≤ 10 pF                                    | -     | 2     | 5            | µs     |
| PSRR         | V DDA supply rejection ratio                                                                                                                                                       | Normal mode DAC output buffer ON CL ≤ 50 pF, RL = 5 k Ω , DC                     | Normal mode DAC output buffer ON CL ≤ 50 pF, RL = 5 k Ω , DC                     | -     | -80   | -28          | dB     |

<!-- image -->

176

Table 72. DAC characteristics (1)  (continued)

| Symbol      | Parameter                                                                                                                                                                                                               | Conditions                                             | Conditions                                    | Min   | Typ                       | Max                       | Unit   |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|-----------------------------------------------|-------|---------------------------|---------------------------|--------|
| T W_to_W    | Minimal time between two consecutive writes into the DAC_DORx register to guarantee a correct DAC1_OUTx for a small variation of the input code (1 LSB) DAC_MCR:MODEx[2:0] = 000 or 001 DAC_MCR:MODEx[2:0] = 010 or 011 | CL ≤ 50 pF, RL CL ≤ 10 pF                              | ≥ 5 k Ω                                       | 1 1.4 | -                         | -                         | µs     |
| t SAMP      | Sampling time in sample and hold mode (code transition between the lowest input code and the highest input code when DAC1_OUTxreaches final value ±1LSB)                                                                | DAC1_OUTx pin connected                                | DAC output buffer ON, C SH = 100 nF           | -     | 0.7                       | 3.5                       | ms     |
| t SAMP      | Sampling time in sample and hold mode (code transition between the lowest input code and the highest input code when DAC1_OUTxreaches final value ±1LSB)                                                                | DAC1_OUTx pin connected                                | DAC output buffer OFF, C SH = 100 nF          | -     | 10.5                      | 18                        | ms     |
| t SAMP      | Sampling time in sample and hold mode (code transition between the lowest input code and the highest input code when DAC1_OUTxreaches final value ±1LSB)                                                                | DAC1_OUTx pin not connected (internal connection only) | DAC output buffer OFF                         | -     | 2                         | 3.5                       | µs     |
| I leak      | Output leakage current                                                                                                                                                                                                  | Sample and hold mode, DAC1_OUTx pin connected          | Sample and hold mode, DAC1_OUTx pin connected | -     | -                         | - (3)                     | nA     |
| CI int      | Internal sample and hold capacitor                                                                                                                                                                                      | -                                                      | -                                             | 5.2   | 7                         | 8.8                       | pF     |
| t TRIM      | Middle code offset trim time                                                                                                                                                                                            | DAC output buffer ON                                   | DAC output buffer ON                          | 50    | -                         | -                         | µs     |
| V offset    | Middle code offset for 1 trim code step                                                                                                                                                                                 | V REF+ = 3.6 V                                         | V REF+ = 3.6 V                                | -     | 1500                      | -                         | µV     |
| V offset    | Middle code offset for 1 trim code step                                                                                                                                                                                 | V REF+ = 1.8 V                                         | V REF+ = 1.8 V                                | -     | 750                       | -                         | µV     |
| I DDA (DAC) | DAC consumption from V DDA                                                                                                                                                                                              | DAC output                                             | No load, middle code (0x800)                  | -     | 315                       | 500                       | µA     |
| I DDA (DAC) | DAC consumption from V DDA                                                                                                                                                                                              | buffer ON                                              | No load, worst code (0xF1C)                   | -     | 450                       | 670                       | µA     |
| I DDA (DAC) | DAC consumption from V DDA                                                                                                                                                                                              | DAC output buffer OFF                                  | No load, middle code (0x800)                  | -     | -                         | 0.2                       | µA     |
| I DDA (DAC) | DAC consumption from V DDA                                                                                                                                                                                              | Sample and hold mode, C SH = 100 nF                    | Sample and hold mode, C SH = 100 nF           | -     | 315 ₓ Ton/(Ton +Toff) (4) | 670 ₓ Ton/(Ton +Toff) (4) | µA     |

<!-- image -->

Table 72. DAC characteristics (1)  (continued)

| Symbol      | Parameter                   | Conditions                                                  | Conditions                                                  | Min   | Typ                       | Max                       | Unit   |
|-------------|-----------------------------|-------------------------------------------------------------|-------------------------------------------------------------|-------|---------------------------|---------------------------|--------|
| I DDV (DAC) | DAC consumption from V REF+ | DAC output buffer ON                                        | No load, middle code (0x800)                                | -     | 185                       | 240                       | µA     |
| I DDV (DAC) | DAC consumption from V REF+ | DAC output buffer ON                                        | No load, worst code (0xF1C)                                 | -     | 340                       | 400                       | µA     |
| I DDV (DAC) | DAC consumption from V REF+ | DAC output buffer OFF                                       | No load, middle code (0x800)                                | -     | 155                       | 205                       | µA     |
| I DDV (DAC) | DAC consumption from V REF+ | Sample and hold mode, buffer ON, C SH = 100 nF, worst case  | Sample and hold mode, buffer ON, C SH = 100 nF, worst case  | -     | 185 ₓ Ton/(Ton +Toff) (4) | 400 ₓ Ton/(Ton +Toff) (4) | µA     |
| I DDV (DAC) | DAC consumption from V REF+ | Sample and hold mode, buffer OFF, C SH = 100 nF, worst case | Sample and hold mode, buffer OFF, C SH = 100 nF, worst case | -     | 155 ₓ Ton/(Ton +Toff) (4) | 205 ₓ Ton/(Ton +Toff) (4) | µA     |

1. Guaranteed by design.
2. In buffered mode, the output can overshoot above the final value for low input code (starting from min value).
3. Refer to Table 60: I/O static characteristics .
4. Ton is the Refresh phase duration. Toff is the Hold phase duration. Refer to RM0394 reference manual for more details.
1. The DAC integrates an output buffer that can be used to reduce the output impedance and to drive external loads directly without the use of an external operational amplifier. The buffer can be bypassed by configuring the BOFFx bit in the DAC\_CR register.

Figure 33. 12-bit buffered / non-buffered DAC

<!-- image -->

<!-- image -->

176

.

## Table 73. DAC accuracy (1)

| Symbol    | Parameter                                    | Conditions                                                    |                                                               | Min        | Typ        | Max        | Unit   |
|-----------|----------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------------|------------|------------|------------|--------|
| DNL       | Differential non linearity (2)               | DAC output buffer ON                                          | DAC output buffer ON                                          | -          | -          | ±2         | LSB    |
| DNL       | Differential non linearity (2)               | DAC output buffer OFF                                         | DAC output buffer OFF                                         | -          | -          | ±2         | LSB    |
| -         | monotonicity                                 | 10 bits                                                       | 10 bits                                                       | guaranteed | guaranteed | guaranteed | LSB    |
| INL       | Integral non linearity (3)                   | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | -          | -          | ±4         | LSB    |
| INL       | Integral non linearity (3)                   | DAC output buffer OFF CL ≤ 50 pF, no RL                       | DAC output buffer OFF CL ≤ 50 pF, no RL                       | -          | -          | ±4         | LSB    |
| Offset    | Offset error at code 0x800 (3)               | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | V REF+ = 3.6 V                                                | -          | -          | ±12        | LSB    |
| Offset    | Offset error at code 0x800 (3)               | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | V REF+ = 1.8 V                                                | -          | -          | ±25        | LSB    |
| Offset    | Offset error at code 0x800 (3)               | DAC output buffer OFF CL ≤ 50 pF, no RL                       | DAC output buffer OFF CL ≤ 50 pF, no RL                       | -          | -          | ±8         | LSB    |
| Offset1   | Offset error at code 0x001 (4)               | DAC output buffer OFF CL ≤ 50 pF, no RL                       | DAC output buffer OFF CL ≤ 50 pF, no RL                       | -          | -          | ±5         | LSB    |
| OffsetCal | Offset Error at code 0x800 after calibration | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | V REF+ = 3.6 V                                                | -          | -          | ±5         | LSB    |
| OffsetCal | Offset Error at code 0x800 after calibration | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | V REF+ = 1.8 V                                                | -          | -          | ±7         | LSB    |
| Gain      | Gain error (5)                               | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | -          | -          | ±0.5       | %      |
| Gain      | Gain error (5)                               | DAC output buffer OFF CL ≤ 50 pF, no RL                       | DAC output buffer OFF CL ≤ 50 pF, no RL                       | -          | -          | ±0.5       | %      |
| TUE       | Total unadjusted error                       | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | -          | -          | ±30        | LSB    |
| TUE       | Total unadjusted error                       | DAC output buffer OFF CL ≤ 50 pF, no RL                       | DAC output buffer OFF CL ≤ 50 pF, no RL                       | -          | -          | ±12        | LSB    |
| TUECal    | Total unadjusted error after calibration     | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω                   | -          | -          | ±23        | LSB    |
| SNR       | Signal-to-noise ratio                        | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω 1 kHz, BW 500 kHz | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω 1 kHz, BW 500 kHz | -          | 71.2       | -          | dB     |
| SNR       | Signal-to-noise ratio                        | DAC output buffer OFF CL ≤ 50 pF, no RL, 1 kHz BW 500 kHz     | DAC output buffer OFF CL ≤ 50 pF, no RL, 1 kHz BW 500 kHz     | -          | 71.6       | -          | dB     |
| THD       | Total harmonic distortion                    | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω , 1 kHz           | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω , 1 kHz           | -          | -78        | -          | dB     |
| THD       | Total harmonic distortion                    | DAC output buffer OFF CL ≤ 50 pF, no RL, 1 kHz                | DAC output buffer OFF CL ≤ 50 pF, no RL, 1 kHz                | -          | -79        | -          | dB     |

<!-- image -->

Table 73. DAC accuracy (1)  (continued)

| Symbol   | Parameter                            | Conditions                                          | Min   |   Typ | Max   | Unit   |
|----------|--------------------------------------|-----------------------------------------------------|-------|-------|-------|--------|
| SINAD    | Signal-to-noise and distortion ratio | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω , 1 kHz | -     |  70.4 | -     | dB     |
| SINAD    | Signal-to-noise and distortion ratio | DAC output buffer OFF CL ≤ 50 pF, no RL, 1 kHz      | -     |  71   | -     | dB     |
| ENOB     | Effective number of bits             | DAC output buffer ON CL ≤ 50 pF, RL ≥ 5 k Ω , 1 kHz | -     |  11.4 | -     | bits   |
| ENOB     | Effective number of bits             | DAC output buffer OFF CL ≤ 50 pF, no RL, 1 kHz      | -     |  11.5 | -     | bits   |

1. Guaranteed by design.

2. Difference between two consecutive codes - 1 LSB.

3. Difference between measured value at Code i and the value at Code i on a line drawn between Code 0 and last Code 4095.
4. Difference between the value measured at Code (0x001) and the ideal value.
5. Difference between ideal slope of the transfer function and measured slope computed from code 0x000 and 0xFFF when buffer is OFF, and from code giving 0.2 V and (V REF+  - 0.2) V when buffer is ON.

<!-- image -->

176

## 6.3.20 Voltage reference buffer characteristics

## Table 74. VREFBUF characteristics (1)

| Symbol        | Parameter                                                                     | Conditions              | Conditions             | Min           | Typ   | Max                   | Unit    |
|---------------|-------------------------------------------------------------------------------|-------------------------|------------------------|---------------|-------|-----------------------|---------|
| V DDA         | Analog supply voltage                                                         | Normal mode             | V RS = 0               | 2.4           | -     | 3.6                   | V       |
| V DDA         | Analog supply voltage                                                         | Normal mode             | V RS = 1               | 2.8           | -     | 3.6                   | V       |
| V DDA         | Analog supply voltage                                                         | Degraded mode (2)       | V RS = 0               | 1.65          | -     | 2.4                   | V       |
| V DDA         | Analog supply voltage                                                         | Degraded mode (2)       | V RS = 1               | 1.65          | -     | 2.8                   | V       |
| V REFBUF_ OUT | Voltage reference output                                                      | Normal mode             | V RS = 0               | 2.046 (3)     | 2.048 | 2.049 (3)             | V       |
| V REFBUF_ OUT | Voltage reference output                                                      | Normal mode             | V RS = 1               | 2.498 (3)     | 2.5   | 2.502 (3)             | V       |
| V REFBUF_ OUT | Voltage reference output                                                      | Degraded mode (2)       | V RS = 0               | V DDA -150 mV | -     | V DDA                 | V       |
| V REFBUF_ OUT | Voltage reference output                                                      | Degraded mode (2)       | V RS = 1               | V DDA -150 mV | -     | V DDA                 | V       |
| TRIM          | Trim step resolution                                                          | -                       | -                      | -             | ±0.05 | ±0.1                  | %       |
| CL            | Load capacitor                                                                | -                       | -                      | 0.5           | 1     | 1.5                   | µF      |
| esr           | Equivalent Serial Resistor of Cload                                           | -                       | -                      | -             | -     | 2                     | Ω       |
| I load        | Static load current                                                           | -                       | -                      | -             | -     | 4                     | mA      |
| I line_reg    | Line regulation                                                               | 2.8 V ≤ V DDA ≤ 3.6 V   | I load = 500 µA        | -             | 200   | 1000                  | ppm/V   |
| I line_reg    | Line regulation                                                               | 2.8 V ≤ V DDA ≤ 3.6 V   | I load = 4 mA          | -             | 100   | 500                   | ppm/V   |
| I load_reg    | Load regulation                                                               | 500 μ A ≤ I load ≤ 4 mA | Normal mode            | -             | 50    | 500                   | ppm/mA  |
| T Coeff       | Temperature coefficient                                                       | -40 °C < T J < +125 °C  | -40 °C < T J < +125 °C | -             | -     | T coeff_ vrefint + 50 | ppm/ °C |
| T Coeff       | Temperature coefficient                                                       | 0 °C < T J < +50 °C     | 0 °C < T J < +50 °C    | -             | -     | T coeff_ vrefint + 50 | ppm/ °C |
| PSRR          | Power supply rejection                                                        | DC                      | DC                     | 40            | 60    | -                     | dB      |
| PSRR          | Power supply rejection                                                        | 100 kHz                 | 100 kHz                | 25            | 40    | -                     | dB      |
| t START       | Start-up time                                                                 | CL = 0.5 µF (4)         | CL = 0.5 µF (4)        | -             | 300   | 350                   | µs      |
| t START       | Start-up time                                                                 | CL = 1.1 µF (4)         | CL = 1.1 µF (4)        | -             | 500   | 650                   | µs      |
| t START       | Start-up time                                                                 | CL = 1.5 µF (4)         | CL = 1.5 µF (4)        | -             | 650   | 800                   | µs      |
| I INRUSH      | Control of maximum DC current drive on VREFBUF_ OUT during start-up phase (5) | -                       | -                      | -             | 8     | -                     | mA      |

<!-- image -->

Table 74. VREFBUF characteristics (1)  (continued)

| Symbol           | Parameter                      | Conditions      | Min   |   Typ |   Max | Unit   |
|------------------|--------------------------------|-----------------|-------|-------|-------|--------|
| I DDA (VREF BUF) | VREFBUF consumption from V DDA | I load = 0 µA   | -     |    16 |    25 | µA     |
| I DDA (VREF BUF) | VREFBUF consumption from V DDA | I load = 500 µA | -     |    18 |    30 | µA     |
| I DDA (VREF BUF) | VREFBUF consumption from V DDA | I load = 4 mA   | -     |    35 |    50 | µA     |

1. Guaranteed by design, unless otherwise specified.

2. In degraded mode, the voltage reference buffer can not maintain accurately the output voltage which will follow (V DDA  drop voltage).

3. Guaranteed by test in production.
4. The capacitive load must include a 100 nF capacitor in order to cut-off the high frequency noise.
5. To correctly control the VREFBUF inrush current during start-up phase and scaling change, the V DDA  voltage should be in the range [2.4 V to 3.6 V] and [2.8 V to 3.6 V] respectively for V RS  = 0 and V RS  = 1.

<!-- image -->

176

## 6.3.21 Comparator characteristics

## Table 75. COMP characteristics (1)

| Symbol         | Parameter                                                        | Conditions                           |                      | Min Typ   | Max      | Unit   |
|----------------|------------------------------------------------------------------|--------------------------------------|----------------------|-----------|----------|--------|
| V DDA          | Analog supply voltage                                            | -                                    | 1.62                 | -         | 3.6      | V      |
| V IN           | Comparator input voltage range                                   | -                                    | 0                    | -         | V DDA    | V      |
| V BG (2)       | Scaler input voltage                                             | -                                    | V REFINT             | V REFINT  | V REFINT | V      |
| V SC           | Scaler offset voltage                                            | -                                    | -                    | ±5        | ±10      | mV     |
| I DDA (SCALER) | Scaler static consumption from V DDA                             | BRG_EN=0 (bridge disable)            | -                    | 200       | 300      | nA     |
| I DDA (SCALER) | Scaler static consumption from V DDA                             | BRG_EN=1 (bridge enable)             | -                    | 0.8       | 1        | µA     |
| t START_SCALER | Scaler startup time                                              | -                                    | -                    | 100       | 200      | µs     |
| t START        | Comparator startup time to reach propagation delay specification | High-speed V DDA ≥ 2.7 V             | -                    | -         | 5        | µs     |
| t START        | Comparator startup time to reach propagation delay specification | mode V DDA < 2.7 V                   | -                    | -         | 7        | µs     |
| t START        | Comparator startup time to reach propagation delay specification | Medium mode V DDA ≥ 2.7 V            | -                    | -         | 15       | µs     |
| t START        | Comparator startup time to reach propagation delay specification | V DDA < 2.7 V                        | -                    | -         | 25       | µs     |
| t START        | Comparator startup time to reach propagation delay specification | Ultra-low-power mode                 | -                    | -         | 40       | µs     |
| t D (3)        | Propagation delay with 100 mV overdrive                          | High-speed V DDA ≥ 2.7 V V DDA < 2.7 | -                    | 55        | 80       | ns     |
| t D (3)        | Propagation delay with 100 mV overdrive                          | mode V                               | -                    | 65        | 100      | ns     |
| t D (3)        | Propagation delay with 100 mV overdrive                          | Medium mode                          | -                    | 0.55      | 0.9      | µs     |
| t D (3)        | Propagation delay with 100 mV overdrive                          | Ultra-low-power mode                 | Ultra-low-power mode | - 4       | 7        | µs     |
| V offset       | Comparator offset error                                          | Full common mode range -             | -                    | ±5        | ±20      | mV     |
| V hys          | Comparator hysteresis                                            | No hysteresis                        | No hysteresis        | - 0       | -        | mV     |
| V hys          | Comparator hysteresis                                            | Low hysteresis                       | Low hysteresis       | - 8       | -        | mV     |
| V hys          | Comparator hysteresis                                            | Medium hysteresis                    | Medium hysteresis    | - 15      | -        | mV     |
| V hys          | Comparator hysteresis                                            | High hysteresis                      | High hysteresis      | - 27      | -        | mV     |

<!-- image -->

Table 75. COMP characteristics (1)  (continued)

| Symbol       | Parameter                         | Conditions            | Conditions                                  | Min   | Typ   | Max   | Unit   |
|--------------|-----------------------------------|-----------------------|---------------------------------------------|-------|-------|-------|--------|
| I DDA (COMP) | Comparator consumption from V DDA | Ultra-low- power mode | Static                                      | -     | 400   | 600   | nA     |
| I DDA (COMP) | Comparator consumption from V DDA | Ultra-low- power mode | With 50 kHz ±100 mV overdrive square signal | -     | 1200  | -     | nA     |
| I DDA (COMP) | Comparator consumption from V DDA | Medium mode           | Static                                      | -     | 5     | 7     | µA     |
| I DDA (COMP) | Comparator consumption from V DDA | Medium mode           | With 50 kHz ±100 mV overdrive square signal | -     | 6     | -     | µA     |
| I DDA (COMP) | Comparator consumption from V DDA | High-speed mode       | Static                                      | -     | 70    | 100   | µA     |
| I DDA (COMP) | Comparator consumption from V DDA | High-speed mode       | With 50 kHz ±100 mV overdrive square signal | -     | 75    | -     | µA     |
| I bias       | Comparator input bias current     | -                     |                                             | -     | -     | - (4) | nA     |

1. Guaranteed by design, unless otherwise specified.

2. Refer to Table 25: Embedded internal voltage reference .

3. Guaranteed by characterization results.

4. Mostly I/O leakage when used in analog mode. Refer to I lkg  parameter in Table 60: I/O static characteristics .

## 6.3.22 Operational amplifiers characteristics

Table 76.  OPAMP characteristics (1)

| Symbol                    | Parameter                                                   | Conditions                | Min   | Typ   | Max   | Unit   |
|---------------------------|-------------------------------------------------------------|---------------------------|-------|-------|-------|--------|
| V DDA                     | Analog supply voltage (2)                                   | -                         | 1.8   | -     | 3.6   | V      |
| CMIR                      | Common mode input range                                     | -                         | 0     | -     | V DDA | V      |
| VI OFFSET                 | Input offset voltage                                        | 25 °C, No Load on output. | -     | -     | ±1.5  | mV     |
| VI OFFSET                 | Input offset voltage                                        | All voltage/Temp.         | -     | -     | ±3    | mV     |
| ∆ VI OFFSET               | Input offset voltage drift                                  | Normal mode               | -     | ±5    | -     | μ V/°C |
| ∆ VI OFFSET               | Input offset voltage drift                                  | Low-power mode            | -     | ±10   | -     | μ V/°C |
| TRIMOFFSETP TRIMLPOFFSETP | Offset trim step at low common input voltage (0.1 ₓ V DDA ) | -                         | -     | 0.8   | 1.1   | mV     |
| TRIMOFFSETN TRIMLPOFFSETN | Offset trim step at highcommon input voltage (0.9 ₓ V DDA ) | -                         | -     | 1     | 1.35  | mV     |

<!-- image -->

176

Table 76.  OPAMP characteristics (1)  (continued)

| Symbol      | Parameter                                                 | Conditions     | Conditions                                    | Min         | Typ   | Max   | Unit   |
|-------------|-----------------------------------------------------------|----------------|-----------------------------------------------|-------------|-------|-------|--------|
| I LOAD      | Drive current                                             | Normal mode    | V DDA ≥ 2 V                                   | -           | -     | 500   | µA     |
| I LOAD      | Drive current                                             | Low-power mode | V DDA ≥ 2 V                                   | -           | -     | 100   | µA     |
| I LOAD_PGA  | Drive current in PGAmode                                  | Normal mode    | V DDA ≥ 2 V                                   | -           | -     | 450   | µA     |
| I LOAD_PGA  | Drive current in PGAmode                                  | Low-power mode | V DDA ≥ 2 V                                   | -           | -     | 50    | µA     |
| R LOAD      | Resistive load (connected to VSSAor to VDDA)              | Normal mode    | V DDA < 2 V                                   | 4           | -     | -     | k Ω    |
| R LOAD      | Resistive load (connected to VSSAor to VDDA)              | Low-power mode | V DDA < 2 V                                   | 20          | -     | -     | k Ω    |
| R LOAD_PGA  | Resistive load in PGAmode (connected to VSSAor to V DDA ) | Normal mode    | V DDA < 2 V                                   | 4.5         | -     | -     | k Ω    |
| R LOAD_PGA  | Resistive load in PGAmode (connected to VSSAor to V DDA ) | Low-power mode | V DDA < 2 V                                   | 40          | -     | -     | k Ω    |
| C LOAD      | Capacitive load                                           |                | -                                             | -           | -     | 50    | pF     |
| CMRR        | Common mode rejection ratio                               | Normal mode    |                                               | -           | -85   | -     | dB     |
| CMRR        | Common mode rejection ratio                               | Low-power mode |                                               | -           | -90   | -     | dB     |
| PSRR        | Power supply rejection ratio                              | Normal mode    | C LOAD ≤ 50 pf, R LOAD ≥ 4 k Ω DC             | 70          | 85    | -     | dB     |
| PSRR        | Power supply rejection ratio                              | Low-power mode | C LOAD ≤ 50 pf, R LOAD ≥ 20 k Ω DC            | 72          | 90    | -     | dB     |
| GBW         | Gain Bandwidth Product                                    | Normal mode    | V DDA ≥ 2.4 V (OPA_RANGE = 1) V < 2.4 V       | 550         | 1600  | 2200  | kHz    |
| GBW         | Gain Bandwidth Product                                    | Low-power mode | V DDA ≥ 2.4 V (OPA_RANGE = 1) V < 2.4 V       | 100         | 420   | 600   | kHz    |
| GBW         | Gain Bandwidth Product                                    | Normal mode    | DDA (OPA_RANGE = 0)                           | 250         | 700   | 950   | kHz    |
| GBW         | Gain Bandwidth Product                                    | Low-power mode | DDA (OPA_RANGE = 0)                           | 40          | 180   | 280   | kHz    |
| SR (3)      | Slew rate (from 10 and 90% of output voltage)             | Normal mode    |                                               | -           | 700   | -     | V/ms   |
| SR (3)      | Slew rate (from 10 and 90% of output voltage)             | Low-power mode | V DDA ≥ 2.4 V                                 | -           | 180   | -     | V/ms   |
| SR (3)      | Slew rate (from 10 and 90% of output voltage)             | Normal mode    | V DDA < 2.4 V                                 | -           | 300   | -     | V/ms   |
| SR (3)      | Slew rate (from 10 and 90% of output voltage)             | Low-power mode | V DDA < 2.4 V                                 | -           | 80    | -     | V/ms   |
| AO          | Open loop gain                                            | Normal mode    |                                               | 55          | 110   | -     | dB     |
| AO          | Open loop gain                                            | Low-power mode |                                               | 45          | 110   | -     | dB     |
| V OHSAT (3) | High saturation voltage                                   | Normal mode    | I load = max or R load = min Input at V DDA . | V DDA - 100 | -     | -     | mV     |
| V OHSAT (3) | High saturation voltage                                   | Low-power mode | I load = max or R load = min Input at V DDA . | V DDA - 50  | -     | -     | mV     |
| V OLSAT (3) | Low saturation voltage                                    | Normal mode    | I load = max or R load = min Input at 0.      | -           | -     | 100   |        |
| V OLSAT (3) | Low saturation voltage                                    | Low-power mode | I load = max or R load = min Input at 0.      | -           | -     | 50    |        |
| φ m         | Phase margin                                              | Normal mode    |                                               | -           | 74    | -     | °      |
| φ m         | Phase margin                                              | Low-power mode |                                               | -           | 66    | -     | °      |

<!-- image -->

Table 76.  OPAMP characteristics (1)  (continued)

| Symbol        | Parameter                                        | Conditions            | Conditions                                             | Min   | Typ     | Max   | Unit     |
|---------------|--------------------------------------------------|-----------------------|--------------------------------------------------------|-------|---------|-------|----------|
| GM            | Gain margin                                      | Normal mode           | Normal mode                                            | -     | 13      | -     | dB       |
| GM            | Gain margin                                      | Low-power mode        | Low-power mode                                         | -     | 20      | -     | dB       |
| t WAKEUP      | Wake up time from OFF state.                     | Normal mode           | C LOAD ≤ 50 pf, R LOAD ≥ 4 k Ω follower configuration  | -     | 5       | 10    | µs       |
| t WAKEUP      | Wake up time from OFF state.                     | Low-power mode        | C LOAD ≤ 50 pf, R LOAD ≥ 20 k Ω follower configuration | -     | 10      | 30    | µs       |
| I bias        | OPAMP input bias current                         | General purpose input | General purpose input                                  | -     | -       | - (4) | nA       |
| PGAgain (3)   | Non inverting gain value                         |                       |                                                        | -     | 2       | -     | -        |
| PGAgain (3)   | Non inverting gain value                         | -                     | -                                                      | -     | 4       | -     | -        |
| PGAgain (3)   | Non inverting gain value                         |                       |                                                        | -     | 16      | -     | -        |
| R network     | R2/R1 internal resistance values in PGA mode (5) | PGAGain = 2           | PGAGain = 2                                            | -     | 80/80   | -     | k Ω /k Ω |
| R network     | R2/R1 internal resistance values in PGA mode (5) | PGAGain = 4           | PGAGain = 4                                            | -     | 120/ 40 | -     | k Ω /k Ω |
| R network     | R2/R1 internal resistance values in PGA mode (5) | PGAGain = 8           | PGAGain = 8                                            | -     | 140/ 20 | -     | k Ω /k Ω |
| R network     | R2/R1 internal resistance values in PGA mode (5) | PGAGain = 16          | PGAGain = 16                                           | -     | 150/ 10 | -     | k Ω /k Ω |
| Delta R       | Resistance variation (R1 or R2)                  | -                     | -                                                      | -15   | -       | 15    | %        |
| PGAgain error | PGAgain error                                    | -                     | -                                                      | -1    | -       | 1     | % MHz    |
| PGABW         | PGAbandwidth for different non inverting gain    | Gain = 2              | -                                                      | -     | GBW/ 2  | -     |          |
| PGABW         | PGAbandwidth for different non inverting gain    | Gain = 4              | -                                                      | -     | GBW/ 4  | -     |          |
| PGABW         | PGAbandwidth for different non inverting gain    | Gain = 8              | -                                                      | -     | GBW/ 8  | -     |          |
| PGABW         | PGAbandwidth for different non inverting gain    | Gain = 16             | -                                                      | -     | GBW/ 16 | -     |          |

<!-- image -->

176

Table 76.  OPAMP characteristics (1)  (continued)

| Symbol            | Parameter                    | Conditions     | Conditions                           | Min   |   Typ | Max   | Unit     |
|-------------------|------------------------------|----------------|--------------------------------------|-------|-------|-------|----------|
| en                | Voltage noise density        | Normal mode    | at 1 kHz, Output loaded with 4 k Ω   | -     |   500 | -     | nV/ √ Hz |
| en                | Voltage noise density        | Low-power mode | at 1 kHz, Output loaded with 20 k Ω  | -     |   600 | -     | nV/ √ Hz |
| en                | Voltage noise density        | Normal mode    | at 10 kHz, Output loaded with 4 k Ω  | -     |   180 | -     | nV/ √ Hz |
| en                | Voltage noise density        | Low-power mode | at 10 kHz, Output loaded with 20 k Ω | -     |   290 | -     | nV/ √ Hz |
| I DDA (OPAMP) (3) | OPAMP consumption from V DDA | Normal mode    | no Load, quiescent mode              | -     |   120 | 260   | µA       |
| I DDA (OPAMP) (3) | OPAMP consumption from V DDA | Low-power mode | no Load, quiescent mode              | -     |    45 | 100   | µA       |

1. Guaranteed by design, unless otherwise specified.
2. The temperature range is limited to 0 °C-125 °C when V DDA  is below 2 V
3. Guaranteed by characterization results.
4. Mostly I/O leakage, when used in analog mode. Refer to I lkg  parameter in Table 60: I/O static characteristics .
5. R2 is the internal resistance between OPAMP output and OPAMP inverting input. R1 is the internal resistance between OPAMP inverting input and ground. The PGA gain =1+R2/R1

## 6.3.23 Temperature sensor characteristics

Table 77. TS characteristics

| Symbol               | Parameter                                                      | Min   | Typ   | Max   | Unit   |
|----------------------|----------------------------------------------------------------|-------|-------|-------|--------|
| T L (1)              | V TS linearity with temperature                                | -     | ±1    | ±2    | °C     |
| Avg_Slope (2)        | Average slope                                                  | 2.3   | 2.5   | 2.7   | mV/°C  |
| V 30                 | Voltage at 30°C (±5 °C) (3)                                    | 0.742 | 0.76  | 0.785 | V      |
| t START (TS_BUF) (1) | Sensor Buffer Start-up time in continuous mode (4)             | -     | 8     | 15    | µs     |
| t START (1)          | Start-up time when entering in continuous mode (4)             | -     | 70    | 120   | µs     |
| t S_temp (1)         | ADC sampling time when reading the temperature                 | 5     | -     | -     | µs     |
| I DD (TS) (1)        | Temperature sensor consumption from V DD , when selected byADC | -     | 4.7   | 7     | µA     |

1. Guaranteed by design.
2. Guaranteed by characterization results.
3. Measured at V DDA  = 3.0 V ±10 mV. The V 30  ADC conversion result is stored in the TS\_CAL1 byte. Refer to Table 8: Temperature sensor calibration values .
4. Continuous mode means Run/Sleep modes, or temperature sensor enable in Low-power run/Low-power sleep modes.

<!-- image -->

## 6.3.24 VBAT  monitoring characteristics

Table 78. V BAT  monitoring characteristics

| Symbol       | Parameter                               | Min   | Typ   | Max   | Unit   |
|--------------|-----------------------------------------|-------|-------|-------|--------|
| R            | Resistor bridge for V BAT               | -     | 39    | -     | k Ω    |
| Q            | Ratio on V BAT measurement              | -     | 3     | -     | -      |
| Er (1)       | Error on Q                              | -10   | -     | 10    | %      |
| t S_vbat (1) | ADC sampling time when reading the VBAT | 12    | -     | -     | µs     |

1. Guaranteed by design.

<!-- image -->

Table 79. V BAT  charging characteristics

| Symbol   | Parameter                 | Conditions   | Min   |   Typ | Max   | Unit   |
|----------|---------------------------|--------------|-------|-------|-------|--------|
| R BC     | Battery charging resistor | VBRS = 0     | -     |   5   | -     | k Ω    |
| R BC     |                           | VBRS = 1     | -     |   1.5 | -     | k Ω    |

## 6.3.25 Timer characteristics

The parameters given in the following tables are guaranteed by design.

Refer to Section 6.3.14: I/O port characteristics for details on the input/output alternate function characteristics (output compare, input capture, external clock, PWM output).

Table 80. TIMx (1)  characteristics

| Symbol      | Parameter                                    | Conditions         | Min    | Max           | Unit      |
|-------------|----------------------------------------------|--------------------|--------|---------------|-----------|
| t res(TIM)  | Timer resolution time                        | -                  | 1      | -             | t TIMxCLK |
| t res(TIM)  |                                              | f TIMxCLK = 80 MHz | 12.5   | -             | ns        |
| f EXT       | Timer external clock frequency on CH1 to CH4 | -                  | 0      | f TIMxCLK /2  | MHz       |
| f EXT       |                                              | f TIMxCLK = 80 MHz | 0      | 40            | MHz       |
| Res TIM     | Timer resolution                             | TIMx (except TIM2) | -      | 16            | bit       |
| Res TIM     |                                              | TIM2               | -      | 32            | bit       |
| t COUNTER   | 16-bit counter clock period                  | -                  | 1      | 65536         | t TIMxCLK |
| t COUNTER   |                                              | f TIMxCLK = 80 MHz | 0.0125 | 819.2         | µs        |
| t MAX_COUNT | Maximum possible count with 32-bit counter   | -                  | -      | 65536 × 65536 | t TIMxCLK |
| t MAX_COUNT |                                              | f TIMxCLK = 80 MHz | -      | 53.68         | s         |

1. TIMx ,  is used as a general term in which x stands for 1,2,3,4,5,6,7,8,15,16 or 17.

176

Table 81. IWDG min/max timeout period at 32 kHz (LSI) (1)

| Prescaler divider   | PR[2:0] bits   |   Min timeout RL[11:0]= 0x000 |   Max timeout RL[11:0]= 0xFFF | Unit   |
|---------------------|----------------|-------------------------------|-------------------------------|--------|
| /4                  | 0              |                         0.125 |                           512 | ms     |
| /8                  | 1              |                         0.25  |                          1024 | ms     |
| /16                 | 2              |                         0.5   |                          2048 | ms     |
| /32                 | 3              |                         1     |                          4096 | ms     |
| /64                 | 4              |                         2     |                          8192 | ms     |
| /128                | 5              |                         4     |                         16384 | ms     |
| /256                | 6 or 7         |                         8     |                         32768 | ms     |

1. The exact timings still depend on the phasing of the APB interface clock versus the LSI clock so that there is always a full RC period of uncertainty.

Table 82. WWDG min/max timeout value at 80 MHz (PCLK)

|   Prescaler |   WDGTB |   Min timeout value |   Max timeout value | Unit   |
|-------------|---------|---------------------|---------------------|--------|
|           1 |       0 |              0.0512 |              3.2768 | ms     |
|           2 |       1 |              0.1024 |              6.5536 | ms     |
|           4 |       2 |              0.2048 |             13.1072 | ms     |
|           8 |       3 |              0.4096 |             26.2144 | ms     |

## 6.3.26 Communication interfaces characteristics

## I 2 C interface characteristics

The I2C interface meets the timings requirements of the I 2 C-bus specification and user manual rev. 03 for:

- Standard-mode (Sm): with a bit rate up to 100 kbit/s
- Fast-mode (Fm): with a bit rate up to 400 kbit/s
- Fast-mode Plus (Fm+): with a bit rate up to 1 Mbit/s.

The I2C timings requirements are guaranteed by design when the I2C peripheral is properly configured (refer to RM0394 reference manual).

The SDA and SCL I/O requirements are met with the following restrictions: the SDA and SCL I/O pins are not 'true' open-drain. When configured as open-drain, the PMOS connected between the I/O pin and V DDIOx  is disabled, but is still present. Only FT\_f I/O pins support Fm+ low level output current maximum requirement. Refer to Section 6.3.14: I/O port characteristics for the I2C I/Os characteristics.

All I2C SDA and SCL I/Os embed an analog filter. Refer to the table below for the analog filter characteristics:

<!-- image -->

<!-- image -->

Table 83. I2C analog filter characteristics (1)

| Symbol   | Parameter                                                              | Min    | Max     | Unit   |
|----------|------------------------------------------------------------------------|--------|---------|--------|
| t AF     | Maximum pulse width of spikes that are suppressed by the analog filter | 50 (2) | 260 (3) | ns     |

1. Guaranteed by design.

2. Spikes with widths below t AF(min) are filtered.
3. Spikes with widths above t AF(max) are not filtered

176

## SPI characteristics

Unless otherwise specified, the parameters given in Table 84 for SPI are derived from tests performed under the ambient temperature, f PCLKx  frequency and supply voltage conditions summarized in Table 22: General operating conditions .

- Output speed is set to OSPEEDRy[1:0] = 11
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5 ₓ V DD

Refer to Section 6.3.14: I/O port characteristics for more details on the input/output alternate function characteristics (NSS, SCK, MOSI, MISO for SPI).

Table 84. SPI characteristics (1)

| Symbol              | Parameter                | Conditions                                                             | Min        | Typ    | Max       | Unit   |
|---------------------|--------------------------|------------------------------------------------------------------------|------------|--------|-----------|--------|
| f SCK 1/t c(SCK)    | SPI clock frequency      | Master mode receiver/full duplex 2.7 < V DD < 3.6 V Voltage Range 1    | -          | -      | 40        | MHz    |
| f SCK 1/t c(SCK)    | SPI clock frequency      | Master mode receiver/full duplex 1.71 < V DD < 3.6 V Voltage Range 1   | -          | -      | 16        | MHz    |
| f SCK 1/t c(SCK)    | SPI clock frequency      | Master mode transmitter 1.71 < V DD < 3.6 V Voltage Range 1            | -          | -      | 40        | MHz    |
| f SCK 1/t c(SCK)    | SPI clock frequency      | Slave mode receiver 1.71 < V DD < 3.6 V Voltage Range 1                | -          | -      | 40        | MHz    |
| f SCK 1/t c(SCK)    | SPI clock frequency      | Slave mode transmitter/full duplex 2.7 < V DD < 3.6 V Voltage Range 1  | -          | -      | 37 (2)    | MHz    |
| f SCK 1/t c(SCK)    | SPI clock frequency      | Slave mode transmitter/full duplex 1.71 < V DD < 3.6 V Voltage Range 1 | -          | -      | 20 (2)    | MHz    |
| f SCK 1/t c(SCK)    | SPI clock frequency      | Voltage Range 2                                                        | -          | -      | 13        | MHz    |
| t su(NSS)           | NSS setup time           | Slave mode, SPI prescaler = 2                                          | 4 ₓ T PCLK | -      | -         | ns     |
| t h(NSS)            | NSS hold time            | Slave mode, SPI prescaler = 2                                          | 2 ₓ T PCLK | -      | -         | ns     |
| t w(SCKH) t w(SCKL) | SCK high and low time    | Master mode                                                            | T PCLK -2  | T PCLK | T PCLK +2 | ns     |
| t su(MI)            | Data input setup time    | Master mode                                                            | 4          | -      | -         | ns     |
| t su(SI)            | Data input setup time    | Slave mode                                                             | 1.5        | -      | -         | ns     |
| t h(MI)             | Data input hold time     | Master mode                                                            | 6.5        | -      | -         | ns     |
| t h(SI)             | Data input hold time     | Slave mode                                                             | 1.5        | -      | -         | ns     |
| t a(SO)             | Data output access time  | Slave mode                                                             | 9          | -      | 36        | ns     |
| t dis(SO)           | Data output disable time | Slave mode                                                             | 9          | -      | 16        | ns     |

<!-- image -->

Table 84. SPI characteristics (1)  (continued)

| Symbol   | Parameter              | Conditions                                     | Min   | Typ   | Max   | Unit   |
|----------|------------------------|------------------------------------------------|-------|-------|-------|--------|
| t v(SO)  | Data output valid time | Slave mode 2.7 < V DD < 3.6 V Voltage Range 1  | -     | 12.5  | 13.5  | ns     |
| t v(SO)  | Data output valid time | Slave mode 1.71 < V DD < 3.6 V Voltage Range 1 | -     | 12.5  | 24    | ns     |
| t v(SO)  | Data output valid time | Slave mode 1.71 < V DD < 3.6 V Voltage Range 2 | -     | 12.5  | 33    | ns     |
| t v(MO)  | Data output valid time | Master mode                                    | -     | 4.5   | 6     | ns     |
| t h(SO)  | Data output hold time  | Slave mode                                     | 7     | -     | -     | ns     |
| t h(MO)  | Data output hold time  | Master mode                                    | 0     | -     | -     | ns     |

1. Guaranteed by characterization results.

2. Maximum frequency in Slave transmitter mode is determined by the sum of t v(SO)  and t su(MI) which has to fit into SCK low or high phase preceding the SCK sampling edge. This value can be achieved when the SPI communicates with a master having t su(MI)  = 0 while Duty(SCK) = 50 %.

Figure 34. SPI timing diagram - slave mode and CPHA = 0

<!-- image -->

<!-- image -->

176

Figure 35. SPI timing diagram - slave mode and CPHA = 1

<!-- image -->

1. Measurement points are done at CMOS levels: 0.3 V DD  and 0.7 V DD .
1. Measurement points are done at CMOS levels: 0.3 V DD  and 0.7 V DD .

Figure 36. SPI timing diagram - master mode

<!-- image -->

<!-- image -->

## Quad SPI characteristics

Unless otherwise specified, the parameters given in Table 85 and Table 86 for Quad SPI are derived from tests performed under the ambient temperature, f AHB  frequency and V DD supply voltage conditions summarized in Table 22: General operating conditions , with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11
- Capacitive load C = 15 or 20 pF
- Measurement points are done at CMOS levels: 0.5 ₓ V DD

Refer to Section 6.3.14: I/O port characteristics for more details on the input/output alternate function characteristics.

Table 85. Quad SPI characteristics in SDR mode (1)

| Symbol        | Parameter                        | Conditions                                          | Min         | Typ   | Max         | Unit   |
|---------------|----------------------------------|-----------------------------------------------------|-------------|-------|-------------|--------|
| F CK 1/t (CK) | Quad SPI clock frequency         | 1.71 < V DD < 3.6 V, C LOAD = 20 pF Voltage Range 1 | -           | -     | 40          | MHz    |
| F CK 1/t (CK) | Quad SPI clock frequency         | 1.71 < V DD < 3.6 V, C LOAD = 15 pF Voltage Range 1 | -           | -     | 48          | MHz    |
| F CK 1/t (CK) | Quad SPI clock frequency         | 2.7 < V DD < 3.6 V, C LOAD = 15 pF Voltage Range 1  | -           | -     | 60          | MHz    |
| F CK 1/t (CK) | Quad SPI clock frequency         | 1.71 < V DD < 3.6 V C LOAD = 20 pF Voltage Range 2  | -           | -     | 26          | MHz    |
| t w(CKH)      | Quad SPI clock high and low time | f AHBCLK = 48 MHz, presc=0                          | t (CK) /2-2 | -     | t (CK) /2   | ns     |
| t w(CKL)      | Quad SPI clock high and low time | f AHBCLK = 48 MHz, presc=0                          | t (CK) /2   | -     | t (CK) /2+2 | ns     |
| t s(IN)       | Data input setup time            | Voltage Range 1                                     | 2           | -     | -           | ns     |
| t s(IN)       | Data input setup time            | Voltage Range 2                                     | 3.5         | -     | -           | ns     |
| t h(IN)       | Data input hold time             | Voltage Range 1                                     | 5           | -     | -           | ns     |
| t h(IN)       | Data input hold time             | Voltage Range 2                                     | 6.5         | -     | -           | ns     |
| t v(OUT)      | Data output valid time           | Voltage Range 1                                     | -           | 1     | 5           | ns     |
| t v(OUT)      | Data output valid time           | Voltage Range 2                                     | -           | 3     | 5           | ns     |
| t h(OUT)      | Data output hold time            | Voltage Range 1                                     | 0           | -     | -           | ns     |
| t h(OUT)      | Data output hold time            | Voltage Range 2                                     | 0           | -     | -           | ns     |

1. Guaranteed by characterization results.

<!-- image -->

176

Table 86. QUADSPI characteristics in DDR mode (1)

| Symbol    | Parameter                              | Conditions                                          | Min         | Typ   | Max         | Unit   |
|-----------|----------------------------------------|-----------------------------------------------------|-------------|-------|-------------|--------|
| F CK      | Quad SPI clock frequency               | 1.71 < V DD < 3.6 V, C LOAD = 20 pF Voltage Range 1 | -           | -     | 40          | MHz    |
| F CK      | Quad SPI clock frequency               | 2 < V DD < 3.6 V, C LOAD = 20 pF Voltage Range 1    | -           | -     | 48          | MHz    |
| 1/t (CK)  | Quad SPI clock frequency               | 1.71 < V DD < 3.6 V, C LOAD = 15 pF Voltage Range 1 | -           | -     | 48          | MHz    |
| F CK      | Quad SPI clock frequency               | 1.71 < V DD < 3.6 V C LOAD = 20 pF Voltage Range 2  | -           | -     | 26          | MHz    |
| t w(CKH)  | Quad SPI clock high and low time       | f AHBCLK = 48 MHz, presc=0                          | t (CK) /2-2 | -     | t (CK) /2   |        |
| t w(CKL)  | Quad SPI clock high and low time       | f AHBCLK = 48 MHz, presc=0                          | t (CK) /2   | -     | t (CK) /2+2 |        |
| t sr(IN)  | Data input setup time on rising edge   | Voltage Range 1                                     | 1           | -     | -           |        |
| t sr(IN)  | Data input setup time on rising edge   | Voltage Range 2                                     | 3.5         | -     | -           |        |
| t sf(IN)  | Data input setup time on falling edge  | Voltage Range 1                                     | 1           | -     | -           |        |
| t sf(IN)  | Data input setup time on falling edge  | Voltage Range 2                                     | 1.5         | -     | -           |        |
| t hr(IN)  | Data input hold time on rising edge    | Voltage Range 1                                     | 6           | -     | -           |        |
| t hr(IN)  | Data input hold time on rising edge    | Voltage Range 2                                     | 6.5         | -     | -           |        |
| t hf(IN)  | Data input hold time on falling edge   | Voltage Range 1                                     | 5.5         | -     | -           | ns     |
| t hf(IN)  | Data input hold time on falling edge   | Voltage Range 2                                     | 5.5         | -     | -           |        |
| t vr(OUT) | Data output valid time on rising edge  | Voltage Range 1                                     | -           | 5     | 5.5         |        |
| t vr(OUT) | Data output valid time on rising edge  | Voltage Range 2                                     | -           | 9.5   | 14          |        |
| t vf(OUT) | Data output valid time on falling edge | Voltage Range 1                                     | -           | 5     | 8.5         |        |
| t vf(OUT) | Data output valid time on falling edge | Voltage Range 2                                     | -           | 15    | 19          |        |
| t hr(OUT) | Data output hold time on rising edge   | Voltage Range 1                                     | 3.5         | -     | -           |        |
| t hr(OUT) | Data output hold time on rising edge   | Voltage Range 2                                     | 8           | -     | -           |        |
| t hf(OUT) | Data output hold time on falling edge  | Voltage Range 1                                     | 3.5         | -     | -           |        |
| t hf(OUT) | Data output hold time on falling edge  | Voltage Range 2                                     | 13          | -     | -           |        |

1. Guaranteed by characterization results.

<!-- image -->

<!-- image -->

Figure 37. Quad SPI timing diagram - SDR mode

<!-- image -->

Figure 38. Quad SPI timing diagram - DDR mode

<!-- image -->

176

## SAI characteristics

Unless otherwise specified, the parameters given in Table 87 for SAI are derived from tests performed under the ambient temperature, f PCLKx  frequency and V DD supply voltage conditions summarized in Table 22: General operating conditions , with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 10
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5 ₓ V DD

Refer to Section 6.3.14: I/O port characteristics for more details on the input/output alternate function characteristics (CK,SD,FS).

Table 87. SAI characteristics (1)

| Symbol        | Parameter               | Conditions                                           | Min   | Max   | Unit   |
|---------------|-------------------------|------------------------------------------------------|-------|-------|--------|
| f MCLK        | SAI Main clock output   | -                                                    | -     | 50    | MHz    |
| f CK          | SAI clock frequency (2) | Master transmitter 2.7 ≤ V DD ≤ 3.6 Voltage Range 1  | -     | 18.5  | MHz    |
| f CK          | SAI clock frequency (2) | Master transmitter 1.71 ≤ V DD ≤ 3.6 Voltage Range 1 | -     | 12.5  | MHz    |
| f CK          | SAI clock frequency (2) | Master receiver Voltage Range 1                      | -     | 25    | MHz    |
| f CK          | SAI clock frequency (2) | Slave transmitter 2.7 ≤ V DD ≤ 3.6 Voltage Range 1   | -     | 22.5  | MHz    |
| f CK          | SAI clock frequency (2) | Slave transmitter 1.71 ≤ V DD ≤ 3.6 Voltage Range 1  | -     | 14.5  |        |
| f CK          | SAI clock frequency (2) | Slave receiver Voltage Range 1                       | -     | 25    |        |
| t v(FS)       | FS valid time           | Master mode 2.7 ≤ V DD ≤ 3.6                         | -     | 22    | ns     |
| t v(FS)       | FS valid time           | Master mode 1.71 ≤ V DD ≤ 3.6                        | -     | 40    | ns     |
| t h(FS)       | FS hold time            | Master mode                                          | 10    | -     | ns     |
| t su(FS)      | FS setup time           | Slave mode                                           | 1     | -     | ns     |
| t h(FS)       | FS hold time            | Slave mode                                           | 2     | -     | ns     |
| t su(SD_A_MR) | time                    | Master receiver                                      | 2     | -     | ns     |
| t su(SD_B_SR) | Data input setup        | Slave receiver                                       | 1.5   | -     |        |
| t h(SD_A_MR)  | Data input hold time    | Master receiver                                      | 5     | -     |        |
| t h(SD_B_SR)  |                         | Slave receiver                                       | 2.5   | -     | ns     |

<!-- image -->

<!-- image -->

Table 87. SAI characteristics (1)  (continued)

| Symbol       | Parameter              | Conditions                                               | Min   | Max   | Unit   |
|--------------|------------------------|----------------------------------------------------------|-------|-------|--------|
| t v(SD_B_ST) | Data output valid time | Slave transmitter (after enable edge) 2.7 ≤ V DD ≤ 3.6   | -     | 22    | ns     |
| t v(SD_B_ST) | Data output valid time | Slave transmitter (after enable edge) 1.71 ≤ V DD ≤ 3.6  | -     | 34    | ns     |
| t h(SD_B_ST) | Data output hold time  | Slave transmitter (after enable edge)                    | 10    | -     | ns     |
| t v(SD_A_MT) | Data output valid time | Master transmitter (after enable edge) 2.7 ≤ V DD ≤ 3.6  | -     | 27    | ns     |
| t v(SD_A_MT) | Data output valid time | Master transmitter (after enable edge) 1.71 ≤ V DD ≤ 3.6 | -     | 40    | ns     |
| t h(SD_A_MT) | Data output hold time  | Master transmitter (after enable edge)                   | 10    | -     | ns     |

1. Guaranteed by characterization results.

2. APB clock frequency must be at least twice SAI clock frequency.

Figure 39. SAI master timing waveforms

<!-- image -->

176

Figure 40. SAI slave timing waveforms

<!-- image -->

## SDMMC characteristics

Unless otherwise specified, the parameters given in Table 88 for SDIO are derived from tests performed under the ambient temperature, f PCLKx  frequency and V DD  supply voltage conditions summarized in Table 22: General operating conditions , with the following configuration:

- Output speed is set to OSPEEDRy[1:0] = 11
- Capacitive load C = 30 pF
- Measurement points are done at CMOS levels: 0.5 ₓ V DD

Refer to Section 6.3.14: I/O port characteristics for more details on the input/output characteristics.

Table 88. SD / MMC dynamic characteristics, V DD =2.7 V to 3.6 V (1)

| Symbol                                                  | Parameter                                               | Conditions                                              | Min                                                     | Typ                                                     | Max                                                     | Unit                                                    |
|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|
| f PP                                                    | Clock frequency in data transfer mode                   | -                                                       | 0                                                       | -                                                       | 50                                                      | MHz                                                     |
| -                                                       | SDIO_CK/fPCLK2 frequency ratio                          | -                                                       | -                                                       | -                                                       | 4/3                                                     | -                                                       |
| t W(CKL)                                                | Clock low time                                          | f PP = 50 MHz                                           | 8                                                       | 10                                                      | -                                                       | ns                                                      |
| t W(CKH)                                                | Clock high time                                         | f PP = 50 MHz                                           | 8                                                       | 10                                                      | -                                                       | ns                                                      |
| CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  |
| t ISU                                                   | Input setup time HS                                     | f PP = 50 MHz                                           | 3.5                                                     | -                                                       | -                                                       | ns                                                      |
| t IH                                                    | Input hold time HS                                      | f PP = 50 MHz                                           | 2.5                                                     | -                                                       | -                                                       | ns                                                      |
| CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode |
| t OV                                                    | Output valid time HS                                    | f PP = 50 MHz                                           | -                                                       | 12                                                      | 13                                                      | ns                                                      |
| t OH                                                    | Output hold time HS                                     | f PP = 50 MHz                                           | 10                                                      | -                                                       | -                                                       | ns                                                      |
| CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     |
| t ISUD                                                  | Input setup time SD                                     | f PP = 50 MHz                                           | 3.5                                                     | -                                                       | -                                                       | ns                                                      |
| t IHD                                                   | Input hold time SD                                      | f PP = 50 MHz                                           | 3                                                       | -                                                       | -                                                       | ns                                                      |

<!-- image -->

<!-- image -->

Table 88. SD / MMC dynamic characteristics, V DD =2.7 V to 3.6 V (1)  (continued)

| Symbol                                               | Parameter                                            | Conditions                                           | Min                                                  | Typ                                                  | Max                                                  | Unit                                                 |
|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|
| CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode | CMD, D outputs (referenced to CK) in SD default mode |
| t OVD                                                | Output valid default time SD                         | f PP = 50 MHz                                        | -                                                    | 2                                                    | 3                                                    | ns                                                   |
| t OHD                                                | Output hold default time SD                          | f PP = 50 MHz                                        | 0                                                    | -                                                    | -                                                    | ns                                                   |

1. Guaranteed by characterization results.

Table 89. eMMC dynamic characteristics, V DD  = 1.71 V to 1.9 V (1)(2)

| Symbol                                         | Parameter                                      | Conditions                                     | Min                                            | Typ                                            | Max                                            | Unit                                           |
|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|
| f PP                                           | Clock frequency in data transfer mode          | -                                              | 0                                              | -                                              | 50                                             | MHz                                            |
| -                                              | SDIO_CK/f PCLK2 frequency ratio                | -                                              | -                                              | -                                              | 4/3                                            | -                                              |
| t W(CKL)                                       | Clock low time                                 | f PP = 50 MHz                                  | 8                                              | 10                                             | -                                              | ns                                             |
| t W(CKH)                                       | Clock high time                                | f PP = 50 MHz                                  | 8                                              | 10                                             | -                                              | ns                                             |
| CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  | CMD, D inputs (referenced to CK) in eMMC mode  |
| t ISU                                          | Input setup time HS                            | f PP = 50 MHz                                  | 0                                              | -                                              | -                                              | ns                                             |
| t IH                                           | Input hold time HS                             | f PP = 50 MHz                                  | 1.5                                            | -                                              | -                                              | ns                                             |
| CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode | CMD, D outputs (referenced to CK) in eMMC mode |
| t OV                                           | Output valid time HS                           | f PP = 50 MHz                                  | -                                              | 13.5                                           | 15                                             | ns                                             |
| t OH                                           | Output hold time HS                            | f PP = 50 MHz                                  | 9                                              | -                                              | -                                              | ns                                             |

1. Guaranteed by characterization results.

2. CLOAD  = 20pF.

Figure 41. SDIO high-speed mode

<!-- image -->

176

Figure 42. SD default mode

<!-- image -->

## CAN (controller area network) interface

Refer to Section 6.3.14: I/O port characteristics for more details on the input/output alternate function characteristics (CAN\_TX and CAN\_RX).

## SWPMI characteristics

The Single Wire Protocol Master Interface (SWPMI) and the associated SWPMI\_IO transceiver are compliant with the ETSI TS 102 613 technical specification.

Table 90. SWPMI electrical characteristics

| Symbol     | Parameter                    | Conditions                      | Min   | Typ   | Max   | Unit   |
|------------|------------------------------|---------------------------------|-------|-------|-------|--------|
| t SWPSTART | SWPMI regulator startup time | SWP Class B 2.7 V ≤ V DD ≤ 3,3V | -     | -     | 300   | μ s    |
| t SWPBIT   | SWP bit duration             | V CORE voltage range 1          | 500   | -     | -     | ns     |
| t SWPBIT   | SWP bit duration             | V CORE voltage range 2          | 620   | -     | -     | ns     |

<!-- image -->

## 7 Package information

In order to meet environmental requirements, ST offers these devices in different grades of ECOPACK ®  packages, depending on their level of environmental compliance. ECOPACK ® specifications, grade definitions and product status are available at: www.st.com . ECOPACK ®  is an ST trademark.

## 7.1 LQFP100 package information

Figure 43. LQFP100 - 100-pin, 14 x 14 mm low-profile quad flat package outline

<!-- image -->

1. Drawing is not to scale.

Table 91. LQPF100 - 100-pin, 14 x 14 mm low-profile quad flat package mechanical data

|        | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|--------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol | Min           | Typ           | Max           | Min          | Typ          | Max          |
| A      | -             | -             | 1.600         | -            | -            | 0.0630       |
| A1     | 0.050         | -             | 0.150         | 0.0020       | -            | 0.0059       |

<!-- image -->

205

Table 91. LQPF100 - 100-pin, 14 x 14 mm low-profile quad flat package mechanical data (continued)

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min           | Typ           | Max           | Min          | Typ          | Max          |
| A2       | 1.350         | 1.400         | 1.450         | 0.0531       | 0.0551       | 0.0571       |
| b        | 0.170         | 0.220         | 0.270         | 0.0067       | 0.0087       | 0.0106       |
| c        | 0.090         | -             | 0.200         | 0.0035       | -            | 0.0079       |
| D        | 15.800        | 16.000        | 16.200        | 0.6220       | 0.6299       | 0.6378       |
| D1       | 13.800        | 14.000        | 14.200        | 0.5433       | 0.5512       | 0.5591       |
| D3       | -             | 12.000        | -             | -            | 0.4724       | -            |
| E        | 15.800        | 16.000        | 16.200        | 0.6220       | 0.6299       | 0.6378       |
| E1       | 13.800        | 14.000        | 14.200        | 0.5433       | 0.5512       | 0.5591       |
| E3       | -             | 12.000        | -             | -            | 0.4724       | -            |
| e        | -             | 0.500         | -             | -            | 0.0197       | -            |
| L        | 0.450         | 0.600         | 0.750         | 0.0177       | 0.0236       | 0.0295       |
| L1       | -             | 1.000         | -             | -            | 0.0394       | -            |
| k        | 0.0°          | 3.5°          | 7.0°          | 0.0°         | 3.5°         | 7.0°         |
| ccc      | -             | -             | 0.080         | -            | -            | 0.0031       |

1. Values in inches are converted from mm and rounded to 4 decimal digits.
1. Dimensions are expressed in millimeters.

Figure 44. LQFP100 - 100-pin, 14 x 14 mm low-profile quad flat recommended footprint

<!-- image -->

<!-- image -->

<!-- image -->

## Device marking

The following figure gives an example of topside marking orientation versus pin 1 identifier location.

Other optional marking or inset/upset marks, which identify the parts throughout supply chain operations, are not indicated below.

Figure 45. LQFP100 marking (package top view)

<!-- image -->

1. Parts marked as ES or E or accompanied by an Engineering Sample notification letter are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

205

## 7.2 UFBGA100 package information

Figure 46. UFBGA100 - 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package outline

<!-- image -->

1. Drawing is not to scale.

Table 92. UFBGA100 - 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package mechanical data

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min.          | Typ.          | Max.          | Min.         | Typ.         | Max.         |
| A        | -             | -             | 0.600         | -            | -            | 0.0236       |
| A1       | -             | -             | 0.110         | -            | -            | 0.0043       |
| A2       | -             | 0.450         | -             | -            | 0.0177       | -            |
| A3       | -             | 0.130         | -             | -            | 0.0051       | 0.0094       |
| A4       | -             | 0.320         | -             | -            | 0.0126       | -            |
| b        | 0.240         | 0.290         | 0.340         | 0.0094       | 0.0114       | 0.0134       |
| D        | 6.850         | 7.000         | 7.150         | 0.2697       | 0.2756       | 0.2815       |
| D1       | -             | 5.500         | -             | -            | 0.2165       | -            |
| E        | 6.850         | 7.000         | 7.150         | 0.2697       | 0.2756       | 0.2815       |
| E1       | -             | 5.500         | -             | -            | 0.2165       | -            |
| e        | -             | 0.500         | -             | -            | 0.0197       | -            |
| Z        | -             | 0.750         | -             | -            | 0.0295       | -            |

<!-- image -->

<!-- image -->

Table 92. UFBGA100 - 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package mechanical data (continued)

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min.          | Typ.          | Max.          | Min.         | Typ.         | Max.         |
| ddd      | -             | -             | 0.080         | -            | -            | 0.0031       |
| eee      | -             | -             | 0.150         | -            | -            | 0.0059       |
| fff      | -             | -             | 0.050         | -            | -            | 0.0020       |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

Figure 47. UFBGA100 - 100-ball, 7 x 7 mm, 0.50 mm pitch, ultra fine pitch ball grid array package recommended footprint

<!-- image -->

Table 93. UFBGA100 recommended PCB design rules (0.5 mm pitch BGA)

| Dimension         | Recommended values                                                |
|-------------------|-------------------------------------------------------------------|
| Pitch             | 0.5                                                               |
| Dpad              | 0.280 mm                                                          |
| Dsm               | 0.370 mm typ. (depends on the solder mask registration tolerance) |
| Stencil opening   | 0.280 mm                                                          |
| Stencil thickness | Between 0.100 mmand 0.125 mm                                      |

## Device marking

The following figure gives an example of topside marking orientation versus ball A1 identifier location.

Other optional marking or inset/upset marks, which identify the parts throughout supply chain operations, are not indicated below.

205

Figure 48. UFBGA100 marking (package top view)

<!-- image -->

1. Parts marked as ES or E or accompanied by an Engineering Sample notification letter are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

<!-- image -->

## 7.3 LQFP64 package information

Figure 49. LQFP64 - 64-pin, 10 x 10 mm low-profile quad flat package outline

<!-- image -->

1. Drawing is not to scale.

Table 94. LQFP64 - 64-pin, 10 x 10 mm low-profile quad flat package mechanical data

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min           | Typ           | Max           | Min          | Typ          | Max          |
| A        | -             | -             | 1.600         | -            | -            | 0.0630       |
| A1       | 0.050         | -             | 0.150         | 0.0020       | -            | 0.0059       |
| A2       | 1.350         | 1.400         | 1.450         | 0.0531       | 0.0551       | 0.0571       |
| b        | 0.170         | 0.220         | 0.270         | 0.0067       | 0.0087       | 0.0106       |
| c        | 0.090         | -             | 0.200         | 0.0035       | -            | 0.0079       |
| D        | -             | 12.000        | -             | -            | 0.4724       | -            |
| D1       | -             | 10.000        | -             | -            | 0.3937       | -            |
| D3       | -             | 7.500         | -             | -            | 0.2953       | -            |
| E        | -             | 12.000        | -             | -            | 0.4724       | -            |
| E1       | -             | 10.000        | -             | -            | 0.3937       | -            |

<!-- image -->

205

Table 94. LQFP64 - 64-pin, 10 x 10 mm low-profile quad flat package mechanical data (continued)

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min           | Typ           | Max           | Min          | Typ          | Max          |
| E3       | -             | 7.500         | -             | -            | 0.2953       | -            |
| e        | -             | 0.500         | -             | -            | 0.0197       | -            |
| K        | 0°            | 3.5°          | 7°            | 0°           | 3.5°         | 7°           |
| L        | 0.450         | 0.600         | 0.750         | 0.0177       | 0.0236       | 0.0295       |
| L1       | -             | 1.000         | -             | -            | 0.0394       | -            |
| ccc      | -             | -             | 0.080         | -            | -            | 0.0031       |

1. Values in inches are converted from mm and rounded to 4 decimal digits.
1. Dimensions are expressed in millimeters.

Figure 50. LQFP64 - 64-pin, 10 x 10 mm low-profile quad flat package recommended footprint

<!-- image -->

## Device marking

The following figure gives an example of topside marking orientation versus pin 1 identifier location.

Other optional marking or inset/upset marks, which identify the parts throughout supply chain operations, are not indicated below.

<!-- image -->

<!-- image -->

Figure 51. LQFP64 marking (package top view)

<!-- image -->

1. Parts marked as ES or E or accompanied by an Engineering Sample notification letter are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

## 7.4 UFBGA64 package information

Figure 52. UFBGA64 - 64-ball, 5 x 5 mm, 0.5 mm pitch ultra profile fine pitch ball grid array package outline

<!-- image -->

1. Drawing is not to scale.

205

Table 95. UFBGA64 - 64-ball, 5 x 5 mm, 0.5 mm pitch ultra profile fine pitch ball grid array package mechanical data

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min           | Typ           | Max           | Min          | Typ          | Max          |
| A        | 0.460         | 0.530         | 0.600         | 0.0181       | 0.0209       | 0.0236       |
| A1       | 0.050         | 0.080         | 0.110         | 0.0020       | 0.0031       | 0.0043       |
| A2       | 0.400         | 0.450         | 0.500         | 0.0157       | 0.0177       | 0.0197       |
| A3       | 0.080         | 0.130         | 0.180         | 0.0031       | 0.0051       | 0.0071       |
| A4       | 0.270         | 0.320         | 0.370         | 0.0106       | 0.0126       | 0.0146       |
| b        | 0.170         | 0.280         | 0.330         | 0.0067       | 0.0110       | 0.0130       |
| D        | 4.850         | 5.000         | 5.150         | 0.1909       | 0.1969       | 0.2028       |
| D1       | 3.450         | 3.500         | 3.550         | 0.1358       | 0.1378       | 0.1398       |
| E        | 4.850         | 5.000         | 5.150         | 0.1909       | 0.1969       | 0.2028       |
| E1       | 3.450         | 3.500         | 3.550         | 0.1358       | 0.1378       | 0.1398       |
| e        | -             | 0.500         | -             | -            | 0.0197       | -            |
| F        | 0.700         | 0.750         | 0.800         | 0.0276       | 0.0295       | 0.0315       |
| ddd      | -             | -             | 0.080         | -            | -            | 0.0031       |
| eee      | -             | -             | 0.150         | -            | -            | 0.0059       |
| fff      | -             | -             | 0.050         | -            | -            | 0.0020       |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

Figure 53. UFBGA64 - 64-ball, 5 x 5 mm, 0.5 mm pitch ultra profile fine pitch ball grid array package recommended footprint

<!-- image -->

Table 96. UFBGA64 recommended PCB design rules (0.5 mm pitch BGA)

| Dimension       | Recommended values                                               |
|-----------------|------------------------------------------------------------------|
| Pitch           | 0.5                                                              |
| Dpad            | 0.280 mm                                                         |
| Dsm             | 0.370 mm typ. (depends on the soldermask registration tolerance) |
| Stencil opening | 0.280 mm                                                         |

<!-- image -->

<!-- image -->

Table 96. UFBGA64 recommended PCB design rules (0.5 mm pitch BGA) (continued)

| Dimension         | Recommended values           |
|-------------------|------------------------------|
| Stencil thickness | Between 0.100 mmand 0.125 mm |
| Pad trace width   | 0.100 mm                     |

## Device marking

The following figure gives an example of topside marking orientation versus ball A1 identifier location.

Other optional marking or inset/upset marks, which identify the parts throughout supply chain operations, are not indicated below.

Figure 54. UFBGA64 marking (package top view)

<!-- image -->

1. Parts marked as ES or E or accompanied by an Engineering Sample notification letter are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

205

## 7.5 WLCSP64 package information

Figure 55. WLCSP64 - 64-ball, 3.141 x 3.127 mm, 0.35 mm pitch wafer level chip scale package outline

<!-- image -->

1. Drawing is not to scale.

Table 97. WLCSP64 - 64-ball, 3.141 x 3.127 mm, 0.35 mm pitch wafer level chip scale package mechanical data

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min           | Typ           | Max           | Min          | Typ          | Max          |
| A        | 0.516         | 0.546         | 0.576         | 0.0203       | 0.0215       | 0.0227       |
| A1       | -             | 0.166         | -             | -            | 0.0065       | -            |
| A2       | -             | 0.380         | -             | -            | 0.0150       | -            |
| A3 (2)   | -             | 0.025         | -             | -            | 0.0010       | -            |

<!-- image -->

<!-- image -->

Table 97. WLCSP64 - 64-ball, 3.141 x 3.127 mm, 0.35 mm pitch wafer level chip scale package mechanical data (continued)

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min           | Typ           | Max           | Min          | Typ          | Max          |
| b (3)    | 0.190         | 0.220         | 0.250         | 0.0075       | 0.0087       | 0.0098       |
| D        | 3.106         | 3.141         | 3.176         | 0.1223       | 0.1237       | 0.1250       |
| E        | 3.092         | 3.127         | 3.162         | 0.1217       | 0.1231       | 0.1245       |
| e        | -             | 0.350         | -             | -            | 0.0138       | -            |
| e1       | -             | 2.450         | -             | -            | 0.0965       | -            |
| e2       | -             | 2.450         | -             | -            | 0.0965       | -            |
| F        | -             | 0.3455        | -             | -            | 0.0136       | -            |
| G        | -             | 0.3385        | -             | -            | 0.0133       | -            |
| aaa      | -             | -             | 0.100         | -            | -            | 0.0039       |
| bbb      | -             | -             | 0.100         | -            | -            | 0.0039       |
| ccc      | -             | -             | 0.100         | -            | -            | 0.0039       |
| ddd      | -             | -             | 0.050         | -            | -            | 0.0020       |
| eee      | -             | -             | 0.050         | -            | -            | 0.0020       |

1. Values in inches are converted from mm and rounded to 4 decimal digits.
2. Back side coating.
3. Dimension is measured at the maximum bump diameter parallel to primary datum Z.

Figure 56. WLCSP64 - 64-ball, 3.141 x 3.127 mm, 0.35 mm pitch wafer level chip scale package recommended footprint

<!-- image -->

Table 98. WLCSP64 recommended PCB design rules (0.35 mm pitch)

| Dimension         | Recommended values                                               |
|-------------------|------------------------------------------------------------------|
| Pitch             | 0.35 mm                                                          |
| Dpad              | 0.210 mm                                                         |
| Dsm               | 0.275 mm typ. (depends on the soldermask registration tolerance) |
| Stencil opening   | 0.235 mm                                                         |
| Stencil thickness | 0.100 mm                                                         |

205

## Device marking

The following figure gives an example of topside marking orientation versus ball A1 identifier location.

Other optional marking or inset/upset marks, which identify the parts throughout supply chain operations, are not indicated below.

Figure 57. WLCSP64 marking (package top view)

<!-- image -->

1. Parts marked as ES or E or accompanied by an Engineering Sample notification letter are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

<!-- image -->

## 7.6 WLCSP49 package information

Figure 58. WLCSP49 - 49-ball, 3.141 x 3.127 mm, 0.4 mm pitch wafer level chip scale package outline

<!-- image -->

1. Drawing is not to scale.

<!-- image -->

205

Table 99. WLCSP49 - 49-ball, 3.141 x 3.127 mm, 0.4 mm pitch wafer level chip scale package mechanical data

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min           | Typ           | Max           | Min          | Typ          | Max          |
| A        | 0.525         | 0.555         | 0.585         | 0.0207       | 0.0219       | 0.0230       |
| A1       | -             | 0.175         | -             | -            | 0.0069       | -            |
| A2       | -             | 0.380         | -             | -            | 0.0150       | -            |
| A3 (2)   | -             | 0.025         | -             | -            | 0.0010       | -            |
| b (3)    | 0.220         | 0.250         | 0.280         | 0.0087       | 0.0098       | 0.0110       |
| D        | 3.106         | 3.141         | 3.176         | 0.1223       | 0.1237       | 0.1250       |
| E        | 3.092         | 3.127         | 3.162         | 0.1217       | 0.1231       | 0.1245       |
| e        | -             | 0.400         | -             | -            | 0.0157       | -            |
| e1       | -             | 2.400         | -             | -            | 0.0945       | -            |
| e2       | -             | 2.400         | -             | -            | 0.0945       | -            |
| F        | -             | 0.3705        | -             | -            | 0.0146       | -            |
| G        | -             | 0.3635        | -             | -            | 0.0143       | -            |
| aaa      | -             | -             | 0.100         | -            | -            | 0.0039       |
| bbb      | -             | -             | 0.100         | -            | -            | 0.0039       |
| ccc      | -             | -             | 0.100         | -            | -            | 0.0039       |
| ddd      | -             | -             | 0.050         | -            | -            | 0.0020       |
| eee      | -             | -             | 0.050         | -            | -            | 0.0020       |

1. Values in inches are converted from mm and rounded to 4 decimal digits.
2. Back side coating
3. Dimension is measured at the maximum bump diameter parallel to primary datum Z.

Figure 59. WLCSP49 - 49-ball, 3.141 x 3.127 mm, 0.4 mm pitch wafer level chip scale package recommended footprint

<!-- image -->

<!-- image -->

<!-- image -->

Table 100. WLCSP49 recommended PCB design rules (0.4 mm pitch)

| Dimension         | Recommended values                                              |
|-------------------|-----------------------------------------------------------------|
| Pitch             | 0.4                                                             |
| Dpad              | 0.225mm                                                         |
| Dsm               | 0.290mm typ. (depends on the soldermask registration tolerance) |
| Stencil opening   | 0.250mm                                                         |
| Stencil thickness | 0.100mm                                                         |

## Device marking

The following figure gives an example of topside marking orientation versus ball A1 identifier location.

Other optional marking or inset/upset marks, which identify the parts throughout supply chain operations, are not indicated below.

Figure 60. WLCSP49 marking (package top view)

<!-- image -->

1. Parts marked as ES or E or accompanied by an Engineering Sample notification letter are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

205

## 7.7 LQFP48 package information

Figure 61. LQFP48 - 48-pin, 7 x 7 mm low-profile quad flat package outline

<!-- image -->

1. Drawing is not to scale.

<!-- image -->

<!-- image -->

Table 101. LQFP48 - 48-pin, 7 x 7 mm low-profile quad flat package mechanical data

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min           | Typ           | Max           | Min          | Typ          | Max          |
| A        | -             | -             | 1.600         | -            | -            | 0.0630       |
| A1       | 0.050         | -             | 0.150         | 0.0020       | -            | 0.0059       |
| A2       | 1.350         | 1.400         | 1.450         | 0.0531       | 0.0551       | 0.0571       |
| b        | 0.170         | 0.220         | 0.270         | 0.0067       | 0.0087       | 0.0106       |
| c        | 0.090         | -             | 0.200         | 0.0035       | -            | 0.0079       |
| D        | 8.800         | 9.000         | 9.200         | 0.3465       | 0.3543       | 0.3622       |
| D1       | 6.800         | 7.000         | 7.200         | 0.2677       | 0.2756       | 0.2835       |
| D3       | -             | 5.500         | -             | -            | 0.2165       | -            |
| E        | 8.800         | 9.000         | 9.200         | 0.3465       | 0.3543       | 0.3622       |
| E1       | 6.800         | 7.000         | 7.200         | 0.2677       | 0.2756       | 0.2835       |
| E3       | -             | 5.500         | -             | -            | 0.2165       | -            |
| e        | -             | 0.500         | -             | -            | 0.0197       | -            |
| L        | 0.450         | 0.600         | 0.750         | 0.0177       | 0.0236       | 0.0295       |
| L1       | -             | 1.000         | -             | -            | 0.0394       | -            |
| k        | 0°            | 3.5°          | 7°            | 0°           | 3.5°         | 7°           |
| ccc      | -             | -             | 0.080         | -            | -            | 0.0031       |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

205

Figure 62. LQFP48 - 48-pin, 7 x 7 mm low-profile quad flat package recommended footprint

<!-- image -->

1. Dimensions are expressed in millimeters.

## Device marking

The following figure gives an example of topside marking orientation versus pin 1 identifier location.

Other optional marking or inset/upset marks, which identify the parts throughout supply chain operations, are not indicated below.

Figure 63. LQFP48 marking (package top view)

<!-- image -->

<!-- image -->

<!-- image -->

from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

## 7.8 UFQFPN48 package information

Figure 64. UFQFPN48 - 48-lead, 7x7 mm, 0.5 mm pitch, ultra thin fine pitch quad flat package outline

<!-- image -->

1. Drawing is not to scale.
2. All leads/pads should also be soldered to the PCB to improve the lead/pad solder joint life.
3. There is an exposed die pad on the underside of the UFQFPN package. It is recommended to connect and solder this back-side pad to PCB ground.

205

Table 102. UFQFPN48 - 48-lead, 7x7 mm, 0.5 mm pitch, ultra thin fine pitch quad flat package mechanical data

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min           | Typ           | Max           | Min          | Typ          | Max          |
| A        | 0.500         | 0.550         | 0.600         | 0.0197       | 0.0217       | 0.0236       |
| A1       | 0.000         | 0.020         | 0.050         | 0.0000       | 0.0008       | 0.0020       |
| D        | 6.900         | 7.000         | 7.100         | 0.2717       | 0.2756       | 0.2795       |
| E        | 6.900         | 7.000         | 7.100         | 0.2717       | 0.2756       | 0.2795       |
| D2       | 5.500         | 5.600         | 5.700         | 0.2165       | 0.2205       | 0.2244       |
| E2       | 5.500         | 5.600         | 5.700         | 0.2165       | 0.2205       | 0.2244       |
| L        | 0.300         | 0.400         | 0.500         | 0.0118       | 0.0157       | 0.0197       |
| T        | -             | 0.152         | -             | -            | 0.0060       | -            |
| b        | 0.200         | 0.250         | 0.300         | 0.0079       | 0.0098       | 0.0118       |
| e        | -             | 0.500         | -             | -            | 0.0197       | -            |
| ddd      | -             | -             | 0.080         | -            | -            | 0.0031       |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

Figure 65. UFQFPN48 - 48-lead, 7x7 mm, 0.5 mm pitch, ultra thin fine pitch quad flat package recommended footprint

<!-- image -->

1. Dimensions are expressed in millimeters.

## Device marking

The following figure gives an example of topside marking orientation versus pin 1 identifier location.

<!-- image -->

<!-- image -->

Other optional marking or inset/upset marks, which identify the parts throughout supply chain operations, are not indicated below.

Figure 66. UFQFPN48 marking (package top view)

<!-- image -->

1. Parts marked as ES or E or accompanied by an Engineering Sample notification letter are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

## 7.9 UFQFPN32 package information

Figure 67. UFQFPN32 - 32-pin, 5x5 mm, 0.5 mm pitch ultra thin fine pitch quad flat package outline

<!-- image -->

1. Drawing is not to scale.
2. There is an exposed die pad on the underside of the UFQFPN package. It is recommended to connect and

205

solder this backside pad to PCB ground.

<!-- image -->

<!-- image -->

Table 103. UFQFPN32 - 32-pin, 5x5 mm, 0.5 mm pitch ultra thin fine pitch quad flat package mechanical data

| Symbol   | millimeters   | millimeters   | millimeters   | inches (1)   | inches (1)   | inches (1)   |
|----------|---------------|---------------|---------------|--------------|--------------|--------------|
| Symbol   | Min           | Typ           | Max           | Min          | Typ          | Max          |
| A        | 0.500         | 0.550         | 0.600         | 0.0197       | 0.0217       | 0.0236       |
| A1       | -             | -             | 0.050         | -            | -            | 0.0020       |
| A3       | -             | 0.152         | -             | -            | 0.0060       | -            |
| b        | 0.180         | 0.230         | 0.280         | 0.0071       | 0.0091       | 0.0110       |
| D        | 4.900         | 5.000         | 5.100         | 0.1929       | 0.1969       | 0.2008       |
| D1       | 3.400         | 3.500         | 3.600         | 0.1339       | 0.1378       | 0.1417       |
| D2       | 3.400         | 3.500         | 3.600         | 0.1339       | 0.1378       | 0.1417       |
| E        | 4.900         | 5.000         | 5.100         | 0.1929       | 0.1969       | 0.2008       |
| E1       | 3.400         | 3.500         | 3.600         | 0.1339       | 0.1378       | 0.1417       |
| E2       | 3.400         | 3.500         | 3.600         | 0.1339       | 0.1378       | 0.1417       |
| e        | -             | 0.500         | -             | -            | 0.0197       | -            |
| L        | 0.300         | 0.400         | 0.500         | 0.0118       | 0.0157       | 0.0197       |
| ddd      | -             | -             | 0.080         | -            | -            | 0.0031       |

1. Values in inches are converted from mm and rounded to 4 decimal digits.

Figure 68. UFQFPN32 - 32-pin, 5x5 mm, 0.5 mm pitch ultra thin fine pitch quad flat package recommended footprint

<!-- image -->

## Device marking

The following figure gives an example of topside marking orientation versus pin 1 identifier location.

205

Other optional marking or inset/upset marks, which identify the parts throughout supply chain operations, are not indicated below.

Figure 69. UFQFPN32 marking (package top view)

<!-- image -->

1. Parts marked as ES or E or accompanied by an Engineering Sample notification letter are not yet qualified and therefore not approved for use in production. ST is not responsible for any consequences resulting from such use. In no event will ST be liable for the customer using any of these engineering samples in production. ST's Quality department must be contacted prior to any decision to use these engineering samples to run a qualification activity.

<!-- image -->

## 7.10 Thermal characteristics

The maximum chip junction temperature (T J max) must never exceed the values given in Table 22: General operating conditions .

The maximum chip-junction temperature, T J  max, in degrees Celsius, may be calculated using the following equation:

<!-- formula-not-decoded -->

## Where:

- T A  max is the maximum ambient temperature in °C,
- Θ JA  is the package junction-to-ambient thermal resistance, in °C/W,
- PD  max is the sum of P INT max and P I/O max (P D  max = P INT max + P I/O max),
- PINT  max is the product of all I DDXXX  and   VDDXXX , expressed in Watts. This is the maximum chip internal power.

PI/O  max represents the maximum power dissipation on output pins where:

<!-- formula-not-decoded -->

taking into account the actual V OL / I OL  and V OH / I OH  of the I/Os at low and high level in the application.

Table 104. Package thermal characteristics

| Symbol   | Parameter                                                                |   Value | Unit   |
|----------|--------------------------------------------------------------------------|---------|--------|
| Θ JA     | Thermal resistance junction-ambient LQFP100 - 14 × 14 mm / 0.5 mm pitch  |      42 | °C/W   |
| Θ JA     | Thermal resistance junction-ambient UFBGA100 - 7 × 7 mm / 0.5 mm pitch   |      57 | °C/W   |
| Θ JA     | Thermal resistance junction-ambient LQFP64 - 10 × 10 mm/ 0.5mm pitch     |      46 | °C/W   |
| Θ JA     | Thermal resistance junction-ambient UFBGA64 - 5 × 5 mm/ 0.5 mm pitch     |      65 | °C/W   |
| Θ JA     | Thermal resistance junction-ambient WLCSP64 3.141 x 3.127 / 0.35 mmpitch |      46 | °C/W   |
| Θ JA     | Thermal resistance junction-ambient WLCSP49 3.141 x 3.127 / 0.4 mmpitch  |      48 | °C/W   |
| Θ JA     | Thermal resistance junction-ambient UFQFPN48 - 7 × 7 mm/ 0.5mm pitch     |      33 | °C/W   |
| Θ JA     | Thermal resistance junction-ambient LQFP48 - 7 × 7 mm / 0.5 mm pitch     |      57 | °C/W   |

## 7.10.1 Reference document

JESD51-2 Integrated Circuits Thermal Test Method Environment Conditions - Natural Convection (Still Air). Available from www.jedec.org

<!-- image -->

205

## 7.10.2 Selecting the product temperature range

When ordering the microcontroller, the temperature range is specified in the ordering information scheme shown in Section 8: Ordering information .

Each temperature range suffix corresponds to a specific guaranteed ambient temperature at maximum dissipation and, to a specific maximum junction temperature.

As applications do not commonly use the STM32L431xx at maximum dissipation, it is useful to calculate the exact power consumption and junction temperature to determine which temperature range will be best suited to the application.

The following examples show how to calculate the temperature range needed for a given application.

## Example 1: High-performance application

Assuming the following application conditions:

Maximum ambient temperature T Amax  = 82 °C (measured according to JESD51-2),

I DDmax  = 50 mA, V DD  = 3.5 V, maximum 20 I/Os used at the same time in output at low level with I OL  = 8 mA, V OL = 0.4 V and maximum 8 I/Os used at the same time in output at low level with I OL  = 20 mA, V OL = 1.3 V

PINTmax  =   50 mA × 3.5 V= 175 mW

PIOmax  =   20 × 8 mA × 0.4 V + 8 × 20 mA × 1.3 V = 272 mW

This gives: P INTmax  = 175 mW and P IOmax  = 272 mW:

PDmax  = 175   +   272 = 447 mW

Using the values obtained in Table 104 T Jmax is calculated as follows:

```
-For LQFP64, 46 °C/W T Jmax  = 82 °C + (46 °C/W × 447 mW) = 82 °C + 20.562 °C = 102.562 °C
```

This is within the range of the suffix 6 version parts (-40 &lt; T J  &lt; 105 °C) see Section 8: Ordering information .

In this case, parts must be ordered at least with the temperature range suffix 6 (see Part numbering).

With this given P Dmax  we can find the T Amax  allowed for a given device temperature range (order code suffix 6 or 7).

Suffix 6: T Amax  = T Jmax  - (46°C/W × 447 mW) = 105-20.562 = 84.438 °C

Suffix 7: T Amax  = T Jmax  - (46°C/W × 447 mW) = 125-20.562 = 104.438 °C

## Example 2: High-temperature application

Using the same rules, it is possible to address applications that run at high ambient temperatures with a low dissipation, as long as junction temperature T J  remains within the specified range.

<!-- image -->

Note:

<!-- image -->

Assuming the following application conditions:

Maximum ambient temperature T Amax  = 100 °C (measured according to JESD51-2), I DDmax  = 20 mA, V DD  = 3.5 V, maximum 20 I/Os used at the same time in output at low level with I OL  = 8 mA, V OL = 0.4 V

PINTmax  =   20 mA × 3.5 V= 70 mW

PIOmax  =   20 × 8 mA × 0.4 V = 64 mW

This gives: P INTmax  = 70 mW and P IOmax  = 64 mW:

PDmax  = 70   +   64 = 134 mW

Thus: P Dmax  = 134 mW

Using the values obtained in Table 104 T Jmax is calculated as follows:

<!-- formula-not-decoded -->

This is above the range of the suffix 6 version parts (-40 &lt; T J  &lt; 105 °C).

In this case, parts must be ordered at least with the temperature range suffix 7 (see Section 8: Ordering information ) unless we reduce the power dissipation in order to be able to use suffix 6 parts.

Refer to Figure 70 to select the required temperature range (suffix 6 or 7) according to your ambient temperature or power requirements.

Figure 70. LQFP64 P D  max vs. T A

<!-- image -->

205

## 8 Ordering information

## Table 105. STM32L431xx ordering information scheme

<!-- image -->

TR = tape and reel xxx = programmed parts

For a list of available options (speed, package, etc.) or for further information on any aspect of this device, please contact your nearest ST sales office.

<!-- image -->

## 9 Revision history

Table 106. Document revision history

| Date        |   Revision | Changes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|-------------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-May-2016 |          1 | Initial release.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 23-Jun-2017 |          2 | Added 1x LPUART on cover page. Replaced all references to RM0392 by RM0394 (Reference Manual). Updated Section 3.7: Boot modes . Added Table 4: STM32L431xx modes overview . Updated baudrate in Section 3.25: Universal synchronous/asynchronous receiver transmitter (USART) . Updated Section 6.1.7: Current consumption measurement . Added footnote to Table 59: I/O current injection susceptibility . Updated Table 60: I/O static characteristics . Updated Section 6.3.18: Analog-to-Digital converter characteristics . Added F ADC min in Table 66: ADC characteristics . Updated Table 72: DAC characteristics . Added Ibias parameter in Table 75: COMP characteristics . Updated Section 7: Package information .                                                                                                                |
| 21-May-2018 |          3 | Updated DAC terminology in all the document for clarification: single DACinstance (= DAC1) with 2 output channels. Added ECOPACK2® information in Features . Added power up/down sequence requirements in Section 3.9.1: Power supply schemes . Added Figure 3: Power-up/down sequence . Updated Clock-out capability in Section 3.11: Clocks and startup . Updated Figure 4: Clock tree . Updated Section 3.14.1: Nested vectored interrupt controller (NVIC) . Replaced FT_u by FT in column I/O structure of Table 15: STM32L431xx pin definitions . Updated Section 6.3.2: Operating conditions at power- up / power-down . Updated A Coeff in Table 25: Embedded internal voltage reference . Updated Table 60: I/O static characteristics . Added Section 6.3.16: Extended interrupt and event controller input (EXTI) characteristics . |

<!-- image -->

207

## IMPORTANT NOTICE - PLEASE READ CAREFULLY

STMicroelectronics NV and its subsidiaries ('ST') reserve the right to make changes, corrections, enhancements, modifications, and improvements to ST products and/or to this document at any time without notice. Purchasers should obtain the latest relevant information on ST products before placing orders. ST products are sold pursuant to ST's terms and conditions of sale in place at the time of order acknowledgement.

Purchasers are solely responsible for the choice, selection, and use of ST products and ST assumes no liability for application assistance or the design of Purchasers' products.

No license, express or implied, to any intellectual property right is granted by ST herein.

Resale of ST products with provisions different from the information set forth herein shall void any warranty granted by ST for such product.

ST and the ST logo are trademarks of ST. All other product or service names are the property of their respective owners.

Information in this document supersedes and replaces information previously supplied in any prior versions of this document.

© 2018 STMicroelectronics - All rights reserved

<!-- image -->