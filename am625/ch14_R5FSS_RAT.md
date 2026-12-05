<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.3.1.2.27 ECC\_AGGR\_AGGR\_STATUS\_CLR Register

## 14.3.3.1.2.27.1 ECC\_AGGR\_AGGR\_STATUS\_CLR Register (Offset = 20Ch) [reset = 0h]

AGGR interrupt status clear Register

Return to Summary Table

Table 14-9091. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D20Ch         |

## Figure 14-4505. ECC\_AGGR\_AGGR\_STATUS\_CLR Name Register

| 31       | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|----------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22       | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21       | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 15 | 19       | 18 NONE 0h       | 17       | 16       | RESERVED | 14       | 13       |
| 12       | 12       | 12               | 12       | 12       | 12       | 12       | 12       |
| 11       | 11       | 11               | 11       | 11       | 11       | 11       | 11       |
| 10       | 10       | 10               | 10       | 10       | 10       | 10       | 10       |
| 9 7      | 8        | RESERVED NONE 0h | 6        | 5        | 4        | 3        | 2        |
| 1        | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| 0        | 0        | 0                | 0        | 0        | 0        | 0        | 0        |
| RESERVED | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 0h 0h    |          |                  |          |          |          |          | 0h       |

## Table 14-9092. ECC\_AGGR\_AGGR\_STATUS\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                        |
| 3:2   | TIMEOUT  | R/WD   | 0h      | interrupt status clear for svbus timeout errors |
| 1:0   | PARITY   | R/WD   | 0h      | interrupt status clear for parity errors        |

14.3.4 R5FSS\_RAT

## 14.3.4.1 R5FSS\_RAT Registers

Table 14-9094 lists the memory-mapped registers for the R5FSS\_RAT. All register offset addresses not listed in Table 14-9094 should be considered as reserved locations and the register contents should not be modified.

## Table 14-9093. R5FSS\_RAT Instances

| Instance      | Base Address   |
|---------------|----------------|
| R5FSS_RAT_CFG | 2FFE 0000h (1) |

## Table 14-9094. R5FSS\_RAT Registers

| Offset        | Acronym                             | Register Name                                      | R5FSS_RAT_CFG Physical Address   |
|---------------|-------------------------------------|----------------------------------------------------|----------------------------------|
| 0h            | R5FSS_RAT_PID                       | Revision register                                  | 2FFE 0000h                       |
| 4h            | R5FSS_RAT_CONFIG                    | Config register                                    | 2FFE 0004h                       |
| 20h + formula | R5FSS_RAT_CTRL_j                    | Region control register                            | 2FFE 0020h + formula             |
| 24h + formula | R5FSS_RAT_BASE_j                    | Region base register                               | 2FFE 0024h + formula             |
| 28h + formula | R5FSS_RAT_TRANS_L_j                 | Region translated lower address register           | 2FFE 0028h + formula             |
| 2Ch + formula | R5FSS_RAT_TRANS_U_j                 | Region translated upper address register           | 2FFE 002Ch + formula             |
| 804h          | R5FSS_RAT_DESTINATION_ID            | Destination ID register                            | 2FFE 0804h                       |
| 820h          | R5FSS_RAT_EXCEPTION_LOGGING_CONTROL | Exception logging control register                 | 2FFE 0820h                       |
| 824h          | R5FSS_RAT_EXCEPTION_LOGGING_HEADER0 | Exception logging header 0 register                | 2FFE 0824h                       |
| 828h          | R5FSS_RAT_EXCEPTION_LOGGING_HEADER1 | Exception logging header 1 register                | 2FFE 0828h                       |
| 82Ch          | R5FSS_RAT_EXCEPTION_LOGGING_DATA0   | Exception logging data 0 register                  | 2FFE 082Ch                       |
| 830h          | R5FSS_RAT_EXCEPTION_LOGGING_DATA1   | Exception logging data 1 register                  | 2FFE 0830h                       |
| 834h          | R5FSS_RAT_EXCEPTION_LOGGING_DATA2   | Exception logging data 2 register                  | 2FFE 0834h                       |
| 838h          | R5FSS_RAT_EXCEPTION_LOGGING_DATA3   | Exception logging data 3 register                  | 2FFE 0838h                       |
| 840h          | R5FSS_RAT_EXCEPTION_PEND_SET        | Exception logging interrupt pending set register   | 2FFE 0840h                       |
| 844h          | R5FSS_RAT_EXCEPTION_PEND_CLEAR      | Exception logging interrupt pending clear register | 2FFE 0844h                       |
| 848h          | R5FSS_RAT_EXCEPTION_ENABLE_SET      | Exception logging interrupt enable set register    | 2FFE 0848h                       |
| 84Ch          | R5FSS_RAT_EXCEPTION_ENABLE_CLEAR    | Exception logging interrupt enable clear register  | 2FFE 084Ch                       |
| 850h          | R5FSS_RAT_EOI_REG                   | EOI register                                       | 2FFE 0850h                       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.4.1.1 R5FSS\_RAT\_PID Register (Offset = 0h) [reset = 66801100h]

