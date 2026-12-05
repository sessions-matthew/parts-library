<!-- image -->

## 14.3.4.1.19 R5FSS\_RAT\_EOI\_REG Register (Offset = 850h) [reset = 0h]

R5FSS\_RAT\_EOI\_REG is shown in Figure 14-4524 and described in Table 14-9132.

Return to Summary Table.

EOI Register.

The EOI register is used to re-trigger the pulse interrupt signal to ensure that any nested interrupt events are serviced. The software interrupt handler must write to the EOI register at the end of the current interrupt processing routine, so that new events can re-trigger the pulse interrupt signal again. For level interrupt signals the EOI register is not functional and must not be used.

## Table 14-9131. R5FSS\_RAT\_EOI\_REG Instances

| Instance      | Physical Address   |
|---------------|--------------------|
| R5FSS_RAT_CFG | 2FFE 0850h         |

## Figure 14-4524. R5FSS\_RAT\_EOI\_REG Register

| 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1   | 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1   |
|---------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| RESERVED                                                                              | EOI_WR                                                                                |
| R-0h                                                                                  | R/W-0h                                                                                |

## Table 14-9132. R5FSS\_RAT\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31-16 | RESERVED | R      | 0h      | Reserved.     |
| 15-0  | EOI_WR   | R/W    | 0h      | EOI value.    |

## 14.3.5 R5FSS\_VIM Registers

## 14.3.5.1 R5FSS\_VIM Registers

Table 14-9134 lists the memory-mapped registers for the R5FSS\_VIM module. All register offset addresses not listed in Table 14-9134 should be considered as reserved locations and the register contents should not be modified.

## Table 14-9133. R5FSS\_VIM Instances

| Instance      | WKUP Base Address   |
|---------------|---------------------|
| R5FSS_VIC_CFG | 2FFF 0000h (1)      |

- (1) R5FSS0 private memory-mapped register space. This region is only accessible by its associated R5F core; it is not accessible by any other SoC initiator.

Table 14-9134. R5FSS\_VIM Registers

| Offset          | Acronym                 | Register Name                              | WKUP_R5FSS_VIC_CFG Physical Address   |
|-----------------|-------------------------|--------------------------------------------|---------------------------------------|
| 0h              | R5FSS_VIM_PID           | Revision register                          | 2FFF 0000h                            |
| 4h              | R5FSS_VIM_INFO          | Info register                              | 2FFF 0004h                            |
| 8h              | R5FSS_VIM_PRIIRQ        | Prioritized IRQ register                   | 2FFF 0008h                            |
| Ch              | R5FSS_VIM_PRIFIQ        | Prioritized FIQ register                   | 2FFF 000Ch                            |
| 10h             | R5FSS_VIM_IRQGSTS       | IRQ group status register                  | 2FFF 0010h                            |
| 14h             | R5FSS_VIM_FIQGSTS       | FIQ group status register                  | 2FFF 0014h                            |
| 18h             | R5FSS_VIM_IRQVEC        | IRQ vector address register                | 2FFF 0018h                            |
| 1Ch             | R5FSS_VIM_FIQVEC        | FIQ vector address register                | 2FFF 001Ch                            |
| 20h             | R5FSS_VIM_ACTIRQ        | Active IRQ register                        | 2FFF 0020h                            |
| 24h             | R5FSS_VIM_ACTFIQ        | Active FIQ register                        | 2FFF 0024h                            |
| 30h             | R5FSS_VIM_DEDVEC        | DED vector address register                | 2FFF 0030h                            |
| 400h + formula  | R5FSS_VIM_RAW_j         | Raw status/set register                    | 2FFF 0400h + formula                  |
| 404h + formula  | R5FSS_VIM_STS_j         | Interrupt enable status/clear register     | 2FFF 0404h + formula                  |
| 408h + formula  | R5FSS_VIM_INTR_EN_SET_j | Interrupt enable set register              | 2FFF 0408h + formula                  |
| 40Ch + formula  | R5FSS_VIM_INTR_EN_CLR_j | Interrupt enabled clear register           | 2FFF 040Ch + formula                  |
| 410h + formula  | R5FSS_VIM_IRQSTS_j      | IRQ interrupt enable status/clear register | 2FFF 0410h + formula                  |
| 414h + formula  | R5FSS_VIM_FIQSTS_j      | FIQ interrupt enable status/clear register | 2FFF 0414h + formula                  |
| 418h + formula  | R5FSS_VIM_INTMAP_j      | Interrupt map register                     | 2FFF 0418h + formula                  |
| 41Ch + formula  | R5FSS_VIM_INTTYPE_j     | Interrupt type register                    | 2FFF 041Ch + formula                  |
| 1000h + formula | R5FSS_VIM_PRI_INT_j     | Interrupt priority register                | 2FFF 1000h + formula                  |
| 2000h + formula | R5FSS_VIM_VEC_INT_j     | Interrupt vector register                  | 2FFF 2000h + formula                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.5.1.1 R5FSS\_VIM\_PID Register (Offset = 0h) [reset = 60900001h]

