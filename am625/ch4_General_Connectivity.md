<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.9 General Connectivity

## 4.9.1 General Purpose Input/Output (GPIO)

This section contains the integration details for the GPIO modules on this device. For Further information, see the General Purpose Interface section of the Peripherals chapter

## 4.9.1.1 GPIO Unsupported Features

The following features are not supported on this family of devices:

- The following apply to MCU\_GPIO0:
- -MCU\_GPIO0\_[143:24] are not pinned out.
- -Interrupts [143:24] are not pinned out.
- -Bank Interrupts [8:2] are not pinned out.
- The following apply to GPIO0:
- -GPIO0\_[143:92] are not pinned out.
- -Interrupts [143:92] are not pinned out.
- -Bank Interrupts [8:6] are not pinned out.
- The following apply to GPIO1:
- -GPIO1\_[143:72] are not pinned out.
- -Interrupts [143:72] are not pinned out.
- -Bank Interrupts [8:5] are not pinned out.

## 4.9.1.2 GPIO Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| GPIO0      | ✓      |       |        |
| GPIO1      | ✓      |       |        |
| MCU_GPIO0  |        | ✓     |        |

## Table 4-142. GPIO Module Allocations

## Table 4-143. Integration Attributes for GPIO

| Module Instance   | Power Sleep Controller   | Power Domain    | Module Domain       |   Index | Default   | Controlla ble   | Dependencies   |
|-------------------|--------------------------|-----------------|---------------------|---------|-----------|-----------------|----------------|
| GPIO0             | PSC0                     | GP_Core_CTL     | LPSC_main_alwayso n |       0 | ON        | NO              |                |
| GPIO1             | PSC0                     | GP_Core_CTL     | LPSC_main_alwayso n |       0 | ON        | NO              |                |
| MCU_GPIO0         | WKUP_PSC0                | GP_core_CTL_MCU | LPSC_mcu_alwayso n  |       0 | ON        | NO              |                |

## Table 4-144. Clock Integration for GPIO

| Module Instance   | Module Clock Input   | Source Clock      | Source Control Register                    | Description                    |
|-------------------|----------------------|-------------------|--------------------------------------------|--------------------------------|
| GPIO0             | FICLK                | MAIN_SYSCLK0/4    |                                            | functional and interface clock |
| GPIO1             | FICLK                | MAIN_SYSCLK0/4    |                                            | functional and interface clock |
| MCU_GPIO0         | FICLK                | MCU_SYSCLK0       | MCU_CTRL_MMR_CF G0_MCU_GPIO_CLK SEL[1:0]=0 | functional and interface clock |
| MCU_GPIO0         | FICLK                | LFOSC0 (INSTANCE) | MCU_CTRL_MMR_CF G0_MCU_GPIO_CLK SEL[1:0]=1 | functional and interface clock |
| MCU_GPIO0         | FICLK                | CLK_32K           | MCU_CTRL_MMR_CF G0_MCU_GPIO_CLK SEL[1:0]=2 | functional and interface clock |

## Table 4-144. Clock Integration for GPIO (continued)

| Module Instance   | Module Clock Input   | Source Clock   | Source Control Register                    | Description                    |
|-------------------|----------------------|----------------|--------------------------------------------|--------------------------------|
| MCU_GPIO0         | FICLK                | CLK_12M_RC     | MCU_CTRL_MMR_CF G0_MCU_GPIO_CLK SEL[1:0]=3 | functional and interface clock |

## Table 4-145. Reset Integration for GPIO

| Module Instance   | Source    | Description     |
|-------------------|-----------|-----------------|
| GPIO0             | PSC0      | GPIO0 reset     |
| GPIO1             | PSC0      | GPIO1 reset     |
| MCU_GPIO0         | WKUP_PSC0 | MCU_GPIO0 reset |

## Table 4-146. Hardware Requests for GPIO

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input    | Destination              | Description             | Type   |
|-------------------|---------------------------|--------------------------------|--------------------------|-------------------------|--------|
| GPIO0             | GPIO0_gpio_0              | MAIN_GPIOMUX_INT ROUTER0_in_0  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_1              | MAIN_GPIOMUX_INT ROUTER0_in_1  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_2              | MAIN_GPIOMUX_INT ROUTER0_in_2  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_3              | MAIN_GPIOMUX_INT ROUTER0_in_3  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_4              | MAIN_GPIOMUX_INT ROUTER0_in_4  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_5              | MAIN_GPIOMUX_INT ROUTER0_in_5  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_6              | MAIN_GPIOMUX_INT ROUTER0_in_6  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_7              | MAIN_GPIOMUX_INT ROUTER0_in_7  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_8              | MAIN_GPIOMUX_INT ROUTER0_in_8  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_9              | MAIN_GPIOMUX_INT ROUTER0_in_9  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_10             | MAIN_GPIOMUX_INT ROUTER0_in_10 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_11             | MAIN_GPIOMUX_INT ROUTER0_in_11 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_12             | MAIN_GPIOMUX_INT ROUTER0_in_12 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_13             | MAIN_GPIOMUX_INT ROUTER0_in_13 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_14             | MAIN_GPIOMUX_INT ROUTER0_in_14 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_15             | MAIN_GPIOMUX_INT ROUTER0_in_15 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_16             | MAIN_GPIOMUX_INT ROUTER0_in_16 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_17             | MAIN_GPIOMUX_INT ROUTER0_in_17 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_18             | MAIN_GPIOMUX_INT ROUTER0_in_18 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input    | Destination              | Description             | Type   |
|-------------------|---------------------------|--------------------------------|--------------------------|-------------------------|--------|
| GPIO0             | GPIO0_gpio_19             | MAIN_GPIOMUX_INT ROUTER0_in_19 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_20             | MAIN_GPIOMUX_INT ROUTER0_in_20 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_21             | MAIN_GPIOMUX_INT ROUTER0_in_21 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_22             | MAIN_GPIOMUX_INT ROUTER0_in_22 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_23             | MAIN_GPIOMUX_INT ROUTER0_in_23 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_24             | MAIN_GPIOMUX_INT ROUTER0_in_24 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_25             | MAIN_GPIOMUX_INT ROUTER0_in_25 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_26             | MAIN_GPIOMUX_INT ROUTER0_in_26 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_27             | MAIN_GPIOMUX_INT ROUTER0_in_27 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_28             | MAIN_GPIOMUX_INT ROUTER0_in_28 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_29             | MAIN_GPIOMUX_INT ROUTER0_in_29 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_30             | MAIN_GPIOMUX_INT ROUTER0_in_30 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_31             | MAIN_GPIOMUX_INT ROUTER0_in_31 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_32             | MAIN_GPIOMUX_INT ROUTER0_in_32 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_33             | MAIN_GPIOMUX_INT ROUTER0_in_33 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_34             | MAIN_GPIOMUX_INT ROUTER0_in_34 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_35             | MAIN_GPIOMUX_INT ROUTER0_in_35 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_36             | MAIN_GPIOMUX_INT ROUTER0_in_36 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_37             | MAIN_GPIOMUX_INT ROUTER0_in_37 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_38             | MAIN_GPIOMUX_INT ROUTER0_in_38 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_39             | MAIN_GPIOMUX_INT ROUTER0_in_39 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_40             | MAIN_GPIOMUX_INT ROUTER0_in_40 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_41             | MAIN_GPIOMUX_INT ROUTER0_in_41 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_42             | MAIN_GPIOMUX_INT ROUTER0_in_42 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_43             | MAIN_GPIOMUX_INT ROUTER0_in_43 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_44             | MAIN_GPIOMUX_INT ROUTER0_in_44 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |

## Table 4-146. Hardware Requests for GPIO (continued)

## Table 4-146. Hardware Requests for GPIO (continued)