R5FSS\_RAT\_PID is shown in Figure 14-4506 and described in Table 14-9096.

Return to Summary Table.

This register contains the major and minor revisions for the module.

## Table 14-9095. R5FSS\_RAT\_PID Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0000h         |

## Figure 14-4506. R5FSS\_RAT\_PID Register

| 31          | 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1   |
|-------------|------------------------------------------------------------------------------------|
| REV         | REV                                                                                |
| R-66801100h | R-66801100h                                                                        |

## Table 14-9096. R5FSS\_RAT\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset     | Description                                          |
|-------|---------|--------|-----------|------------------------------------------------------|
| 31-0  | REV     | R      | 66801100h | TI internal data. Identifies revision of peripheral. |

## 14.3.4.1.2 R5FSS\_RAT\_CONFIG Register (Offset = 4h) [reset = 240204h]

R5FSS\_RAT\_CONFIG is shown in Figure 14-4507 and described in Table 14-9098.

Return to Summary Table.

This register contains the configuration values for the module.

## Table 14-9097. R5FSS\_RAT\_CONFIG Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0004h         |

## Figure 14-4507. R5FSS\_RAT\_CONFIG Register

|   31 |   30 |   29 | 28 27    |   26 |   25 |   24 |   23 |   22 |   21 | 20 19      |   18 |   17 |   16 |
|------|------|------|----------|------|------|------|------|------|------|------------|------|------|------|
|      |      |      | RESERVED |      |      |      |      |      |      | ADDR_WIDTH |      |      |      |
|      |      |      | R-0h     |      |      |      |      |      |      | R-24h      |      |      |      |
|   15 |   14 |   13 | 12 11    |   10 |    9 |    8 |    7 |    6 |    5 | 4 3        |    2 |    1 |    0 |
|      |      |      | ADDRS    |      |      |      |      |      |      | REGIONS    |      |      |      |
|      |      |      | R-2h     |      |      |      |      |      |      | R-4h       |      |      |      |

## Table 14-9098. R5FSS\_RAT\_CONFIG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description             |
|-------|------------|--------|---------|-------------------------|
| 31-24 | RESERVED   | R      | 0h      | Reserved.               |
| 23-16 | ADDR_WIDTH | R      | 24h     | Number of address bits. |
| 15-8  | ADDRS      | R      | 2h      | Number of addresses.    |
| 7-0   | REGIONS    | R      | 4h      | Number of regions.      |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 14.3.4.1.3 R5FSS\_RAT\_CTRL\_j Register (Offset = 20h + formula) [reset = 0h]

R5FSS\_RAT\_CTRL\_j is shown in Figure 14-4508 and described in Table 14-9100.

Return to Summary Table.

This region controls the size and the enable for a region.

Offset = 20h + (j * 10h); where j = 0h to Fh.

## Table 14-9099. R5FSS\_RAT\_CTRL\_j Instances

| Instance      | Physical Address     |
|---------------|----------------------|
| R5FSS_RAT_CFG | 2FFE 0020h + formula |

## Figure 14-4508. R5FSS\_RAT\_CTRL\_j Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          | 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| EN          | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    |
| R/W-0h      | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        | R-0h        |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           | 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | SIZE        | SIZE        | SIZE        | SIZE        | SIZE        | SIZE        |
| R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h | R-0h R/W-0h |