R5FSS\_VIM\_PID is shown in Figure 14-4525 and described in Table 14-9136.

Return to Summary Table.

This register contains the major and minor revisions for the module.

## Table 14-9135. R5FSS\_VIM\_PID Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0000h              |

## Figure 14-4525. R5FSS\_VIM\_PID Register

| 31          | 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1   |
|-------------|------------------------------------------------------------------------------------|
| REV         | REV                                                                                |
| R-60900001h | R-60900001h                                                                        |

LEGEND: R = Read Only; -n = value after reset

## Table 14-9136. R5FSS\_VIM\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset     | Description                                          |
|-------|---------|--------|-----------|------------------------------------------------------|
| 31-0  | REV     | R      | 60900001h | TI internal data. Identifies revision of peripheral. |

## 14.3.5.1.2 R5FSS\_VIM\_INFO Register (Offset = 4h) [reset = 200h]

R5FSS\_VIM\_INFO is shown in Figure 14-4526 and described in Table 14-9138.

Return to Summary Table.

This contains information about the configuration of the R5FSS\_VIM.

## Table 14-9137. R5FSS\_VIM\_INFO Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0004h              |

## Figure 14-4526. R5FSS\_VIM\_INFO Register

| 31 30 29   | 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 RESERVED INTERRUPTS   |
|------------|--------------------------------------------------------------------------------------------------|
| R-0h       | R-200h                                                                                           |

LEGEND: R = Read Only; -n = value after reset

## Table 14-9138. R5FSS\_VIM\_INFO Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                              |
|-------|------------|--------|---------|----------------------------------------------------------|
| 31-11 | RESERVED   | R      | 0h      | Reserved. Reads return 0. Writes have no effect.         |
| 10-0  | INTERRUPTS | R      | 200h    | Indicates the number of interrupts supported by the VIM. |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 14.3.5.1.3 R5FSS\_VIM\_PRIIRQ Register (Offset = 8h) [reset = 0h]

R5FSS\_VIM\_PRIIRQ is shown in Figure 14-4527 and described in Table 14-9140.

Return to Summary Table.

This register contains the number of the highest priority pending IRQ.

## Table 14-9139. R5FSS\_VIM\_PRIIRQ Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0008h              |

## Figure 14-4527. R5FSS\_VIM\_PRIIRQ Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| VALID        | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     |
| R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| RESERVED     | RESERVED     | RESERVED     | RESERVED     | PRI          | PRI          | PRI          | PRI          |
| R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM |
| R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| NUM          | NUM          | NUM          | NUM          | NUM          | NUM          | NUM          | NUM          |
| R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         |

LEGEND: R = Read Only; -n = value after reset

## Table 14-9140. R5FSS\_VIM\_PRIIRQ Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                     |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | VALID    | R      | 0h      | This field indicates if the NUM field of this register is valid. 0h = NUM field is invalid (no pending IRQ interrupts) 1h = NUM field is valid (pending IRQ interrupt)                                                                                                                                                          |
| 30-20 | RESERVED | R      | 0h      | Reserved. Reads return 0. Writes have no effect.                                                                                                                                                                                                                                                                                |
| 19-16 | PRI      | R      | 0h      | This field indicates the priority of the pending IRQ interrupt. 0h = Highest priority ... Fh = Lowest priority This field is only valid if the VALID flag of this register is set. Otherwise the value is unpredictable.                                                                                                        |
| 15-10 | RESERVED | R      | 0h      | Reserved. Reads return 0. Writes have no effect.                                                                                                                                                                                                                                                                                |
| 9-0   | NUM      | R      | 0h      | This field indicates the interrupt number of the pending IRQ interrupt with the highest priority. 0h = Interrupt 0 1h = Interrupt 1 ... 3FFh = Interrupt 1023 (Note: The highest supported value is device-specific.) This field is only valid if the VALID flag of this register is set. Otherwise the value is unpredictable. |