<!-- image -->

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input    | Destination              | Description             | Type   |
|-------------------|---------------------------|--------------------------------|--------------------------|-------------------------|--------|
| GPIO0             | GPIO0_gpio_45             | MAIN_GPIOMUX_INT ROUTER0_in_45 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_46             | MAIN_GPIOMUX_INT ROUTER0_in_46 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_47             | MAIN_GPIOMUX_INT ROUTER0_in_47 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_48             | MAIN_GPIOMUX_INT ROUTER0_in_48 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_49             | MAIN_GPIOMUX_INT ROUTER0_in_49 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_50             | MAIN_GPIOMUX_INT ROUTER0_in_50 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_51             | MAIN_GPIOMUX_INT ROUTER0_in_51 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_52             | MAIN_GPIOMUX_INT ROUTER0_in_52 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_53             | MAIN_GPIOMUX_INT ROUTER0_in_53 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_54             | MAIN_GPIOMUX_INT ROUTER0_in_54 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_55             | MAIN_GPIOMUX_INT ROUTER0_in_55 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_56             | MAIN_GPIOMUX_INT ROUTER0_in_56 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_57             | MAIN_GPIOMUX_INT ROUTER0_in_57 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_58             | MAIN_GPIOMUX_INT ROUTER0_in_58 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_59             | MAIN_GPIOMUX_INT ROUTER0_in_59 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_60             | MAIN_GPIOMUX_INT ROUTER0_in_60 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_61             | MAIN_GPIOMUX_INT ROUTER0_in_61 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_62             | MAIN_GPIOMUX_INT ROUTER0_in_62 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_63             | MAIN_GPIOMUX_INT ROUTER0_in_63 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_64             | MAIN_GPIOMUX_INT ROUTER0_in_64 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_65             | MAIN_GPIOMUX_INT ROUTER0_in_65 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_66             | MAIN_GPIOMUX_INT ROUTER0_in_66 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_67             | MAIN_GPIOMUX_INT ROUTER0_in_67 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_68             | MAIN_GPIOMUX_INT ROUTER0_in_68 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_69             | MAIN_GPIOMUX_INT ROUTER0_in_69 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_70             | MAIN_GPIOMUX_INT ROUTER0_in_70 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input     | Destination              | Description             | Type   |
|-------------------|---------------------------|---------------------------------|--------------------------|-------------------------|--------|
| GPIO0             | GPIO0_gpio_71             | MAIN_GPIOMUX_INT ROUTER0_in_71  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_72             | MAIN_GPIOMUX_INT ROUTER0_in_72  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_73             | MAIN_GPIOMUX_INT ROUTER0_in_73  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_74             | MAIN_GPIOMUX_INT ROUTER0_in_74  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_75             | MAIN_GPIOMUX_INT ROUTER0_in_75  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_76             | MAIN_GPIOMUX_INT ROUTER0_in_76  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_77             | MAIN_GPIOMUX_INT ROUTER0_in_77  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_78             | MAIN_GPIOMUX_INT ROUTER0_in_78  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_79             | MAIN_GPIOMUX_INT ROUTER0_in_79  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_80             | MAIN_GPIOMUX_INT ROUTER0_in_80  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_81             | MAIN_GPIOMUX_INT ROUTER0_in_81  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_82             | MAIN_GPIOMUX_INT ROUTER0_in_82  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_83             | MAIN_GPIOMUX_INT ROUTER0_in_83  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_84             | MAIN_GPIOMUX_INT ROUTER0_in_84  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_85             | MAIN_GPIOMUX_INT ROUTER0_in_85  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_86             | MAIN_GPIOMUX_INT ROUTER0_in_86  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_87             | MAIN_GPIOMUX_INT ROUTER0_in_87  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_88             | MAIN_GPIOMUX_INT ROUTER0_in_88  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_89             | MAIN_GPIOMUX_INT ROUTER0_in_89  | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_90             | MAIN_GPIOMUX_INT ROUTER0_in_176 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_91             | MAIN_GPIOMUX_INT ROUTER0_in_177 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_bank_0         | MAIN_GPIOMUX_INT ROUTER0_in_190 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_bank_0         | WKUP_R5FSS0_COR E0_intr_56      | WKUP_R5FSS0_COR E0       | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_bank_1         | MAIN_GPIOMUX_INT ROUTER0_in_191 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_bank_1         | WKUP_R5FSS0_COR E0_intr_57      | WKUP_R5FSS0_COR E0       | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_bank_2         | MAIN_GPIOMUX_INT ROUTER0_in_192 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |

## Table 4-146. Hardware Requests for GPIO (continued)

## Table 4-146. Hardware Requests for GPIO (continued)

<!-- image -->

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input     | Destination              | Description             | Type   |
|-------------------|---------------------------|---------------------------------|--------------------------|-------------------------|--------|
| GPIO0             | GPIO0_gpio_bank_3         | MAIN_GPIOMUX_INT ROUTER0_in_193 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_bank_4         | MAIN_GPIOMUX_INT ROUTER0_in_194 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO0             | GPIO0_gpio_bank_5         | MAIN_GPIOMUX_INT ROUTER0_in_195 | MAIN_GPIOMUX_INT ROUTER0 | GPIO0 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_0              | MAIN_GPIOMUX_INT ROUTER0_in_90  | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_1              | MAIN_GPIOMUX_INT ROUTER0_in_91  | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_2              | MAIN_GPIOMUX_INT ROUTER0_in_92  | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_3              | MAIN_GPIOMUX_INT ROUTER0_in_93  | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_4              | MAIN_GPIOMUX_INT ROUTER0_in_94  | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_5              | MAIN_GPIOMUX_INT ROUTER0_in_95  | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_6              | MAIN_GPIOMUX_INT ROUTER0_in_96  | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_7              | MAIN_GPIOMUX_INT ROUTER0_in_97  | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_8              | MAIN_GPIOMUX_INT ROUTER0_in_98  | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_9              | MAIN_GPIOMUX_INT ROUTER0_in_99  | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_10             | MAIN_GPIOMUX_INT ROUTER0_in_100 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_11             | MAIN_GPIOMUX_INT ROUTER0_in_101 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_12             | MAIN_GPIOMUX_INT ROUTER0_in_102 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_13             | MAIN_GPIOMUX_INT ROUTER0_in_103 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_14             | MAIN_GPIOMUX_INT ROUTER0_in_104 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_15             | MAIN_GPIOMUX_INT ROUTER0_in_105 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_16             | MAIN_GPIOMUX_INT ROUTER0_in_106 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_17             | MAIN_GPIOMUX_INT ROUTER0_in_107 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_18             | MAIN_GPIOMUX_INT ROUTER0_in_108 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_19             | MAIN_GPIOMUX_INT ROUTER0_in_109 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_20             | MAIN_GPIOMUX_INT ROUTER0_in_110 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_21             | MAIN_GPIOMUX_INT ROUTER0_in_111 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_22             | MAIN_GPIOMUX_INT ROUTER0_in_112 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input     | Destination              | Description             | Type   |
|-------------------|---------------------------|---------------------------------|--------------------------|-------------------------|--------|
| GPIO1             | GPIO1_gpio_23             | MAIN_GPIOMUX_INT ROUTER0_in_113 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_24             | MAIN_GPIOMUX_INT ROUTER0_in_114 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_25             | MAIN_GPIOMUX_INT ROUTER0_in_115 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_26             | MAIN_GPIOMUX_INT ROUTER0_in_116 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_27             | MAIN_GPIOMUX_INT ROUTER0_in_117 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_28             | MAIN_GPIOMUX_INT ROUTER0_in_118 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_29             | MAIN_GPIOMUX_INT ROUTER0_in_119 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_30             | MAIN_GPIOMUX_INT ROUTER0_in_120 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_31             | MAIN_GPIOMUX_INT ROUTER0_in_121 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_32             | MAIN_GPIOMUX_INT ROUTER0_in_122 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_33             | MAIN_GPIOMUX_INT ROUTER0_in_123 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_34             | MAIN_GPIOMUX_INT ROUTER0_in_124 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_35             | MAIN_GPIOMUX_INT ROUTER0_in_125 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_36             | MAIN_GPIOMUX_INT ROUTER0_in_126 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_37             | MAIN_GPIOMUX_INT ROUTER0_in_127 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_38             | MAIN_GPIOMUX_INT ROUTER0_in_128 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_39             | MAIN_GPIOMUX_INT ROUTER0_in_129 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_40             | MAIN_GPIOMUX_INT ROUTER0_in_130 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_41             | MAIN_GPIOMUX_INT ROUTER0_in_131 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_42             | MAIN_GPIOMUX_INT ROUTER0_in_132 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_43             | MAIN_GPIOMUX_INT ROUTER0_in_133 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_44             | MAIN_GPIOMUX_INT ROUTER0_in_134 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_45             | MAIN_GPIOMUX_INT ROUTER0_in_135 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_46             | MAIN_GPIOMUX_INT ROUTER0_in_136 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_47             | MAIN_GPIOMUX_INT ROUTER0_in_137 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_48             | MAIN_GPIOMUX_INT ROUTER0_in_138 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |

## Table 4-146. Hardware Requests for GPIO (continued)

## Table 4-146. Hardware Requests for GPIO (continued)