## Table 14-9100. R5FSS\_RAT\_CTRL\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                               |
|-------|----------|--------|---------|---------------------------------------------------------------------------|
| 31    | EN       | R/W    | 0h      | Enable for the region.                                                    |
| 30-6  | RESERVED | R      | 0h      | Reserved.                                                                 |
| 5-0   | SIZE     | R/W    | 0h      | Size of the region in address bits. 0h = 1B 1h = 2B 2h = 4B ... 20h = 4GB |

## 14.3.4.1.4 R5FSS\_RAT\_BASE\_j Register (Offset = 24h + formula) [reset = 0h]

R5FSS\_RAT\_BASE\_j is shown in Figure 14-4509 and described in Table 14-9102.

Return to Summary Table.

This register is used for the base address for a region. This is the source address for matching to a region.

Offset = 24h + (j * 10h); where j = 0h to Fh.

## Table 14-9101. R5FSS\_RAT\_BASE\_j Instances

| Instance      | Physical Address     |
|---------------|----------------------|
| R5FSS_RAT_CFG | 2FFE 0024h + formula |

## Figure 14-4509. R5FSS\_RAT\_BASE\_j Register

| 31   | 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 BASE   |
|------|--------------------------------------------------------------------------------------|
|      | R/W-0h                                                                               |

## Table 14-9102. R5FSS\_RAT\_BASE\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------|
| 31-0  | BASE    | R/W    | 0h      | Base address for the region. It must be aligned to the programmed size. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.4.1.5 R5FSS\_RAT\_TRANS\_L\_j Register (Offset = 28h + formula) [reset = 0h]

R5FSS\_RAT\_TRANS\_L\_j is shown in Figure 14-4510 and described in Table 14-9104.

Return to Summary Table.

This register contains the translated lower address bits for a region.

Offset = 28h + (j * 10h); where j = 0h to Fh.

## Table 14-9103. R5FSS\_RAT\_TRANS\_L\_j Instances

| Instance      | Physical Address     |
|---------------|----------------------|
| R5FSS_RAT_CFG | 2FFE 0028h + formula |

## Figure 14-4510. R5FSS\_RAT\_TRANS\_L\_j Register

| 31   | 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 LOWER   |
|------|---------------------------------------------------------------------------------------|
|      | R/W-0h                                                                                |

## Table 14-9104. R5FSS\_RAT\_TRANS\_L\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                              |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------|
| 31-0  | LOWER   | R/W    | 0h      | Translated lower address bits for the region. It must be aligned to the programmed size. |

## 14.3.4.1.6 R5FSS\_RAT\_TRANS\_U\_j Register (Offset = 2Ch + formula) [reset = 0h]

R5FSS\_RAT\_TRANS\_U\_j is shown in Figure 14-4511 and described in Table 14-9106.

Return to Summary Table.

This register contains the translated upper address bits for a region.

Offset = 2Ch + (j * 10h); where j = 0h to Fh

## Table 14-9105. R5FSS\_RAT\_TRANS\_U\_j Instances

| Instance      | Physical Address     |
|---------------|----------------------|
| R5FSS_RAT_CFG | 2FFE 002Ch + formula |

## Figure 14-4511. R5FSS\_RAT\_TRANS\_U\_j Register

| 31 30 29   | 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 RESERVED UPPER   |
|------------|---------------------------------------------------------------------------------------------|
| R-0h       | R/W-0h                                                                                      |

## Table 14-9106. R5FSS\_RAT\_TRANS\_U\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31-16 | RESERVED | R      | 0h      | Reserved.                                     |
| 15-0  | UPPER    | R/W    | 0h      | Translated upper address bits for the region. |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 14.3.4.1.7 R5FSS\_RAT\_DESTINATION\_ID Register (Offset = 804h) [reset = 0h]

R5FSS\_RAT\_DESTINATION\_ID is shown in Figure 14-4512 and described in Table 14-9108.

Return to Summary Table.

This register defines the destination ID value for error messages.

## Table 14-9107. R5FSS\_RAT\_DESTINATION\_ID Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0804h         |

## Figure 14-4512. R5FSS\_RAT\_DESTINATION\_ID Register

| 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7   | 6 5 4 3 2 1   |
|---------------------------------------------------------------------------|---------------|
| RESERVED                                                                  | DEST_ID       |
| R-0h                                                                      | R/W-0h        |

## Table 14-9108. R5FSS\_RAT\_DESTINATION\_ID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description     |
|-------|----------|--------|---------|-----------------|
| 31-8  | RESERVED | R      | 0h      | Reserved.       |
| 7-0   | DEST_ID  | R/W    | 0h      | Destination ID. |