## 14.3.5.1.4 R5FSS\_VIM\_PRIFIQ Register (Offset = Ch) [reset = 0h]

R5FSS\_VIM\_PRIFIQ is shown in Figure 14-4528 and described in Table 14-9142.

Return to Summary Table.

This register contains the number of the highest priority pending FIQ.

## Table 14-9141. R5FSS\_VIM\_PRIFIQ Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 000Ch              |

## Figure 14-4528. R5FSS\_VIM\_PRIFIQ Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| VALID        | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     |
| R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| RESERVED     | RESERVED     | RESERVED     | RESERVED     | PRI          | PRI          | PRI          | PRI          |
| R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM |
| R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| NUM          | NUM          | NUM          | NUM          | NUM          | NUM          | NUM          | NUM          |
| R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         |

LEGEND: R = Read Only; -n = value after reset

Table 14-9142. R5FSS\_VIM\_PRIFIQ Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                     |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | VALID    | R      | 0h      | This field indicates if the NUM field of this register is valid. 0h = NUM field is invalid (no pending FIQ interrupts) 1h = NUM field is valid (pending FIQ interrupt)                                                                                                                                                          |
| 30-20 | RESERVED | R      | 0h      | Reserved. Reads return 0. Writes have no effect.                                                                                                                                                                                                                                                                                |
| 19-16 | PRI      | R      | 0h      | This field indicates the priority of the pending FIQ interrupt. 0h = Highest priority ... Fh = Lowest priority This field is only valid if the VALID flag of this register is set. Otherwise the value is unpredictable.                                                                                                        |
| 15-10 | RESERVED | R      | 0h      | Reserved. Reads return 0. Writes have no effect.                                                                                                                                                                                                                                                                                |
| 9-0   | NUM      | R      | 0h      | This field indicates the interrupt number of the pending FIQ interrupt with the highest priority. 0h = Interrupt 0 1h = Interrupt 1 ... 3FFh = Interrupt 1023 (Note: The highest supported value is device-specific.) This field is only valid if the VALID flag of this register is set. Otherwise the value is unpredictable. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.5.1.5 R5FSS\_VIM\_IRQGSTS Register (Offset = 10h) [reset = 0h]

R5FSS\_VIM\_IRQGSTS is shown in Figure 14-4529 and described in Table 14-9144.

Return to Summary Table.

This register indicates which groups of interrupts have pending, unmasked IRQ interrupts.

## Table 14-9143. R5FSS\_VIM\_IRQGSTS Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0010h              |

## Figure 14-4529. R5FSS\_VIM\_IRQGSTS Register

| 31   | 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1   |
|------|------------------------------------------------------------------------------------|
|      | STS                                                                                |
|      | R-0h                                                                               |

LEGEND: R = Read Only; -n = value after reset

## Table 14-9144. R5FSS\_VIM\_IRQGSTS Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-0  | STS     | R      | 0h      | This field indicates that one or more interrupts in group M are mapped to IRQ, unmasked, and pending. Bit 0 corresponds to group 0, bit 1 corresponds to group 1, etc. The interrupts associated with each group are [(M*32)+31:M*32] |

## 14.3.5.1.6 R5FSS\_VIM\_FIQGSTS Register (Offset = 14h) [reset = 0h]

R5FSS\_VIM\_FIQGSTS is shown in Figure 14-4530 and described in Table 14-9146.

Return to Summary Table.

This register indicates which groups of interrupts have pending, unmasked FIQ interrupts.

## Table 14-9145. R5FSS\_VIM\_FIQGSTS Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0014h              |

## Figure 14-4530. R5FSS\_VIM\_FIQGSTS Register

| 31   | 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1   |
|------|------------------------------------------------------------------------------------|
|      | STS                                                                                |
|      | R-0h                                                                               |

LEGEND: R = Read Only; -n = value after reset

## Table 14-9146. R5FSS\_VIM\_FIQGSTS Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-0  | STS     | R      | 0h      | This field indicates that one or more interrupts in group M are mapped to FIQ, unmasked, and pending. Bit 0 corresponds to group 0, bit 1 corresponds to group 1, etc. The interrupts associated with each group are [(M*32)+31:M*32] |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.5.1.7 R5FSS\_VIM\_IRQVEC Register (Offset = 18h) [reset = 0h]

