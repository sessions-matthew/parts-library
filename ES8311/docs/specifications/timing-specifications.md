# ES8311 Timing Specifications

## Serial Audio Port Switching Specifications

| Parameter | Symbol | Min | Max | Unit |
|-----------|--------|-----|-----|------|
| MCLK frequency | | | 51.2 | MHz |
| MCLK duty cycle | | 40 | 60 | % |
| LRCK frequency | | | 200 | kHz |
| LRCK duty cycle | | 40 | 60 | % |
| SCLK frequency | | | 26 | MHz |
| SCLK pulse width low | T_SCLKL | 15 | | ns |
| SCLK pulse width high | T_SCLKH | 15 | | ns |
| SCLK falling to LRCK edge | T_SLR | -10 | 10 | ns |
| SCLK falling to SDOUT valid | T_SDO | | 11 | ns |

## I2C Switching Specifications

| Parameter | Symbol | Min | Max | Unit |
|-----------|--------|-----|-----|------|
| CCLK clock frequency | F_CCLK | | 400 | kHz |
| Bus free time between transmissions | T_TWID | 1.3 | | µs |
| Start condition hold time | T_TWSTH | 0.6 | | µs |
| Clock low time | T_TWCL | 1.3 | | µs |
| Clock high time | T_TWCH | 0.4 | | µs |
| Setup time for repeated start condition | T_TWSTS | 0.6 | | µs |
| CDATA hold time from CCLK falling | T_TWDH | | 900 | ns |
| CDATA setup time to CCLK rising | T_TWDS | 100 | | ns |
| Rise time of CCLK | T_TWR | | 300 | ns |
| Fall time of CCLK | T_TWF | | 300 | ns |