<!-- image -->

## 14.3.4.1.8 R5FSS\_RAT\_EXCEPTION\_LOGGING\_CONTROL Register (Offset = 820h) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_LOGGING\_CONTROL is shown in Figure 14-4513 and described in Table 14-9110.

Return to Summary Table.

This register controls the exception logging.

## Table 14-9109.

## R5FSS\_RAT\_EXCEPTION\_LOGGING\_CONTROL

## Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0820h         |

## Figure 14-4513. R5FSS\_RAT\_EXCEPTION\_LOGGING\_CONTROL Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25           | 24        |
|----------|----------|----------|----------|----------|----------|--------------|-----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED     | RESERVED  |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h         | R-0h      |
| 23       | 22       | 21       | 20       | 19       | 18       | 17           | 16        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED     | RESERVED  |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h         | R-0h      |
| 15       | 14       | 13       | 12       | 11       | 10       | 9            | 8         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED     | RESERVED  |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h         | R-0h      |
| 7        | 6        | 5        | 4        | 3        | 2        | 1            | 0         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | DISABLE_INTR | DISABLE_F |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R/W-0h       | R/W-0h    |

## Table 14-9110. R5FSS\_RAT\_EXCEPTION\_LOGGING\_CONTROL Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                          |
|-------|--------------|--------|---------|--------------------------------------|
| 31-2  | RESERVED     | R      | 0h      | Reserved.                            |
| 1     | DISABLE_INTR | R/W    | 0h      | Disables logging interrupt when set. |
| 0     | DISABLE_F    | R/W    | 0h      | Disables logging when set.           |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.4.1.9 R5FSS\_RAT\_EXCEPTION\_LOGGING\_HEADER0 Register (Offset = 824h) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_LOGGING\_HEADER0 is shown in Figure 14-4514 and described in Table 14-9112.

Return to Summary Table.

This register contains the first word of the header.

## Table 14-9111. R5FSS\_RAT\_EXCEPTION\_LOGGING\_HEADER0

## Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0824h         |

## Figure 14-4514. R5FSS\_RAT\_EXCEPTION\_LOGGING\_HEADER0 Register

| 31 30 29 28 27   | 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 SRC_ID   | 5 4 3 2 1 DEST_ID   |
|------------------|-------------------------------------------------------|---------------------|
| TYPE_F           | R-0h                                                  |                     |
| R-0h             |                                                       | R-0h                |

## Table 14-9112. R5FSS\_RAT\_EXCEPTION\_LOGGING\_HEADER0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description     |
|-------|---------|--------|---------|-----------------|
| 31-24 | TYPE_F  | R      | 0h      | Type. 4h = RAT. |
| 23-8  | SRC_ID  | R      | 0h      | Source ID.      |
| 7-0   | DEST_ID | R      | 0h      | Destination ID. |

<!-- image -->

## 14.3.4.1.10 R5FSS\_RAT\_EXCEPTION\_LOGGING\_HEADER1 Register (Offset = 828h) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_LOGGING\_HEADER1 is shown in Figure 14-4515 and described in Table 14-9114.

Return to Summary Table.

This register contains the second word of the header.

## Table 14-9113. R5FSS\_RAT\_EXCEPTION\_LOGGING\_HEADER1

## Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0828h         |

## Figure 14-4515. R5FSS\_RAT\_EXCEPTION\_LOGGING\_HEADER1 Register

| 31 30 29 28 27 GROUP   | 26 25 24 23 22 21 20 19 18 17 16 15 14 13 CODE   | 9 8 7 6 RESERVED   |
|------------------------|--------------------------------------------------|--------------------|
| R-0h                   | R-0h                                             | R-0h               |

## Table 14-9114. R5FSS\_RAT\_EXCEPTION\_LOGGING\_HEADER1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                         |
|-------|----------|--------|---------|-------------------------------------|
| 31-24 | GROUP    | R      | 0h      | Group.                              |
| 23-16 | CODE     | R      | 0h      | Code. 1h = Boundary crossing error. |
| 15-0  | RESERVED | R      | 0h      | Reserved.                           |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.4.1.11 R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA0 Register (Offset = 82Ch) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA0 is shown in Figure 14-4516 and described in Table 14-9116.