R5FSS\_VIM\_IRQVEC is shown in Figure 14-4531 and described in Table 14-9148.

Return to Summary Table.

This register contains the 32-bit interrupt vector address of the currently pending IRQ.

## Table 14-9147. R5FSS\_VIM\_IRQVEC Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0018h              |

## Figure 14-4531. R5FSS\_VIM\_IRQVEC Register

| 31 30   | 29   | 13 12 11 10 9   | 8 7   | 6   | 5   | 4 3   | 2 1 0     |
|---------|------|-----------------|-------|-----|-----|-------|-----------|
|         |      |                 |       |     |     |       | RESE RVED |
|         |      |                 |       |     |     |       | R-0h      |

LEGEND: R = Read Only; -n = value after reset

## Table 14-9148. R5FSS\_VIM\_IRQVEC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-2  | ADDR     | R      | 0h      | This field contains the upper 30 bits of the 32-bit interrupt vector address (addresses must be 32-bit aligned) of the currently pending highest priority IRQ (as indicated by the R5FSS_VIM_PRIIRQ[9-0] NUM field). Reading this register returns the interrupt vector address of the pending IRQ with the highest priority. It also has the following effects: - Mask all IRQ interrupts of an equivalent or lower priority - De-asserts the IRQn signal - De-asserts the coreN_IRQADDRV signal (if set) - Loads R5FSS_VIM_ACTIRQ Writing any value to this register will not alter its contents, but will have the following effect: - Remove the mask on all IRQ priorities This field is only valid if the R5FSS_VIM_PRIIRQ[31] VALID flag is set. |
| 1-0   | RESERVED | R      | 0h      | Reserved. Read as 0. The lower 2 bits of the 32-bit vector address are always 0. (Vector addresses must be 32-bit aligned.)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

## 14.3.5.1.8 R5FSS\_VIM\_FIQVEC Register (Offset = 1Ch) [reset = 0h]

R5FSS\_VIM\_FIQVEC is shown in Figure 14-4532 and described in Table 14-9150.

Return to Summary Table.

This register contains the 32-bit interrupt vector address of the currently pending FIQ.

## Table 14-9149. R5FSS\_VIM\_FIQVEC Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 001Ch              |

## Figure 14-4532. R5FSS\_VIM\_FIQVEC Register

| 31 30   | 29   | 13 12 11 10 9   | 8 7   | 6   | 5   | 4 3   | 2 1 0     |
|---------|------|-----------------|-------|-----|-----|-------|-----------|
|         |      |                 |       |     |     |       | RESE RVED |
|         |      |                 |       |     |     |       | R-0h      |

LEGEND: R = Read Only; -n = value after reset

## Table 14-9150. R5FSS\_VIM\_FIQVEC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-2  | ADDR     | R      | 0h      | This field contains the upper 30 bits of the 32-bit interrupt vector address (addresses must be 32-bit aligned) of the currently pending highest priority FIQ (as indicated by the R5FSS_VIM_PRIFIQ[9-0] NUM field). Reading this register returns the interrupt vector address of the pending FIQ with the highest priority. It also has the following effects: - Mask all FIQ interrupts of an equivalent or lower priority - De-asserts the FIQn signal - Loads R5FSS_VIM_ACTFIQ Writing any value to this register will not alter its contents, but will have the following effect: - Remove the mask on all FIQ priorities This field is only valid if the R5FSS_VIM_PRIFIQ[31] VALID flag is set. |
| 1-0   | RESERVED | R      | 0h      | Reserved. Read as 0. The lower 2 bits of the 32-bit vector address are always 0. (Vector addresses must be 32-bit aligned.)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 14.3.5.1.9 R5FSS\_VIM\_ACTIRQ Register (Offset = 20h) [reset = 0h]

R5FSS\_VIM\_ACTIRQ is shown in Figure 14-4533 and described in Table 14-9152.

Return to Summary Table.

This register contains the number of the active IRQ.

## Table 14-9151. R5FSS\_VIM\_ACTIRQ Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0020h              |

## Figure 14-4533. R5FSS\_VIM\_ACTIRQ Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| VALID        | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     |
| R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| RESERVED     | RESERVED     | RESERVED     | RESERVED     | PRI          | PRI          | PRI          | PRI          |
| R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM |
| R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| NUM          | NUM          | NUM          | NUM          | NUM          | NUM          | NUM          | NUM          |
| R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         |

LEGEND: R = Read Only; -n = value after reset