<!-- image -->

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input     | Destination              | Description             | Type   |
|-------------------|---------------------------|---------------------------------|--------------------------|-------------------------|--------|
| GPIO1             | GPIO1_gpio_49             | MAIN_GPIOMUX_INT ROUTER0_in_139 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_50             | MAIN_GPIOMUX_INT ROUTER0_in_140 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_51             | MAIN_GPIOMUX_INT ROUTER0_in_141 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_52             | MAIN_GPIOMUX_INT ROUTER0_in_142 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_53             | MAIN_GPIOMUX_INT ROUTER0_in_143 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_54             | MAIN_GPIOMUX_INT ROUTER0_in_144 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_55             | MAIN_GPIOMUX_INT ROUTER0_in_145 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_56             | MAIN_GPIOMUX_INT ROUTER0_in_146 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_57             | MAIN_GPIOMUX_INT ROUTER0_in_147 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_58             | MAIN_GPIOMUX_INT ROUTER0_in_148 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_59             | MAIN_GPIOMUX_INT ROUTER0_in_149 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_60             | MAIN_GPIOMUX_INT ROUTER0_in_150 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_61             | MAIN_GPIOMUX_INT ROUTER0_in_151 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_62             | MAIN_GPIOMUX_INT ROUTER0_in_152 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_63             | MAIN_GPIOMUX_INT ROUTER0_in_153 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_64             | MAIN_GPIOMUX_INT ROUTER0_in_154 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_65             | MAIN_GPIOMUX_INT ROUTER0_in_155 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_66             | MAIN_GPIOMUX_INT ROUTER0_in_156 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_67             | MAIN_GPIOMUX_INT ROUTER0_in_157 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_68             | MAIN_GPIOMUX_INT ROUTER0_in_158 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_69             | MAIN_GPIOMUX_INT ROUTER0_in_159 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_70             | MAIN_GPIOMUX_INT ROUTER0_in_160 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_71             | MAIN_GPIOMUX_INT ROUTER0_in_161 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_bank_0         | MAIN_GPIOMUX_INT ROUTER0_in_180 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_bank_1         | MAIN_GPIOMUX_INT ROUTER0_in_181 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |
| GPIO1             | GPIO1_gpio_bank_2         | MAIN_GPIOMUX_INT ROUTER0_in_182 | MAIN_GPIOMUX_INT ROUTER0 | GPIO1 interrupt request | pulse  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input         | Destination                  | Description                 | Type   |
|-------------------|---------------------------|-------------------------------------|------------------------------|-----------------------------|--------|
| GPIO1             | GPIO1_gpio_bank_3         | MAIN_GPIOMUX_INT ROUTER0_in_183     | MAIN_GPIOMUX_INT ROUTER0     | GPIO1 interrupt request     | pulse  |
| GPIO1             | GPIO1_gpio_bank_4         | MAIN_GPIOMUX_INT ROUTER0_in_184     | MAIN_GPIOMUX_INT ROUTER0     | GPIO1 interrupt request     | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_0          | WKUP_MCU_GPIOM UX_INTROUTER0_in _0  | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_1          | WKUP_MCU_GPIOM UX_INTROUTER0_in _1  | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_2          | WKUP_MCU_GPIOM UX_INTROUTER0_in _2  | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_3          | WKUP_MCU_GPIOM UX_INTROUTER0_in _3  | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_4          | WKUP_MCU_GPIOM UX_INTROUTER0_in _4  | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_5          | WKUP_MCU_GPIOM UX_INTROUTER0_in _5  | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_6          | WKUP_MCU_GPIOM UX_INTROUTER0_in _6  | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_7          | WKUP_MCU_GPIOM UX_INTROUTER0_in _7  | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_8          | WKUP_MCU_GPIOM UX_INTROUTER0_in _8  | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_9          | WKUP_MCU_GPIOM UX_INTROUTER0_in _9  | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_10         | WKUP_MCU_GPIOM UX_INTROUTER0_in _10 | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_11         | WKUP_MCU_GPIOM UX_INTROUTER0_in _11 | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_12         | WKUP_MCU_GPIOM UX_INTROUTER0_in _12 | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_13         | WKUP_MCU_GPIOM UX_INTROUTER0_in _13 | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_14         | WKUP_MCU_GPIOM UX_INTROUTER0_in _14 | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_15         | WKUP_MCU_GPIOM UX_INTROUTER0_in _15 | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_16         | WKUP_MCU_GPIOM UX_INTROUTER0_in _16 | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |

## Table 4-146. Hardware Requests for GPIO (continued)

## Table 4-146. Hardware Requests for GPIO (continued)

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input                                     | Destination                  | Description                 | Type   |
|-------------------|---------------------------|-----------------------------------------------------------------|------------------------------|-----------------------------|--------|
| MCU_GPIO0         | MCU_GPIO0_gpio_17         | WKUP_MCU_GPIOM UX_INTROUTER0_in _17                             | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_18         | WKUP_MCU_GPIOM UX_INTROUTER0_in _18                             | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_19         | WKUP_MCU_GPIOM UX_INTROUTER0_in _19                             | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_20         | WKUP_MCU_GPIOM UX_INTROUTER0_in _20                             | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_21         | WKUP_MCU_GPIOM UX_INTROUTER0_in _21                             | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_22         | WKUP_MCU_GPIOM UX_INTROUTER0_in _22                             | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_23         | WKUP_MCU_GPIOM UX_INTROUTER0_in _23                             | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_ba nk_0    | WKUP_MCU_GPIOM UX_INTROUTER0_in _30                             | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_ba nk_1    | WKUP_MCU_GPIOM UX_INTROUTER0_in _31                             | WKUP_MCU_GPIOM UX_INTROUTER0 | MCU_GPIO0 interrupt request | pulse  |
| MCU_GPIO0         | MCU_GPIO0_gpio_lvl _0     | WKUP_R5FSS0_COR E0_intr_18                                      | WKUP_R5FSS0_COR E0           | MCU_GPIO0 interrupt request | level  |
| MCU_GPIO0         | MCU_GPIO0_gpio_lvl _0     | WKUP_DEEPSLEEP_ SOURCES0_Isam62_ dm_wakeup_deepslee p_sources_2 | WKUP_DEEPSLEEP_ SOURCES0     | MCU_GPIO0 interrupt request | level  |

## 4.9.1.3 GPIO Pin Mapping

| Signal       | Bank   | Register (1)   |   Register Bit |
|--------------|--------|----------------|----------------|
| MCU_GPIO0_0  | Bank 0 | MCU_GPIO0_*_01 |              0 |
| MCU_GPIO0_1  | Bank 0 | MCU_GPIO0_*_01 |              1 |
| MCU_GPIO0_2  | Bank 0 | MCU_GPIO0_*_01 |              2 |
| MCU_GPIO0_3  | Bank 0 | MCU_GPIO0_*_01 |              3 |
| MCU_GPIO0_4  | Bank 0 | MCU_GPIO0_*_01 |              4 |
| MCU_GPIO0_5  | Bank 0 | MCU_GPIO0_*_01 |              5 |
| MCU_GPIO0_6  | Bank 0 | MCU_GPIO0_*_01 |              6 |
| MCU_GPIO0_7  | Bank 0 | MCU_GPIO0_*_01 |              7 |
| MCU_GPIO0_8  | Bank 0 | MCU_GPIO0_*_01 |              8 |
| MCU_GPIO0_9  | Bank 0 | MCU_GPIO0_*_01 |              9 |
| MCU_GPIO0_10 | Bank 0 | MCU_GPIO0_*_01 |             10 |
| MCU_GPIO0_11 | Bank 0 | MCU_GPIO0_*_01 |             11 |
| MCU_GPIO0_12 | Bank 0 | MCU_GPIO0_*_01 |             12 |
| MCU_GPIO0_13 | Bank 0 | MCU_GPIO0_*_01 |             13 |

## Table 4-147. MCU.GPIO.0 GPIO Register/Pin Mapping

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-147. MCU.GPIO.0 GPIO Register/Pin Mapping (continued)

| Signal       | Bank   | Register (1)   |   Register Bit |
|--------------|--------|----------------|----------------|
| MCU_GPIO0_14 | Bank 0 | MCU_GPIO0_*_01 |             14 |
| MCU_GPIO0_15 | Bank 0 | MCU_GPIO0_*_01 |             15 |
| MCU_GPIO0_16 | Bank 1 | MCU_GPIO0_*_01 |             16 |
| MCU_GPIO0_17 | Bank 1 | MCU_GPIO0_*_01 |             17 |
| MCU_GPIO0_18 | Bank 1 | MCU_GPIO0_*_01 |             18 |
| MCU_GPIO0_19 | Bank 1 | MCU_GPIO0_*_01 |             19 |
| MCU_GPIO0_20 | Bank 1 | MCU_GPIO0_*_01 |             20 |
| MCU_GPIO0_21 | Bank 1 | MCU_GPIO0_*_01 |             21 |
| MCU_GPIO0_22 | Bank 1 | MCU_GPIO0_*_01 |             22 |
| MCU_GPIO0_23 | Bank 1 | MCU_GPIO0_*_01 |             23 |

- (1) * Represents: DIR, OUT\_DATA, SET\_DATA, CLR\_DATA, IN\_DATA, SET\_RIS\_TRIG, CLR\_RIS\_TRIG, SET\_FAL\_TRIG, CLR\_FAL\_TRIG, and INSTAT

## Table 4-148. MAIN.GPIO.0 GPIO Register/Pin Mapping