Return to Summary Table.

This register contains the first word of the data.

## Table 14-9115. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA0

## Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 082Ch         |

## Figure 14-4516. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA0 Register

| 31   | 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1   |
|------|------------------------------------------------------------------------------------|
|      | ADDR_L                                                                             |
|      | R-0h                                                                               |

## Table 14-9116. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description            |
|-------|---------|--------|---------|------------------------|
| 31-0  | ADDR_L  | R      | 0h      | Address lower 32 bits. |

<!-- image -->

## 14.3.4.1.12 R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA1 Register (Offset = 830h) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA1 is shown in Figure 14-4517 and described in Table 14-9118.

Return to Summary Table.

This register contains the second word of the data.

## Table 14-9117. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA1

## Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0830h         |

## Figure 14-4517. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA1 Register

| 31 30 29 28   | 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 0   |
|---------------|-----------------------------------------------------------------------------|
| RESERVED      | ADDR_H                                                                      |
| R-0h          | R-0h                                                                        |

## Table 14-9118. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description            |
|-------|----------|--------|---------|------------------------|
| 31-16 | RESERVED | R      | 0h      | Reserved.              |
| 15-0  | ADDR_H   | R      | 0h      | Address upper 12 bits. |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.4.1.13 R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA2 Register (Offset = 834h) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA2 is shown in Figure 14-4518 and described in Table 14-9120.

Return to Summary Table.

This register contains the third word of the data.

Table 14-9119. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA2

## Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0834h         |

## Figure 14-4518. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA2 Register

| 31       | 30       | 29       | 28      | 27      | 26        | 25      | 24      |
|----------|----------|----------|---------|---------|-----------|---------|---------|
| RESERVED | RESERVED | RESERVED | ROUTEID | ROUTEID | ROUTEID   | ROUTEID | ROUTEID |
| R-0h     | R-0h     | R-0h     | R-0h    | R-0h    | R-0h      | R-0h    | R-0h    |
| 23       | 22       | 21       | 20      | 19      | 18        | 17      | 16      |
| ROUTEID  | ROUTEID  | ROUTEID  | ROUTEID | ROUTEID | ROUTEID   | ROUTEID | ROUTEID |
| R-0h     | R-0h     | R-0h     | R-0h    | R-0h    | R-0h      | R-0h    | R-0h    |
| 15       | 14       | 13       | 12      | 11      | 10        | 9       | 8       |
| RESERVED | RESERVED | WRITE    | READ    | DEBUG   | CACHEABLE | PRIV    | SECURE  |
| R-0h     | R-0h     | R-0h     | R-0h    | R-0h    | R-0h      | R-0h    | R-0h    |
| 7        | 6        | 5        | 4       | 3       | 2         | 1       | 0       |
| PRIV_ID  | PRIV_ID  | PRIV_ID  | PRIV_ID | PRIV_ID | PRIV_ID   | PRIV_ID | PRIV_ID |
| R-0h     | R-0h     | R-0h     | R-0h    | R-0h    | R-0h      | R-0h    | R-0h    |

## Table 14-9120. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description   |
|-------|-----------|--------|---------|---------------|
| 31-28 | RESERVED  | R      | 0h      | Reserved.     |
| 27-16 | ROUTEID   | R      | 0h      | Route ID.     |
| 15-14 | RESERVED  | R      | 0h      | Reserved.     |
| 13    | WRITE     | R      | 0h      | Write.        |
| 12    | READ      | R      | 0h      | Read.         |
| 11    | DEBUG     | R      | 0h      | Debug.        |
| 10    | CACHEABLE | R      | 0h      | Cacheable.    |
| 9     | PRIV      | R      | 0h      | Priv.         |
| 8     | SECURE    | R      | 0h      | Secure.       |
| 7-0   | PRIV_ID   | R      | 0h      | Priv ID.      |

<!-- image -->

## 14.3.4.1.14 R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA3 Register (Offset = 838h) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA3 is shown in Figure 14-4519 and described in Table 14-9122.

Return to Summary Table.

This register contains the fourth word of the data. Reading this register will clear the error pending bit.

## Table 14-9121. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA3

## Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0838h         |

## Figure 14-4519. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA3 Register

| 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 RESERVED   |
|------------------------------------------------------------------------------|
| BYTECNT                                                                      |
| R-0h R-0h                                                                    |