## Table 14-9152. R5FSS\_VIM\_ACTIRQ Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | VALID    | R      | 0h      | This field indicates if the NUM field of this register is valid. This field is set whenever the R5FSS_VIM_IRQVEC is read. It is cleared whenever the R5FSS_VIM_IRQVEC is written. 0h = NUM field is invalid (no active IRQ interrupts) 1h = NUM field is valid (active IRQ interrupt) |
| 30-20 | RESERVED | R      | 0h      | Reserved. Reads return 0. Writes have no effect.                                                                                                                                                                                                                                      |
| 19-16 | PRI      | R      | 0h      | This field indicates the priority of the active IRQ interrupt. 0h = Highest priority ... Fh = Lowest priority This field is only valid if the VALID flag of this register is set. Otherwise the value is unpredictable.                                                               |
| 15-10 | RESERVED | R      | 0h      | Reserved. Reads return 0. Writes have no effect.                                                                                                                                                                                                                                      |

<!-- image -->

## Table 14-9152. R5FSS\_VIM\_ACTIRQ Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 9-0   | NUM     | R      | 0h      | This field indicates the interrupt number of the active IRQ interrupt. This field is loaded with the value from the R5FSS_VIM_PRIIRQ whenever the R5FSS_VIM_IRQVEC is read. 0h = Interrupt 0 1h = Interrupt 1 … 3FFh = Interrupt 1023 (Note: The highest supported value is device-specific.) This field is only valid if the VALID flag of this register is set. Otherwise the value is unpredictable. |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.5.1.10 R5FSS\_VIM\_ACTFIQ Register (Offset = 24h) [reset = 0h]

R5FSS\_VIM\_ACTFIQ is shown in Figure 14-4534 and described in Table 14-9154.

Return to Summary Table.

This register contains the number of the active FIQ.

## Table 14-9153. R5FSS\_VIM\_ACTFIQ Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0024h              |

## Figure 14-4534. R5FSS\_VIM\_ACTFIQ Register

| 31           | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| VALID        | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     |
| R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         |
| 23           | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| RESERVED     | RESERVED     | RESERVED     | RESERVED     | PRI          | PRI          | PRI          | PRI          |
| R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    |
| 15           | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM | RESERVED NUM |
| R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    | R-0h R-0h    |
| 7            | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| NUM          | NUM          | NUM          | NUM          | NUM          | NUM          | NUM          | NUM          |
| R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         | R-0h         |

LEGEND: R = Read Only; -n = value after reset

## Table 14-9154. R5FSS\_VIM\_ACTFIQ Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | VALID    | R      | 0h      | This field indicates if the NUM field of this register is valid. This field is set whenever the R5FSS_VIM_PRIFIQ is read. It is cleared whenever the R5FSS_VIM_FIQVEC is written. 0h = NUM field is invalid (no active FIQ interrupts) 1h = NUM field is valid (active FIQ interrupt) |
| 30-20 | RESERVED | R      | 0h      | Reserved. Reads return 0. Writes have no effect.                                                                                                                                                                                                                                      |
| 19-16 | PRI      | R      | 0h      | This field indicates the priority of the active FIQ interrupt. 0h = Highest priority ... Fh = Lowest priority This field is only valid if the VALID flag of this register is set. Otherwise the value is unpredictable.                                                               |
| 15-10 | RESERVED | R      | 0h      | Reserved. Reads return 0. Writes have no effect.                                                                                                                                                                                                                                      |

<!-- image -->

## Table 14-9154. R5FSS\_VIM\_ACTFIQ Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 9-0   | NUM     | R      | 0h      | This field indicates the interrupt number of the active FIQ interrupt. This field is loaded with the value from the R5FSS_VIM_PRIFIQ whenever the R5FSS_VIM_FIQVEC is read. 0h = Interrupt 0 1h = Interrupt 1 … 3FFh = Interrupt 1023 (Note: The highest supported value is device-specific.) This field is only valid if the VALID flag of this register is set. Otherwise the value is unpredictable. |

<!-- image -->

## 14.3.5.1.11 R5FSS\_VIM\_DEDVEC Register (Offset = 30h) [reset = 0h]

R5FSS\_VIM\_DEDVEC is shown in Figure 14-4535 and described in Table 14-9156.

Return to Summary Table.

This register contains the 32-bit interrupt vector address to be used as a default in case of a DED error in any of the vectors.

## Table 14-9155. R5FSS\_VIM\_DEDVEC Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0030h              |