| Signal   | Bank   | Register (1)   |   Register Bit |
|----------|--------|----------------|----------------|
| GPIO0_0  | Bank 0 | GPIO0_*_01     |              0 |
| GPIO0_1  | Bank 0 | GPIO0_*_01     |              1 |
| GPIO0_2  | Bank 0 | GPIO0_*_01     |              2 |
| GPIO0_3  | Bank 0 | GPIO0_*_01     |              3 |
| GPIO0_4  | Bank 0 | GPIO0_*_01     |              4 |
| GPIO0_5  | Bank 0 | GPIO0_*_01     |              5 |
| GPIO0_6  | Bank 0 | GPIO0_*_01     |              6 |
| GPIO0_7  | Bank 0 | GPIO0_*_01     |              7 |
| GPIO0_8  | Bank 0 | GPIO0_*_01     |              8 |
| GPIO0_9  | Bank 0 | GPIO0_*_01     |              9 |
| GPIO0_10 | Bank 0 | GPIO0_*_01     |             10 |
| GPIO0_11 | Bank 0 | GPIO0_*_01     |             11 |
| GPIO0_12 | Bank 0 | GPIO0_*_01     |             12 |
| GPIO0_13 | Bank 0 | GPIO0_*_01     |             13 |
| GPIO0_14 | Bank 0 | GPIO0_*_01     |             14 |
| GPIO0_15 | Bank 0 | GPIO0_*_01     |             15 |
| GPIO0_16 | Bank 1 | GPIO0_*_01     |             16 |
| GPIO0_17 | Bank 1 | GPIO0_*_01     |             17 |
| GPIO0_18 | Bank 1 | GPIO0_*_01     |             18 |
| GPIO0_19 | Bank 1 | GPIO0_*_01     |             19 |
| GPIO0_20 | Bank 1 | GPIO0_*_01     |             20 |
| GPIO0_21 | Bank 1 | GPIO0_*_01     |             21 |
| GPIO0_22 | Bank 1 | GPIO0_*_01     |             22 |
| GPIO0_23 | Bank 1 | GPIO0_*_01     |             23 |
| GPIO0_24 | Bank 1 | GPIO0_*_01     |             24 |
| GPIO0_25 | Bank 1 | GPIO0_*_01     |             25 |
| GPIO0_26 | Bank 1 | GPIO0_*_01     |             26 |
| GPIO0_27 | Bank 1 | GPIO0_*_01     |             27 |
| GPIO0_28 | Bank 1 | GPIO0_*_01     |             28 |
| GPIO0_29 | Bank 1 | GPIO0_*_01     |             29 |
| GPIO0_30 | Bank 1 | GPIO0_*_01     |             30 |

<!-- image -->

## Table 4-148. MAIN.GPIO.0 GPIO Register/Pin Mapping (continued)

| Signal            | Bank          | Register (1)          | Register Bit   |
|-------------------|---------------|-----------------------|----------------|
| GPIO0_31          | Bank 1        | GPIO0_*_01            | 31             |
| GPIO0_32          | Bank 2        | GPIO0_*_23            | 0              |
| GPIO0_33          | Bank 2        | GPIO0_*_23            | 1              |
| GPIO0_34          | Bank 2        | GPIO0_*_23            | 2              |
| GPIO0_35          | Bank 2        | GPIO0_*_23            | 3              |
| GPIO0_36          | Bank 2        | GPIO0_*_23            | 4              |
| GPIO0_37          | Bank 2        | GPIO0_*_23            | 5              |
| GPIO0_38          | Bank 2        | GPIO0_*_23            | 6              |
| GPIO0_39          | Bank 2        | GPIO0_*_23            | 7              |
| GPIO0_40          | Bank 2        | GPIO0_*_23            | 8              |
| GPIO0_41          | Bank 2        | GPIO0_*_23            | 9              |
| GPIO0_42          | Bank 2        | GPIO0_*_23            | 10             |
| GPIO0_43          | Bank 2        | GPIO0_*_23            | 11             |
| GPIO0_44          | Bank 2        | GPIO0_*_23            | 12             |
| GPIO0_45          | Bank 2        | GPIO0_*_23            | 13             |
| GPIO0_46          | Bank 2        | GPIO0_*_23            | 14             |
| GPIO0_47          | Bank 2        | GPIO0_*_23            | 15             |
| GPIO0_48          | Bank 3        | GPIO0_*_23            | 16             |
| GPIO0_49          | Bank 3        | GPIO0_*_23            | 17             |
| GPIO0_50          | Bank 3        | GPIO0_*_23            | 18             |
| GPIO0_51          | Bank 3        | GPIO0_*_23            | 19             |
| GPIO0_52 GPIO0_53 | Bank 3 Bank 3 | GPIO0_*_23 GPIO0_*_23 | 20 21          |
| GPIO0_54          | Bank 3        | GPIO0_*_23            | 22             |
| GPIO0_55          | Bank 3        | GPIO0_*_23            | 23             |
| GPIO0_56          | Bank 3        | GPIO0_*_23            | 24             |
| GPIO0_57          | Bank 3        | GPIO0_*_23            | 25             |
| GPIO0_58          | Bank 3        | GPIO0_*_23            | 26             |
| GPIO0_59          | Bank 3        | GPIO0_*_23            | 27             |
| GPIO0_60          | Bank 3        | GPIO0_*_23            | 28             |
| GPIO0_61          | Bank 3        | GPIO0_*_23            | 29             |
| GPIO0_62          | Bank 3        | GPIO0_*_23            | 30             |
| GPIO0_63          | Bank 3        | GPIO0_*_23            | 31             |
| GPIO0_64          | Bank 4        | GPIO0_*_45            | 0              |
| GPIO0_65          | Bank 4        | GPIO0_*_45            | 1              |
| GPIO0_66          | Bank 4        | GPIO0_*_45            | 2              |
| GPIO0_67          | Bank 4        | GPIO0_*_45            | 3              |
| GPIO0_68          | Bank 4        | GPIO0_*_45            | 4              |
| GPIO0_69          | Bank 4        | GPIO0_*_45            | 5              |
| GPIO0_70          | Bank 4        | GPIO0_*_45            | 6              |
| GPIO0_71          | Bank 4        | GPIO0_*_45            | 7              |
| GPIO0_72          | Bank 4        | GPIO0_*_45            | 8              |
| GPIO0_73          | Bank 4        | GPIO0_*_45            | 9              |
| GPIO0_74          | Bank 4        | GPIO0_*_45            | 10             |
| GPIO0_75          | Bank 4        | GPIO0_*_45            | 11             |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-148. MAIN.GPIO.0 GPIO Register/Pin Mapping (continued)

| Signal   | Bank   | Register (1)   |   Register Bit |
|----------|--------|----------------|----------------|
| GPIO0_76 | Bank 4 | GPIO0_*_45     |             12 |
| GPIO0_77 | Bank 4 | GPIO0_*_45     |             13 |
| GPIO0_78 | Bank 4 | GPIO0_*_45     |             14 |
| GPIO0_79 | Bank 4 | GPIO0_*_45     |             15 |
| GPIO0_80 | Bank 5 | GPIO0_*_45     |             16 |
| GPIO0_81 | Bank 5 | GPIO0_*_45     |             17 |
| GPIO0_82 | Bank 5 | GPIO0_*_45     |             18 |
| GPIO0_83 | Bank 5 | GPIO0_*_45     |             19 |
| GPIO0_84 | Bank 5 | GPIO0_*_45     |             20 |
| GPIO0_85 | Bank 5 | GPIO0_*_45     |             21 |
| GPIO0_86 | Bank 5 | GPIO0_*_45     |             22 |
| GPIO0_87 | Bank 5 | GPIO0_*_45     |             23 |
| GPIO0_88 | Bank 5 | GPIO0_*_45     |             24 |
| GPIO0_89 | Bank 5 | GPIO0_*_45     |             25 |
| GPIO0_90 | Bank 5 | GPIO0_*_45     |             26 |
| GPIO0_91 | Bank 5 | GPIO0_*_45     |             27 |

## Table 4-149. MAIN.GPIO.1 GPIO Register/Pin Mapping