## Table 14-9122. R5FSS\_RAT\_EXCEPTION\_LOGGING\_DATA3 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31-10 | RESERVED | R      | 0h      | Reserved.     |
| 9-0   | BYTECNT  | R      | 0h      | Byte count.   |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.4.1.15 R5FSS\_RAT\_EXCEPTION\_PEND\_SET Register (Offset = 840h) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_PEND\_SET is shown in Figure 14-4520 and described in Table 14-9124.

Return to Summary Table.

This register allows to set the exception pending signal.

## Table 14-9123.

## R5FSS\_RAT\_EXCEPTION\_PEND\_SET Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0840h         |

## Figure 14-4520. R5FSS\_RAT\_EXCEPTION\_PEND\_SET Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | PEND_SET |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R/W1S-0h |

## Table 14-9124. R5FSS\_RAT\_EXCEPTION\_PEND\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                    |
|-------|----------|--------|---------|------------------------------------------------|
| 31-1  | RESERVED | R      | 0h      | Reserved.                                      |
| 0     | PEND_SET | R/W1S  | 0h      | Write a 1 to set the exception pending signal. |

<!-- image -->

## 14.3.4.1.16 R5FSS\_RAT\_EXCEPTION\_PEND\_CLEAR Register (Offset = 844h) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_PEND\_CLEAR is shown in Figure 14-4521 and described in Table 14-9126.

Return to Summary Table.

This register allows to clear the pend signal.

Table 14-9125.

## R5FSS\_RAT\_EXCEPTION\_PEND\_CLEAR Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0844h         |

## Figure 14-4521. R5FSS\_RAT\_EXCEPTION\_PEND\_CLEAR Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | PEND_CLR |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R/W1C-0h |

## Table 14-9126. R5FSS\_RAT\_EXCEPTION\_PEND\_CLEAR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                      |
|-------|----------|--------|---------|--------------------------------------------------|
| 31-1  | RESERVED | R      | 0h      | Reserved.                                        |
| 0     | PEND_CLR | R/W1C  | 0h      | Write a 1 to clear the exception pending signal. |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.4.1.17 R5FSS\_RAT\_EXCEPTION\_ENABLE\_SET Register (Offset = 848h) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_ENABLE\_SET is shown in Figure 14-4522 and described in Table 14-9128.

Return to Summary Table.

This register allows to set the interrupt enable signal.

Table 14-9127.

## R5FSS\_RAT\_EXCEPTION\_ENABLE\_SET Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0848h         |

## Figure 14-4522. R5FSS\_RAT\_EXCEPTION\_ENABLE\_SET Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24         |
|----------|----------|----------|----------|----------|----------|----------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | ENABLE_SET |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R/W1S-0h   |

## Table 14-9128. R5FSS\_RAT\_EXCEPTION\_ENABLE\_SET Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                             |
|-------|------------|--------|---------|---------------------------------------------------------|
| 31-1  | RESERVED   | R      | 0h      | Reserved.                                               |
| 0     | ENABLE_SET | R/W1S  | 0h      | Write a 1 to set the exception interrupt enable signal. |

<!-- image -->

## 14.3.4.1.18 R5FSS\_RAT\_EXCEPTION\_ENABLE\_CLEAR Register (Offset = 84Ch) [reset = 0h]

R5FSS\_RAT\_EXCEPTION\_ENABLE\_CLEAR is shown in Figure 14-4523 and described in Table 14-9130.

Return to Summary Table.

This register allows to clear the interrupt enable signal.

## Table 14-9129. R5FSS\_RAT\_EXCEPTION\_ENABLE\_CLEAR

## Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 084Ch         |

## Figure 14-4523. R5FSS\_RAT\_EXCEPTION\_ENABLE\_CLEAR Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24         |
|----------|----------|----------|----------|----------|----------|----------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | ENABLE_CLR |
| R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R-0h     | R/W1C-0h   |

## Table 14-9130. R5FSS\_RAT\_EXCEPTION\_ENABLE\_CLEAR Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                               |
|-------|------------|--------|---------|-----------------------------------------------------------|
| 31-1  | RESERVED   | R      | 0h      | Reserved.                                                 |
| 0     | ENABLE_CLR | R/W1C  | 0h      | Write a 1 to clear the exception interrupt enable signal. |