## Figure 14-4535. R5FSS\_VIM\_DEDVEC Register

| 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9   | 8 7   | 6   | 5 4   | 3   | 2 1 0     |
|--------------------------------------------------------------|-------|-----|-------|-----|-----------|
| ADDR                                                         |       |     |       |     | RESE RVED |
| R/W-0h                                                       |       |     |       |     | R-0h      |

LEGEND: R = Read Only; R/W = Read/Write; -n = value after reset

## Table 14-9156. R5FSS\_VIM\_DEDVEC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-2  | ADDR     | R/W    | 0h      | This field contains the upper 30 bits of the 32-bit interrupt vector address (the address must be 32-bit aligned) of an interrupt to be used if an uncorrectable double-bit error (DED) is detected in any of the interrupt vector addresses. If there is a DED, both the R5FSS_VIM_IRQVEC and R5FSS_VIM_FIQVEC registers (along with the VECADDR output) will be populated with the value in this field instead of their normal vector. - ECC Aggregator will indicate where there was a DED. Software may go correct that one location. - Software may keep an ISR at the DED vector which corrects the vectors or otherwise deals with the scenario. - This mechanism is provided because there is no way to indicate on the coreN_IRQADDR to the CPU that the vector is invalid, and it is undesirable to have the CPU jump to a random address. |
| 1-0   | RESERVED | R      | 0h      | Reserved. Read as 0. The lower 2 bits of the 32-bit vector address are always 0. (Vector addresses must be 32-bit aligned.)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

## 14.3.5.1.12 R5FSS\_VIM\_RAW\_j Register (Offset = 400h + formula) [reset = 0h]

R5FSS\_VIM\_RAW\_j is shown in Figure 14-4536 and described in Table 14-9158.

Return to Summary Table.

This register indicates the raw status of the events in group M.

Offset = 400h + (j * 20h); where j = 0h to Fh.

## Table 14-9157. R5FSS\_VIM\_RAW\_j Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0400h + formula    |

## Figure 14-4536. R5FSS\_VIM\_RAW\_j Register

| 31   | 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 STS   |
|------|-------------------------------------------------------------------------------------|
|      | R/W1S-0h                                                                            |

LEGEND: R/W1S = Read/Write 1 to Set Bit; -n = value after reset

## Table 14-9158. R5FSS\_VIM\_RAW\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                          |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-0  | STS     | R/W1S  | 0h      | This is the raw status of the events in group M. Each bit corresponds to event Q, where Q = M*32+bit (example: bit 0 is event M*32+0, bit 1 is M*32+1, etc). Read 0h = Inactive Read 1h = Active/pending Write 0h = No effect Write 1h = Set to interrupt raw status |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 14.3.5.1.13 R5FSS\_VIM\_STS\_j Register (Offset = 404h + formula) [reset = 0h]

R5FSS\_VIM\_STS\_j is shown in Figure 14-4537 and described in Table 14-9160.

Return to Summary Table.

This register indicates the masked status of the events in group M.

Offset = 404h + (j * 20h); where j = 0h to Fh.

## Table 14-9159. R5FSS\_VIM\_STS\_j Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0404h + formula    |

## Figure 14-4537. R5FSS\_VIM\_STS\_j Register

22

21

20

19

18

17

16

15

MSK

R/W1C-0h

LEGEND: R/W1C = Read/Write 1 to Clear Bit; -n = value after reset

## Table 14-9160. R5FSS\_VIM\_STS\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-0  | MSK     | R/W1C  | 0h      | This is the masked status of the events in group M. Each bit corresponds to event Q, where Q = M*32+bit (example: bit 0 is event M*32+0, bit 1 is M*32+1, etc). Read 0h = Inactive or disabled Read 1h = Active/pending and enabled Write 0h = No effect Write 1h = Clear interrupt raw status |

14

13

12

11

10

9

31

30

29

28

27

26

25

24

23

8

7

6

5

4

3

2

1

0

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.5.1.14 R5FSS\_VIM\_INTR\_EN\_SET\_j Register (Offset = 408h + formula) [reset = 0h]

R5FSS\_VIM\_INTR\_EN\_SET\_j is shown in Figure 14-4538 and described in Table 14-9162.

Return to Summary Table.

This register is used to enable the mask for the events in group M.

Offset = 408h + (j * 20h); where j = 0h to Fh.

## Table 14-9161. R5FSS\_VIM\_INTR\_EN\_SET\_j Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0408h + formula    |