| Signal   | Bank   | Register (1)   |   Register Bit |
|----------|--------|----------------|----------------|
| GPIO1_0  | Bank 0 | GPIO1_*_01     |              0 |
| GPIO1_1  | Bank 0 | GPIO1_*_01     |              1 |
| GPIO1_2  | Bank 0 | GPIO1_*_01     |              2 |
| GPIO1_3  | Bank 0 | GPIO1_*_01     |              3 |
| GPIO1_4  | Bank 0 | GPIO1_*_01     |              4 |
| GPIO1_5  | Bank 0 | GPIO1_*_01     |              5 |
| GPIO1_6  | Bank 0 | GPIO1_*_01     |              6 |
| GPIO1_7  | Bank 0 | GPIO1_*_01     |              7 |
| GPIO1_8  | Bank 0 | GPIO1_*_01     |              8 |
| GPIO1_9  | Bank 0 | GPIO1_*_01     |              9 |
| GPIO1_10 | Bank 0 | GPIO1_*_01     |             10 |
| GPIO1_11 | Bank 0 | GPIO1_*_01     |             11 |
| GPIO1_12 | Bank 0 | GPIO1_*_01     |             12 |
| GPIO1_13 | Bank 0 | GPIO1_*_01     |             13 |
| GPIO1_14 | Bank 0 | GPIO1_*_01     |             14 |
| GPIO1_15 | Bank 0 | GPIO1_*_01     |             15 |
| GPIO1_16 | Bank 1 | GPIO1_*_01     |             16 |
| GPIO1_17 | Bank 1 | GPIO1_*_01     |             17 |
| GPIO1_18 | Bank 1 | GPIO1_*_01     |             18 |
| GPIO1_19 | Bank 1 | GPIO1_*_01     |             19 |
| GPIO1_20 | Bank 1 | GPIO1_*_01     |             20 |
| GPIO1_21 | Bank 1 | GPIO1_*_01     |             21 |
| GPIO1_22 | Bank 1 | GPIO1_*_01     |             22 |
| GPIO1_23 | Bank 1 | GPIO1_*_01     |             23 |
| GPIO1_24 | Bank 1 | GPIO1_*_01     |             24 |

<!-- image -->

## Table 4-149. MAIN.GPIO.1 GPIO Register/Pin Mapping (continued)

| Signal   | Bank   | Register (1)   |   Register Bit |
|----------|--------|----------------|----------------|
| GPIO1_25 | Bank 1 | GPIO1_*_01     |             25 |
| GPIO1_26 | Bank 1 | GPIO1_*_01     |             26 |
| GPIO1_27 | Bank 1 | GPIO1_*_01     |             27 |
| GPIO1_28 | Bank 1 | GPIO1_*_01     |             28 |
| GPIO1_29 | Bank 1 | GPIO1_*_01     |             29 |
| GPIO1_30 | Bank 1 | GPIO1_*_01     |             30 |
| GPIO1_31 | Bank 1 | GPIO1_*_01     |             31 |
| GPIO1_32 | Bank 2 | GPIO1_*_23     |              0 |
| GPIO1_33 | Bank 2 | GPIO1_*_23     |              1 |
| GPIO1_34 | Bank 2 | GPIO1_*_23     |              2 |
| GPIO1_35 | Bank 2 | GPIO1_*_23     |              3 |
| GPIO1_36 | Bank 2 | GPIO1_*_23     |              4 |
| GPIO1_37 | Bank 2 | GPIO1_*_23     |              5 |
| GPIO1_38 | Bank 2 | GPIO1_*_23     |              6 |
| GPIO1_39 | Bank 2 | GPIO1_*_23     |              7 |
| GPIO1_40 | Bank 2 | GPIO1_*_23     |              8 |
| GPIO1_41 | Bank 2 | GPIO1_*_23     |              9 |
| GPIO1_42 | Bank 2 | GPIO1_*_23     |             10 |
| GPIO1_43 | Bank 2 | GPIO1_*_23     |             11 |
| GPIO1_44 | Bank 2 | GPIO1_*_23     |             12 |
| GPIO1_45 | Bank 2 | GPIO1_*_23     |             13 |
| GPIO1_46 | Bank 2 | GPIO1_*_23     |             14 |
| GPIO1_47 | Bank 2 | GPIO1_*_23     |             15 |
| GPIO1_48 | Bank 3 | GPIO1_*_23     |             16 |
| GPIO1_49 | Bank 3 | GPIO1_*_23     |             17 |
| GPIO1_50 | Bank 3 | GPIO1_*_23     |             18 |
| GPIO1_51 | Bank 3 | GPIO1_*_23     |             19 |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.9.2 Inter-Integrated Circiuit (I2C)

This section contains the integration details for the I2C module on this device. For Further information, see the Inter-Integrated Circiuit (I2C) section of the Peripherals chapter

## 4.9.2.1 I2C Unsupported Features

The following features are not supported on this family of devices:

- Serial Camera Control Bus (SCCB) Protocol
- DMA Mode
- Full I 2 C electrical compliance for I2C modules using device pins with LVCMOS voltage buffers (Refer to chapter 4 of the device-specific Datasheet for details related to device Terminal Configuration and Functions )
- High-speed (3.4-Mbps) operation for I2C modules using device pins with LVCMOS voltage buffers (Refer to chapter 4 of the device-specific Datasheet for details related to device Terminal Configuration and Functions )
- Debug suspend mode
- Asynchronous wakeup (via IO Daisy Chain) not supported by Main domain instances.

## 4.9.2.2 I2C Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| I2C0       | ✓      |       |        |
| I2C1       | ✓      |       |        |
| I2C2       | ✓      |       |        |
| I2C3       | ✓      |       |        |
| MCU_I2C0   |        | ✓     |        |
| WKUP_I2C0  |        |       | ✓      |

## Table 4-150. I2C Module Allocations

Table 4-151. Integration Attributes for I2C

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain       |   Index | Default   | Controlla ble   | Dependencies            |
|-------------------|--------------------------|----------------|---------------------|---------|-----------|-----------------|-------------------------|
| I2C0              | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| I2C1              | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| I2C2              | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| I2C3              | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| MCU_I2C0          | WKUP_PSC0                | PD_M4F         | LPSC_MCU_commo n    |       9 | ON        | YES             | LPSC_DM2safe_ISO        |
| WKUP_I2C0         | PSC0                     | GP_Core_CTL    | LPSC_main_alwayso n |       0 | ON        | NO              |                         |

## Table 4-152. Clock Integration for I2C

| Module Instance   | Module Clock Input   | Source Clock               | Source Control Register   | Description      |
|-------------------|----------------------|----------------------------|---------------------------|------------------|
| I2C0              | ICLK                 | MAIN_SYSCLK0/4             |                           | interface clock  |
| I2C0              | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT/2 |                           | functional clock |
| I2C1              | ICLK                 | MAIN_SYSCLK0/4             |                           | interface clock  |
| I2C1              | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT/2 |                           | functional clock |
| I2C2              | ICLK                 | MAIN_SYSCLK0/4             |                           | interface clock  |
| I2C2              | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT/2 |                           | functional clock |

## Table 4-152. Clock Integration for I2C (continued)

| Module Instance   | Module Clock Input   | Source Clock               | Source Control Register   | Description      |
|-------------------|----------------------|----------------------------|---------------------------|------------------|
| I2C3              | ICLK                 | MAIN_SYSCLK0/4             |                           | interface clock  |
| I2C3              | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT/2 |                           | functional clock |
| MCU_I2C0          | ICLK                 | MCU_SYSCLK0/4              |                           | interface clock  |
| MCU_I2C0          | FCLK                 | MCU_PLL0_HSDIV1_ CLKOUT    |                           | functional clock |
| WKUP_I2C0         | ICLK                 | DM_CLK/4                   |                           | interface clock  |
| WKUP_I2C0         | FCLK                 | MCU_PLL0_HSDIV1_ CLKOUT    |                           | functional clock |

## Table 4-153. Reset Integration for I2C

| Module Instance   | Source    | Description     |
|-------------------|-----------|-----------------|
| I2C0              | PSC0      | I2C0 reset      |
| I2C1              | PSC0      | I2C1 reset      |
| I2C2              | PSC0      | I2C2 reset      |
| I2C3              | PSC0      | I2C3 reset      |
| MCU_I2C0          | WKUP_PSC0 | MCU_I2C0 reset  |
| WKUP_I2C0         | PSC0      | WKUP_I2C0 reset |

## Table 4-154. Hardware Requests for I2C

