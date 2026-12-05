# AP2127K-ADJ Documentation

## Overview

The **AP2127** (`AP2127K-ADJTRG1`) is a `300 mA`, ultra-low-noise CMOS low-dropout (LDO) linear regulator from Diodes Incorporated featuring fast soft-start (`50 µs`), high PSRR (`68 dB @ 1 kHz`), auto-discharge on shutdown, and an adjustable feedback pin (`V_REF = 0.800 V`).

In **zig-probe** (`pcb_v2/`), **`U12`** generates the programmable `V_REG` rail (`0.87 V – 5.27 V`) steered by the CH32V307 `PA4` (`DAC_OUT1`) via the `R34`/`R35`/`R36` resistor summing network.

- **Converted Datasheet**: [`reference/ap2127_datasheet.md`](reference/ap2127_datasheet.md)

## Device Summary

- **Manufacturer**: Diodes Incorporated
- **Manufacturer Part Number**: `AP2127K-ADJTRG1`
- **LCSC / JLCPCB Part Number**: `C96343`
- **Package**: `SOT-23-5` (`SOT-25`)
- **Input Voltage (`VIN`)**: `2.5 V` to `6.0 V`
- **Reference Voltage (`VREF` / `ADJ`)**: `0.800 V` typ (`0.784 V` – `0.816 V`)
- **Adjustable Output Range**: `0.8 V` to `5.5 V` (qualified max `4.75 V`; typical pass-through up to `VIN - VDROP`)
- **Output Current**: `300 mA` min (`400 mA` typ current capability)
- **Dropout Voltage (`@ 300 mA`)**: `170 mV` typ (`2.5 V – 4.2 V`), `140 mV` typ (`4.75 V`)
- **Quiescent / Standby Current**: `60 µA` typ (`0.1 µA` in shutdown)
- **PSRR**: `68 dB @ 100 Hz / 1 kHz`, `54 dB @ 10 kHz`
- **Protections**: Short-circuit current limit (`50 mA`), over-temperature shutdown (`+165 °C`), `60 Ω` `VOUT` auto-discharge when disabled
- **Stability**: Compatible with `1 µF` – `10 µF` low-ESR ceramic capacitors on `CIN` and `COUT`

## Pin Configuration (`SOT-23-5`)

| Pin | Name | Description | `zig-probe` Connection (`U12`) |
| :---: | :--- | :--- | :--- |
| **1** | `VIN` | Power input (`2.5 V – 6.0 V`) | `5V_USB` (`10 µF` `C19`) |
| **2** | `GND` | Ground reference | `GND` |
| **3** | `CE` / `EN` | Active-high enable (`>= 1.5 V` ON, `<= 0.5 V` OFF) | `MCU_VREG_EN` (`PC0`, `10 kΩ` `R33` pull-down) |
| **4** | `ADJ` | `0.800 V` feedback summing node | `VREG_FB` (`R34=20k`, `R35=4.7k`, `R36=15k` to `PA4` DAC) |
| **5** | `VOUT` | Regulated output voltage | `V_REG` (`10 µF` `C20`) |