## Figure 14-4538. R5FSS\_VIM\_INTR\_EN\_SET\_j Register

| 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15   |
|------------------------------------------------------|
| MSK                                                  |
| R/W1S-0h                                             |

LEGEND: R/W1S = Read/Write 1 to Set Bit; -n = value after reset

## Table 14-9162. R5FSS\_VIM\_INTR\_EN\_SET\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-0  | MSK     | R/W1S  | 0h      | This field is used to enable the mask of events in group M. Each bit corresponds to event Q, where Q = M*32+bit (example: bit 0 is event M*32+0, bit 1 is M*32+1, etc). Read 0h = Disabled Read 1h = Enabled Write 0h = No effect Write 1h = Set enable |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.5.1.15 R5FSS\_VIM\_INTR\_EN\_CLR\_j Register (Offset = 40Ch + formula) [reset = 0h]

R5FSS\_VIM\_INTR\_EN\_CLR\_j is shown in Figure 14-4539 and described in Table 14-9164.

Return to Summary Table.

This register is used to disable the mask for the events in group M.

Offset = 40Ch + (j * 20h); where j = 0h to Fh.

## Table 14-9163. R5FSS\_VIM\_INTR\_EN\_CLR\_j Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 040Ch + formula    |

## Figure 14-4539. R5FSS\_VIM\_INTR\_EN\_CLR\_j Register

| 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1   |
|---------------------------------------------------------------------------------------|
| MSK                                                                                   |
| R/W1C-0h                                                                              |

LEGEND: R/W1C = Read/Write 1 to Clear Bit; -n = value after reset

## Table 14-9164. R5FSS\_VIM\_INTR\_EN\_CLR\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                              |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-0  | MSK     | R/W1C  | 0h      | This field is used to disable the mask of events in group M. Each bit corresponds to event Q, where Q = M*32+bit (example: bit 0 is event M*32+0, bit 1 is M*32+1, etc). Read 0h = Disabled Read 1h = Enabled Read 0h = No effect Read 1h = Clear enable |

## 14.3.5.1.16 R5FSS\_VIM\_IRQSTS\_j Register (Offset = 410h + formula) [reset = 0h]

R5FSS\_VIM\_IRQSTS\_j is shown in Figure 14-4540 and described in Table 14-9166.

Return to Summary Table.

This register indicates the masked status of the events in Group M that are also mapped as IRQs.

Offset = 410h + (j * 20h); where j = 0h to Fh.

## Table 14-9165. R5FSS\_VIM\_IRQSTS\_j Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0410h + formula    |

## Figure 14-4540. R5FSS\_VIM\_IRQSTS\_j Register

| 31 30    | 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 MSK   |
|----------|-------------------------------------------------------------------------------------|
| R/W1C-0h |                                                                                     |

LEGEND: R/W1C = Read/Write 1 to Clear Bit; -n = value after reset

## Table 14-9166. R5FSS\_VIM\_IRQSTS\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                       |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-0  | MSK     | R/W1C  | 0h      | This is the masked status of the events in group M that are mapped to IRQ. Each bit corresponds to event Q, where Q = M*32+bit (example: bit 0 is event M*32+0, bit 1 is M*32+1, etc). Read 0h = Inactive, disabled, or not an IRQ Read 1h = Active/pending, enabled, and IRQ Write 0h = No effect Write 1h = Clear interrupt raw status (if IRQ) |

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

## 14.3.5.1.17 R5FSS\_VIM\_FIQSTS\_j Register (Offset = 414h + formula) [reset = 0h]

R5FSS\_VIM\_FIQSTS\_j is shown in Figure 14-4541 and described in Table 14-9168.

Return to Summary Table.

This register indicates the masked status of the events in group M that are also mapped as FIQs.

Offset = 414h + (j * 20h); where j = 0h to Fh.

## Table 14-9167. R5FSS\_VIM\_FIQSTS\_j Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0414h + formula    |

## Figure 14-4541. R5FSS\_VIM\_FIQSTS\_j Register

23

22

21

20

19

18

17

16

15

MSK

R/W1C-0h

LEGEND: R/W1C = Read/Write 1 to Clear Bit; -n = value after reset