| Module Instance   | Module Interrupt Signal     | Destination Interrupt Input                                     | Destination              | Description                 | Type   |
|-------------------|-----------------------------|-----------------------------------------------------------------|--------------------------|-----------------------------|--------|
| I2C0              | I2C0_pointrpend_0           | GICSS0_spi_193                                                  | GICSS0                   | I2C0 interrupt request      | level  |
| I2C0              | I2C0_pointrpend_0           | ICSSM0_pr1_slv_intr_ 9                                          | ICSSM0                   | I2C0 interrupt request      | level  |
| I2C0              | I2C0_pointrpend_0           | WKUP_R5FSS0_COR E0_intr_193                                     | WKUP_R5FSS0_COR E0       | I2C0 interrupt request      | level  |
| I2C1              | I2C1_pointrpend_0           | GICSS0_spi_194                                                  | GICSS0                   | I2C1 interrupt request      | level  |
| I2C1              | I2C1_pointrpend_0           | WKUP_R5FSS0_COR E0_intr_194                                     | WKUP_R5FSS0_COR E0       | I2C1 interrupt request      | level  |
| I2C2              | I2C2_pointrpend_0           | GICSS0_spi_195                                                  | GICSS0                   | I2C2 interrupt request      | level  |
| I2C2              | I2C2_pointrpend_0           | WKUP_R5FSS0_COR E0_intr_195                                     | WKUP_R5FSS0_COR E0       | I2C2 interrupt request      | level  |
| I2C3              | I2C3_pointrpend_0           | GICSS0_spi_196                                                  | GICSS0                   | I2C3 interrupt request      | level  |
| I2C3              | I2C3_pointrpend_0           | WKUP_R5FSS0_COR E0_intr_196                                     | WKUP_R5FSS0_COR E0       | I2C3 interrupt request      | level  |
| MCU_I2C0          | MCU_I2C0_pointrpen d_0      | MCU_M4FSS0_CORE 0_nvic_17                                       | MCU_M4FSS0_CORE 0        | MCU_I2C0 interrupt request  | level  |
| MCU_I2C0          | MCU_I2C0_pointrpen d_0      | GICSS0_spi_139                                                  | GICSS0                   | MCU_I2C0 interrupt request  | level  |
| MCU_I2C0          | MCU_I2C0_pointrpen d_0      | WKUP_R5FSS0_COR E0_intr_197                                     | WKUP_R5FSS0_COR E0       | MCU_I2C0 interrupt request  | level  |
| WKUP_I2C0         | WKUP_I2C0_clkstop_ wakeup_0 | WKUP_R5FSS0_COR E0_intr_143                                     | WKUP_R5FSS0_COR E0       | WKUP_I2C0 interrupt request | level  |
| WKUP_I2C0         | WKUP_I2C0_clkstop_ wakeup_0 | WKUP_DEEPSLEEP_ SOURCES0_Isam62_ dm_wakeup_deepslee p_sources_0 | WKUP_DEEPSLEEP_ SOURCES0 | WKUP_I2C0 interrupt request | level  |
| WKUP_I2C0         | WKUP_I2C0_pointrpe nd_0     | GICSS0_spi_197                                                  | GICSS0                   | WKUP_I2C0 interrupt request | level  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-154. Hardware Requests for I2C (continued)

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination        | Description                 | Type   |
|-------------------|---------------------------|-------------------------------|--------------------|-----------------------------|--------|
| WKUP_I2C0         | WKUP_I2C0_pointrpe nd_0   | WKUP_R5FSS0_COR E0_intr_190   | WKUP_R5FSS0_COR E0 | WKUP_I2C0 interrupt request | level  |

## 4.9.3 Multichannel Serial Peripheral Interface (MCSPI)

This section contains the integration details for the MCSPI module on this device. For Further information, see the Multichannel Serial Peripheral Interface (MCSPI) section of the Peripherals chapter

## 4.9.3.1 SPI Unsupported Features

The following features are not supported on this family of devices:

- Peripheral mode wakeup.
- Retention During Power Down

## 4.9.3.2 MCSPI Integration

Table 4-155. MCSPI Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| MCSPI0     | ✓      |       |        |
| MCSPI1     | ✓      |       |        |
| MCSPI2     | ✓      |       |        |
| MCU_MCSPI0 |        | ✓     |        |
| MCU_MCSPI1 |        | ✓     |        |

Table 4-156. Integration Attributes for MCSPI

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain    |   Index | Default   | Controlla ble   | Dependencies            |
|-------------------|--------------------------|----------------|------------------|---------|-----------|-----------------|-------------------------|
| MCSPI0            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| MCSPI1            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| MCSPI2            | PSC0                     | GP_Core_CTL    | LPSC_main_IP     |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| MCU_MCSPI0        | WKUP_PSC0                | PD_M4F         | LPSC_MCU_commo n |       9 | ON        | YES             | LPSC_DM2safe_ISO        |
| MCU_MCSPI1        | WKUP_PSC0                | PD_M4F         | LPSC_MCU_commo n |       9 | ON        | YES             | LPSC_DM2safe_ISO        |

## Table 4-157. Clock Integration for MCSPI

| Module Instance   | Module Clock Input   | Source Clock    | Source Control Register   | Description      |
|-------------------|----------------------|-----------------|---------------------------|------------------|
| MCSPI0            | FCLK                 | MAIN_SYSCLK0/10 |                           | functional clock |
| MCSPI0            | ICLK                 | MAIN_SYSCLK0/4  |                           | interface clock  |
| MCSPI1            | FCLK                 | MAIN_SYSCLK0/10 |                           | functional clock |
| MCSPI1            | ICLK                 | MAIN_SYSCLK0/4  |                           | interface clock  |
| MCSPI2            | FCLK                 | MAIN_SYSCLK0/10 |                           | functional clock |
| MCSPI2            | ICLK                 | MAIN_SYSCLK0/4  |                           | interface clock  |
| MCU_MCSPI0        | FCLK                 | MCU_SYSCLK0/8   |                           | functional clock |
| MCU_MCSPI0        | ICLK                 | MCU_SYSCLK0/2   |                           | interface clock  |
| MCU_MCSPI1        | FCLK                 | MCU_SYSCLK0/8   |                           | functional clock |
| MCU_MCSPI1        | ICLK                 | MCU_SYSCLK0/2   |                           | interface clock  |

## Table 4-158. Reset Integration for MCSPI

| Module Instance   | Source   | Description   |
|-------------------|----------|---------------|
| MCSPI0            | PSC0     | MCSPI0 reset  |
| MCSPI1            | PSC0     | MCSPI1 reset  |
| MCSPI2            | PSC0     | MCSPI2 reset  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-158. Reset Integration for MCSPI (continued)

| Module Instance   | Source    | Description      |
|-------------------|-----------|------------------|
| MCU_MCSPI0        | WKUP_PSC0 | MCU_MCSPI0 reset |
| MCU_MCSPI1        | WKUP_PSC0 | MCU_MCSPI1 reset |

## Table 4-159. Hardware Requests for MCSPI

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination        | Description              | Type   |
|-------------------|---------------------------|-------------------------------|--------------------|--------------------------|--------|
| MCSPI0            | MCSPI0_dma_read_e vent_0  | PDMA0_spi_main_0_r x_0        | PDMA0              | MCSPI0 interrupt request | pulse  |
| MCSPI0            | MCSPI0_dma_read_e vent_1  | PDMA0_spi_main_0_r x_1        | PDMA0              | MCSPI0 interrupt request | pulse  |
| MCSPI0            | MCSPI0_dma_read_e vent_2  | PDMA0_spi_main_0_r x_2        | PDMA0              | MCSPI0 interrupt request | pulse  |
| MCSPI0            | MCSPI0_dma_read_e vent_3  | PDMA0_spi_main_0_r x_3        | PDMA0              | MCSPI0 interrupt request | pulse  |
| MCSPI0            | MCSPI0_dma_write_e vent_0 | PDMA0_spi_main_0_t x_0        | PDMA0              | MCSPI0 interrupt request | pulse  |
| MCSPI0            | MCSPI0_dma_write_e vent_1 | PDMA0_spi_main_0_t x_1        | PDMA0              | MCSPI0 interrupt request | pulse  |
| MCSPI0            | MCSPI0_dma_write_e vent_2 | PDMA0_spi_main_0_t x_2        | PDMA0              | MCSPI0 interrupt request | pulse  |
| MCSPI0            | MCSPI0_dma_write_e vent_3 | PDMA0_spi_main_0_t x_3        | PDMA0              | MCSPI0 interrupt request | pulse  |
| MCSPI0            | MCSPI0_intr_spi_0         | GICSS0_spi_204                | GICSS0             | MCSPI0 interrupt request | level  |
| MCSPI0            | MCSPI0_intr_spi_0         | ICSSM0_pr1_slv_intr_ 12       | ICSSM0             | MCSPI0 interrupt request | level  |
| MCSPI0            | MCSPI0_intr_spi_0         | WKUP_R5FSS0_COR E0_intr_204   | WKUP_R5FSS0_COR E0 | MCSPI0 interrupt request | level  |
| MCSPI1            | MCSPI1_dma_read_e vent_0  | PDMA0_spi_main_1_r x_0        | PDMA0              | MCSPI1 interrupt request | pulse  |
| MCSPI1            | MCSPI1_dma_read_e vent_1  | PDMA0_spi_main_1_r x_1        | PDMA0              | MCSPI1 interrupt request | pulse  |
| MCSPI1            | MCSPI1_dma_read_e vent_2  | PDMA0_spi_main_1_r x_2        | PDMA0              | MCSPI1 interrupt request | pulse  |
| MCSPI1            | MCSPI1_dma_read_e vent_3  | PDMA0_spi_main_1_r x_3        | PDMA0              | MCSPI1 interrupt request | pulse  |
| MCSPI1            | MCSPI1_dma_write_e vent_0 | PDMA0_spi_main_1_t x_0        | PDMA0              | MCSPI1 interrupt request | pulse  |
| MCSPI1            | MCSPI1_dma_write_e vent_1 | PDMA0_spi_main_1_t x_1        | PDMA0              | MCSPI1 interrupt request | pulse  |
| MCSPI1            | MCSPI1_dma_write_e vent_2 | PDMA0_spi_main_1_t x_2        | PDMA0              | MCSPI1 interrupt request | pulse  |
| MCSPI1            | MCSPI1_dma_write_e vent_3 | PDMA0_spi_main_1_t x_3        | PDMA0              | MCSPI1 interrupt request | pulse  |
| MCSPI1            | MCSPI1_intr_spi_0         | GICSS0_spi_205                | GICSS0             | MCSPI1 interrupt request | level  |
| MCSPI1            | MCSPI1_intr_spi_0         | ICSSM0_pr1_slv_intr_ 15       | ICSSM0             | MCSPI1 interrupt request | level  |
| MCSPI1            | MCSPI1_intr_spi_0         | WKUP_R5FSS0_COR E0_intr_205   | WKUP_R5FSS0_COR E0 | MCSPI1 interrupt request | level  |
| MCSPI2            | MCSPI2_dma_read_e vent_0  | PDMA0_spi_main_2_r x_0        | PDMA0              | MCSPI2 interrupt request | pulse  |
| MCSPI2            | MCSPI2_dma_read_e vent_1  | PDMA0_spi_main_2_r x_1        | PDMA0              | MCSPI2 interrupt request | pulse  |

