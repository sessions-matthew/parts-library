<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.1 ROM

ROM

14.5.1.1 ROM Summaries

ROM Summaries

Table 14-10278. ROM Registers, Base Address=4180 0000h, Length=262144

| Offset   |   Length | Register Name   | WKUP_ROM0 Physical Address   |
|----------|----------|-----------------|------------------------------|
| 0h       |       32 | ROM_ROM_REG_J   | 4180 0000h + formula         |

14.5.1.2 ROM Registers

ROM Registers

## 14.5.1.2.1 ROM\_ROM\_REG\_j Register

## 14.5.1.2.1.1 ROM\_ROM\_REG\_j Register (Offset = 0h) [reset = 0h]

The ROM memory words provide memory mapped random access data storage.

Return to Summary Table

## Table 14-10279. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_ROM0       | 4180 0000h + formula |

## Figure 14-5087. ROM\_ROM\_REG\_j Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| BYTE3 | BYTE3 | BYTE3 | BYTE3 | BYTE3 | BYTE3 | BYTE3 | BYTE3 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| BYTE2 | BYTE2 | BYTE2 | BYTE2 | BYTE2 | BYTE2 | BYTE2 | BYTE2 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| BYTE1 | BYTE1 | BYTE1 | BYTE1 | BYTE1 | BYTE1 | BYTE1 | BYTE1 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| BYTE0 | BYTE0 | BYTE0 | BYTE0 | BYTE0 | BYTE0 | BYTE0 | BYTE0 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-10280. ROM\_ROM\_REG\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                       |
|-------|---------|--------|---------|---------------------------------------------------|
| 31:24 | BYTE3   | R      | 0h      | This is the MS byte Reset Source: rst_mod_g_rst_n |
| 23:16 | BYTE2   | R      | 0h      | This is the UM byte Reset Source: rst_mod_g_rst_n |
| 15:8  | BYTE1   | R      | 0h      | This is the LM byte Reset Source: rst_mod_g_rst_n |
| 7:0   | BYTE0   | R      | 0h      | This is the LS byte Reset Source: rst_mod_g_rst_n |

<!-- image -->