## Table 14-9168. R5FSS\_VIM\_FIQSTS\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                       |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-0  | MSK     | R/W1C  | 0h      | This is the masked status of the events in group M that are mapped to FIQ. Each bit corresponds to event Q, where Q = M*32+bit (example: bit 0 is event M*32+0, bit 1 is M*32+1, etc). Read 0h = Inactive, disabled, or not an FIQ Read 1h = Active/pending, enabled, and FIQ Write 0h = No effect Write 1h = Clear interrupt raw status (if FIQ) |

14

13

12

11

10

9

31

30

29

28

27

26

25

24

8

7

6

5

4

3

2

1

0

## 14.3.5.1.18 R5FSS\_VIM\_INTMAP\_j Register (Offset = 418h + formula) [reset = 0h]

R5FSS\_VIM\_INTMAP\_j is shown in Figure 14-4542 and described in Table 14-9170.

Return to Summary Table.

This register is used to map interrupts as IRQ or FIQ.

Offset = 418h + (j * 20h); where j = 0h to Fh.

## Table 14-9169. R5FSS\_VIM\_INTMAP\_j Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 0418h + formula    |

## Figure 14-4542. R5FSS\_VIM\_INTMAP\_j Register

| 31   | 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 MSK   |
|------|-------------------------------------------------------------------------------------|
|      | R/W-0h                                                                              |

LEGEND: R/W = Read/Write; -n = value after reset

Table 14-9170. R5FSS\_VIM\_INTMAP\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-0  | MSK     | R/W    | 0h      | This field is used to indicate which interrupt the corresponding event influences (if enabled) for event group M. Each bit corresponds to event Q, where Q = M*32+bit (example: bit 0 is event M*32+0, bit 1 is M*32+1, etc). 0h = IRQ interrupt (default) 1h = FIQ interrupt |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 14.3.5.1.19 R5FSS\_VIM\_INTTYPE\_j Register (Offset = 41Ch + formula) [reset = 0h]

R5FSS\_VIM\_INTTYPE\_j is shown in Figure 14-4543 and described in Table 14-9172.

Return to Summary Table.

This register indicates whether an interrupt is a pulse or level source.

Offset = 41Ch + (j * 20h); where j = 0h to Fh.

## Table 14-9171. R5FSS\_VIM\_INTTYPE\_j Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 041Ch + formula    |

## Figure 14-4543. R5FSS\_VIM\_INTTYPE\_j Register

| 31   | 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 MSK   |
|------|-------------------------------------------------------------------------------------|
|      | R/W-0h                                                                              |

LEGEND: R/W = Read/Write; -n = value after reset

## Table 14-9172. R5FSS\_VIM\_INTTYPE\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-0  | MSK     | R/W    | 0h      | This field is used to indicate whether the source of an interrupt is a level (default) or a pulse for event group M. Each bit corresponds to event Q, where Q = M*32+bit (example: bit 0 is event M*32+0, bit 1 is M*32+1, etc). 0h = Level (default) 1h = Pulse Note: This is only informational so that an ISR may query this register and know whether it has to clear a pulse event or a level event. The value has no effect on how the VIM hardware functions. The input interrupts are agnostic as to whether they are pulse or level. |

## 14.3.5.1.20 R5FSS\_VIM\_PRI\_INT\_j Register (Offset = 1000h + formula) [reset = 0h]

R5FSS\_VIM\_PRI\_INT\_j is shown in Figure 14-4544 and described in Table 14-9174.

Return to Summary Table.

This register is used to set the priority of interrupt Q.

Offset = 1000h + (j * 4h); where j = 0h to FFh.

## Table 14-9173. R5FSS\_VIM\_PRI\_INT\_j Instances

| Instance      | WKUP Physical Address   |
|---------------|-------------------------|
| R5FSS_VIC_CFG | 2FFF 1000h + formula    |

## Figure 14-4544. R5FSS\_VIM\_PRI\_INT\_j Register

| 31 30 29 28 27   | 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 RESERVED VAL   |
|------------------|-------------------------------------------------------------------------------------|
| R-0h             | R/W-Fh                                                                              |

LEGEND: R = Read Only; R/W = Read/Write; -n = value after reset

Table 14-9174. R5FSS\_VIM\_PRI\_INT\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31-4  | RESERVED | R      | 0h      | Reserved. Reads return 0. Writes have no effect.                                                                                                                                                         |
| 3-0   | VAL      | R/W    | Fh      | This is the priority for interrupt Q. If two interrupts have the same priority, then whichever interrupt has the lower number Q wins arbitration. 0h = Highest priority … Fh = Lowest priority (default) |

<!-- image -->

[www.ti.com](https://www.ti.com/)