## Table 4-159. Hardware Requests for MCSPI (continued)

<!-- image -->

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination        | Description                  | Type   |
|-------------------|---------------------------|-------------------------------|--------------------|------------------------------|--------|
| MCSPI2            | MCSPI2_dma_read_e vent_2  | PDMA0_spi_main_2_r x_2        | PDMA0              | MCSPI2 interrupt request     | pulse  |
| MCSPI2            | MCSPI2_dma_read_e vent_3  | PDMA0_spi_main_2_r x_3        | PDMA0              | MCSPI2 interrupt request     | pulse  |
| MCSPI2            | MCSPI2_dma_write_e vent_0 | PDMA0_spi_main_2_t x_0        | PDMA0              | MCSPI2 interrupt request     | pulse  |
| MCSPI2            | MCSPI2_dma_write_e vent_1 | PDMA0_spi_main_2_t x_1        | PDMA0              | MCSPI2 interrupt request     | pulse  |
| MCSPI2            | MCSPI2_dma_write_e vent_2 | PDMA0_spi_main_2_t x_2        | PDMA0              | MCSPI2 interrupt request     | pulse  |
| MCSPI2            | MCSPI2_dma_write_e vent_3 | PDMA0_spi_main_2_t x_3        | PDMA0              | MCSPI2 interrupt request     | pulse  |
| MCSPI2            | MCSPI2_intr_spi_0         | GICSS0_spi_206                | GICSS0             | MCSPI2 interrupt request     | level  |
| MCSPI2            | MCSPI2_intr_spi_0         | WKUP_R5FSS0_COR E0_intr_206   | WKUP_R5FSS0_COR E0 | MCSPI2 interrupt request     | level  |
| MCU_MCSPI0        | MCU_MCSPI0_intr_sp i_0    | MCU_M4FSS0_CORE 0_nvic_22     | MCU_M4FSS0_CORE 0  | MCU_MCSPI0 interrupt request | level  |
| MCU_MCSPI0        | MCU_MCSPI0_intr_sp i_0    | GICSS0_spi_208                | GICSS0             | MCU_MCSPI0 interrupt request | level  |
| MCU_MCSPI0        | MCU_MCSPI0_intr_sp i_0    | WKUP_R5FSS0_COR E0_intr_207   | WKUP_R5FSS0_COR E0 | MCU_MCSPI0 interrupt request | level  |
| MCU_MCSPI1        | MCU_MCSPI1_intr_sp i_0    | MCU_M4FSS0_CORE 0_nvic_23     | MCU_M4FSS0_CORE 0  | MCU_MCSPI1 interrupt request | level  |
| MCU_MCSPI1        | MCU_MCSPI1_intr_sp i_0    | GICSS0_spi_209                | GICSS0             | MCU_MCSPI1 interrupt request | level  |
| MCU_MCSPI1        | MCU_MCSPI1_intr_sp i_0    | WKUP_R5FSS0_COR E0_intr_208   | WKUP_R5FSS0_COR E0 | MCU_MCSPI1 interrupt request | level  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 4.9.4 Universal Asynchronous Receiver/Transmitter (UART)

This section contains the integration details for the UART module on this device. For Further information, see the Universal Asynchronous Receiver/Transmitter (UART) section of the Processors and Accelerators chapter

## 4.9.4.1 UART Unsupported Features

The following features are not supported on this family of devices:

- 12Mbps not supported for MCU and WKUP domains.
- Full modem handshaking is not available on all instances. See device datasheet for instances supporting full modem handshaking.
- Synchronous mode - SCLK not pinned out
- ISO7816 Mode
- SCR DMA Mode 2
- Multi-drop Transmission
- 9-bit Mode

## 4.9.4.2 UART Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| UART0      | ✓      |       |        |
| UART1      | ✓      |       |        |
| UART2      | ✓      |       |        |
| UART3      | ✓      |       |        |
| UART4      | ✓      |       |        |
| UART5      | ✓      |       |        |
| UART6      | ✓      |       |        |
| MCU_UART0  |        | ✓     |        |
| WKUP_UART0 |        |       | ✓      |

## Table 4-160. UART Module Allocations

## Table 4-161. Integration Attributes for UART

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain       |   Index | Default   | Controlla ble   | Dependencies            |
|-------------------|--------------------------|----------------|---------------------|---------|-----------|-----------------|-------------------------|
| UART0             | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| UART1             | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| UART2             | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| UART3             | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| UART4             | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| UART5             | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| UART6             | PSC0                     | GP_Core_CTL    | LPSC_main_IP        |      34 | ON        | YES             | LPSC_DM2main_infr a_ISO |
| MCU_UART0         | WKUP_PSC0                | PD_M4F         | LPSC_MCU_commo n    |       9 | ON        | YES             | LPSC_DM2safe_ISO        |
| WKUP_UART0        | PSC0                     | GP_Core_CTL    | LPSC_main_alwayso n |       0 | ON        | NO              |                         |

## Table 4-162. Clock Integration for UART

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                                         | Description      |
|-------------------|----------------------|--------------------------|-----------------------------------------------------------------|------------------|
| UART0             | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART0_CLKSE L[0:0]=0 USART0_CLK_CTRL[ 1:0] | functional clock |
| UART0             | FCLK                 | MAIN_PLL1_HSDIV1_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART0_CLKSE L[0:0]=1                       | functional clock |
| UART0             | ICLK                 | MAIN_SYSCLK0/4           |                                                                 | interface clock  |
| UART1             | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART1_CLKSE L[0:0]=0 USART1_CLK_CTRL[ 1:0] | functional clock |
| UART1             | FCLK                 | MAIN_PLL1_HSDIV1_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART1_CLKSE L[0:0]=1                       | functional clock |
| UART1             | ICLK                 | MAIN_SYSCLK0/4           |                                                                 | interface clock  |
| UART2             | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART2_CLKSE L[0:0]=0 USART2_CLK_CTRL[ 1:0] | functional clock |
| UART2             | FCLK                 | MAIN_PLL1_HSDIV1_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART2_CLKSE L[0:0]=1                       | functional clock |
| UART2             | ICLK                 | MAIN_SYSCLK0/4           |                                                                 | interface clock  |
| UART3             | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART3_CLKSE L[0:0]=0 USART3_CLK_CTRL[ 1:0] | functional clock |
| UART3             | FCLK                 | MAIN_PLL1_HSDIV1_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART3_CLKSE L[0:0]=1                       | functional clock |
| UART3             | ICLK                 | MAIN_SYSCLK0/4           |                                                                 | interface clock  |
| UART4             | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART4_CLKSE L[0:0]=0 USART4_CLK_CTRL[ 1:0] | functional clock |
| UART4             | FCLK                 | MAIN_PLL1_HSDIV1_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART4_CLKSE L[0:0]=1                       | functional clock |
| UART4             | ICLK                 | MAIN_SYSCLK0/4           |                                                                 | interface clock  |
| UART5             | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART5_CLKSE L[0:0]=0 USART5_CLK_CTRL[ 1:0] | functional clock |
| UART5             | FCLK                 | MAIN_PLL1_HSDIV1_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART5_CLKSE L[0:0]=1                       | functional clock |
| UART5             | ICLK                 | MAIN_SYSCLK0/4           |                                                                 | interface clock  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-162. Clock Integration for UART (continued)

| Module Instance   | Module Clock Input   | Source Clock             | Source Control Register                                         | Description      |
|-------------------|----------------------|--------------------------|-----------------------------------------------------------------|------------------|
| UART6             | FCLK                 | MAIN_PLL1_HSDIV0_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART6_CLKSE L[0:0]=0 USART6_CLK_CTRL[ 1:0] | functional clock |
| UART6             | FCLK                 | MAIN_PLL1_HSDIV1_ CLKOUT | MAIN_CTRL_MMR_C FG0_USART6_CLKSE L[0:0]=1                       | functional clock |
| UART6             | ICLK                 | MAIN_SYSCLK0/4           |                                                                 | interface clock  |
| MCU_UART0         | FCLK                 | MCU_PLL0_HSDIV2_ CLKOUT  |                                                                 | functional clock |
| MCU_UART0         | ICLK                 | MCU_SYSCLK0/2            |                                                                 | interface clock  |
| WKUP_UART0        | FCLK                 | MCU_PLL0_HSDIV2_ CLKOUT  |                                                                 | functional clock |
| WKUP_UART0        | ICLK                 | DM_CLK/4                 |                                                                 | interface clock  |

## Table 4-163. Reset Integration for UART

| Module Instance   | Source    | Description      |
|-------------------|-----------|------------------|
| UART0             | PSC0      | UART0 reset      |
| UART1             | PSC0      | UART1 reset      |
| UART2             | PSC0      | UART2 reset      |
| UART3             | PSC0      | UART3 reset      |
| UART4             | PSC0      | UART4 reset      |
| UART5             | PSC0      | UART5 reset      |
| UART6             | PSC0      | UART6 reset      |
| MCU_UART0         | WKUP_PSC0 | MCU_UART0 reset  |
| WKUP_UART0        | PSC0      | WKUP_UART0 reset |

## Table 4-164. Hardware Requests for UART

| Module Instance   | Module Interrupt Signal   | Destination Interrupt Input   | Destination        | Description             | Type   |
|-------------------|---------------------------|-------------------------------|--------------------|-------------------------|--------|
| UART0             | UART0_usart_dma_0         | PDMA1_usart_main_0 _tx_0      | PDMA1              | UART0 interrupt request | level  |
| UART0             | UART0_usart_dma_1         | PDMA1_usart_main_0 _rx_0      | PDMA1              | UART0 interrupt request | level  |
| UART0             | UART0_usart_irq_0         | GICSS0_spi_210                | GICSS0             | UART0 interrupt request | level  |
| UART0             | UART0_usart_irq_0         | ICSSM0_pr1_slv_intr_ 19       | ICSSM0             | UART0 interrupt request | level  |
| UART0             | UART0_usart_irq_0         | WKUP_R5FSS0_COR E0_intr_210   | WKUP_R5FSS0_COR E0 | UART0 interrupt request | level  |
| UART1             | UART1_usart_dma_0         | PDMA1_usart_main_1 _tx_0      | PDMA1              | UART1 interrupt request | level  |
| UART1             | UART1_usart_dma_1         | PDMA1_usart_main_1 _rx_0      | PDMA1              | UART1 interrupt request | level  |
| UART1             | UART1_usart_irq_0         | GICSS0_spi_211                | GICSS0             | UART1 interrupt request | level  |
| UART1             | UART1_usart_irq_0         | ICSSM0_pr1_slv_intr_ 0        | ICSSM0             | UART1 interrupt request | level  |
| UART1             | UART1_usart_irq_0         | WKUP_R5FSS0_COR E0_intr_211   | WKUP_R5FSS0_COR E0 | UART1 interrupt request | level  |
| UART2             | UART2_usart_dma_0         | PDMA1_usart_main_2 _tx_0      | PDMA1              | UART2 interrupt request | level  |

## Table 4-164. Hardware Requests for UART (continued)

<!-- image -->

| Module Instance   | Module Interrupt Signal      | Destination Interrupt Input                                     | Destination              | Description                  | Type   |
|-------------------|------------------------------|-----------------------------------------------------------------|--------------------------|------------------------------|--------|
| UART2             | UART2_usart_dma_1            | PDMA1_usart_main_2 _rx_0                                        | PDMA1                    | UART2 interrupt request      | level  |
| UART2             | UART2_usart_irq_0            | GICSS0_spi_212                                                  | GICSS0                   | UART2 interrupt request      | level  |
| UART2             | UART2_usart_irq_0            | ICSSM0_pr1_slv_intr_ 20                                         | ICSSM0                   | UART2 interrupt request      | level  |
| UART2             | UART2_usart_irq_0            | WKUP_R5FSS0_COR E0_intr_212                                     | WKUP_R5FSS0_COR E0       | UART2 interrupt request      | level  |
| UART3             | UART3_usart_dma_0            | PDMA1_usart_main_3 _tx_0                                        | PDMA1                    | UART3 interrupt request      | level  |
| UART3             | UART3_usart_dma_1            | PDMA1_usart_main_3 _rx_0                                        | PDMA1                    | UART3 interrupt request      | level  |
| UART3             | UART3_usart_irq_0            | GICSS0_spi_213                                                  | GICSS0                   | UART3 interrupt request      | level  |
| UART3             | UART3_usart_irq_0            | WKUP_R5FSS0_COR E0_intr_213                                     | WKUP_R5FSS0_COR E0       | UART3 interrupt request      | level  |
| UART4             | UART4_usart_dma_0            | PDMA1_usart_main_4 _tx_0                                        | PDMA1                    | UART4 interrupt request      | level  |
| UART4             | UART4_usart_dma_1            | PDMA1_usart_main_4 _rx_0                                        | PDMA1                    | UART4 interrupt request      | level  |
| UART4             | UART4_usart_irq_0            | GICSS0_spi_214                                                  | GICSS0                   | UART4 interrupt request      | level  |
| UART4             | UART4_usart_irq_0            | WKUP_R5FSS0_COR E0_intr_214                                     | WKUP_R5FSS0_COR E0       | UART4 interrupt request      | level  |
| UART5             | UART5_usart_dma_0            | PDMA1_usart_main_5 _tx_0                                        | PDMA1                    | UART5 interrupt request      | level  |
| UART5             | UART5_usart_dma_1            | PDMA1_usart_main_5 _rx_0                                        | PDMA1                    | UART5 interrupt request      | level  |
| UART5             | UART5_usart_irq_0            | GICSS0_spi_215                                                  | GICSS0                   | UART5 interrupt request      | level  |
| UART5             | UART5_usart_irq_0            | WKUP_R5FSS0_COR E0_intr_215                                     | WKUP_R5FSS0_COR E0       | UART5 interrupt request      | level  |
| UART6             | UART6_usart_dma_0            | PDMA1_usart_main_6 _tx_0                                        | PDMA1                    | UART6 interrupt request      | level  |
| UART6             | UART6_usart_dma_1            | PDMA1_usart_main_6 _rx_0                                        | PDMA1                    | UART6 interrupt request      | level  |
| UART6             | UART6_usart_irq_0            | GICSS0_spi_216                                                  | GICSS0                   | UART6 interrupt request      | level  |
| UART6             | UART6_usart_irq_0            | WKUP_R5FSS0_COR E0_intr_216                                     | WKUP_R5FSS0_COR E0       | UART6 interrupt request      | level  |
| MCU_UART0         | MCU_UART0_usart_ir q_0       | MCU_M4FSS0_CORE 0_nvic_24                                       | MCU_M4FSS0_CORE 0        | MCU_UART0 interrupt request  | level  |
| MCU_UART0         | MCU_UART0_usart_ir q_0       | GICSS0_spi_217                                                  | GICSS0                   | MCU_UART0 interrupt request  | level  |
| MCU_UART0         | MCU_UART0_usart_ir q_0       | WKUP_R5FSS0_COR E0_intr_217                                     | WKUP_R5FSS0_COR E0       | MCU_UART0 interrupt request  | level  |
| WKUP_UART0        | WKUP_UART0_clksto p_wakeup_0 | WKUP_R5FSS0_COR E0_intr_144                                     | WKUP_R5FSS0_COR E0       | WKUP_UART0 interrupt request | level  |
| WKUP_UART0        | WKUP_UART0_clksto p_wakeup_0 | WKUP_DEEPSLEEP_ SOURCES0_Isam62_ dm_wakeup_deepslee p_sources_1 | WKUP_DEEPSLEEP_ SOURCES0 | WKUP_UART0 interrupt request | level  |
| WKUP_UART0        | WKUP_UART0_usart_ irq_0      | GICSS0_spi_218                                                  | GICSS0                   | WKUP_UART0 interrupt request | level  |
| WKUP_UART0        | WKUP_UART0_usart_ irq_0      | WKUP_R5FSS0_COR E0_intr_219                                     | WKUP_R5FSS0_COR E0       | WKUP_UART0 interrupt request | level  |