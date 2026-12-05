# E73-2G4M08S1C — Pin Definition

Module: E73-2G4M08S1C (Ebyte, nRF52840 2.4GHz SMD Wireless Module)  
IC: nRF52840-QIAAC0 / aQFN73  
Size: 13.0 × 18.0 mm, 1.27mm pitch stamp holes, ceramic antenna (50Ω)

---

## Key Parameters

| Parameter | Min | Typ | Max | Notes |
|---|---|---|---|---|
| Supply voltage (VDD) | 1.7V | 3.3V | 5.5V | ≥3.3V required for full TX power |
| Logic / IO level | — | 3.3V | — | 5V TTL risks damage |
| Operating temperature | −40°C | — | 85°C | Industrial grade |
| RF frequency | 2360 MHz | — | 2500 MHz | ISM band |
| TX current @ +8 dBm (DC/DC, 3V) | — | 17.05 mA | — | |
| RX current @ 1 Mbps BLE (DC/DC, 3V) | — | 7.71 mA | — | |
| TX power | 7 dBm | 8 dBm | 9 dBm | |
| RX sensitivity | — | −95 dBm | — | BLE 1M |
| Flash | — | 1024 KB | — | |
| RAM | — | 256 KB | — | |

---

## Pin Table

| No. | Label | nRF52840 chip pin | Type | Notes |
|-----|-------|-------------------|------|-------|
| 1 | P1.11 | B19 | GPIO | |
| 2 | P1.10 | A20 | GPIO | Low-freq I/O, standard drive |
| 3 | P0.03 | B13 | GPIO / AIN1 | Analog input 1; low-freq I/O, standard drive |
| 4 | AI4 (P0.28) | B11 | GPIO / AIN4 | Analog input 4 |
| 5 | GND | — | PWR | Ground |
| 6 | P1.13 | A16 | GPIO | Low-freq I/O, standard drive |
| 7 | AI0 (P0.02) | A12 | GPIO / AIN0 | Analog input 0; low-freq I/O, standard drive |
| 8 | AI5 (P0.29) | A10 | GPIO / AIN5 | Analog input 5; low-freq I/O, standard drive |
| 9 | AI7 (P0.31) | A8 | GPIO / AIN7 | Analog input 7; low-freq I/O, standard drive |
| 10 | AI6 (P0.30) | B9 | GPIO / AIN6 | Analog input 6; low-freq I/O, standard drive |
| 11 | XL1 | D2 | XTAL | 32.768 kHz crystal pin 1 |
| 12 | P0.26 | G1 | GPIO | |
| 13 | XL2 | F2 | XTAL | 32.768 kHz crystal pin 2 |
| 14 | P0.06 | L1 | GPIO | |
| 15 | AI3 (P0.05) | K2 | GPIO / AIN3 | Analog input 3 |
| 16 | P0.08 | N1 | GPIO | |
| 17 | P1.09 | R1 | GPIO | |
| 18 | AI2 (P0.04) | J1 | GPIO / AIN2 | Analog input 2 |
| 19 | VDD | — | PWR | Main supply (1.7–5.5V) |
| 20 | P1.02 (P12) | U1 | GPIO | |
| 21 | GND | — | PWR | Ground |
| 22 | P0.07 | M2 | GPIO | |
| 23 | VDH | VDDH | PWR | High-voltage supply input (RF subsystem) |
| 24 | GND | — | PWR | Ground |
| 25 | DCH | DCCH | PWR | DC/DC converter output (connect inductor per reference design) |
| 26 | RST (P0.18) | P0.18/RESET | GPIO | External reset; also QSPI CSN |
| 27 | VBS | VBUS | PWR | USB 5V input (feeds internal USB 3.3V regulator) |
| 28 | P1.05 (P15) | AD10 | GPIO | |
| 29 | D− | D− | USB | USB data minus |
| 30 | P1.07 (P17) | AD12 | GPIO | |
| 31 | D+ | D+ | USB | USB data plus |
| 32 | P0.20 | AD16 | GPIO | |
| 33 | P0.13 | AD8 | GPIO | |
| 34 | P0.22 | AD18 | GPIO | QSPI capable |
| 35 | P0.24 | AD20 | GPIO | |
| 36 | P1.00 | AD22 | GPIO | QSPI-capable (PS recommended, AD22); assigned FLASH_IO3 (QSPI IO3 / HOLD#) |
| 37 | SWD (SWDIO) | SWDIO | DEBUG | SWD data |
| 38 | P1.02 | P1.02 | GPIO | |
| 39 | SWC (SWDCLK) | AC24 | DEBUG | SWD clock |
| 40 | P1.04 | U24 | GPIO | Low-freq I/O, standard drive |
| 41 | NF1 | L24 | NFC | NFC antenna pin 1 |
| 42 | P1.06 | R24 | GPIO | Low-freq I/O, standard drive |
| 43 | NF2 | J24 | NFC | NFC antenna pin 2 |

---

## GPIO Summary

- **28 GPIO-capable pins** (pins with Common I/O type)
- **8 analog inputs:** AI0–AI7 (mapped to nRF52840 AIN0–AIN7 / P0.02–P0.05, P0.28–P0.31)
- **4 low-frequency I/O pins** (standard drive only): P1.10, P1.13, P1.04, P1.06, and the analog-input pins
- **2 crystal pins:** XL1/XL2 for external 32.768 kHz RTC crystal (32 MHz HF crystal is internal)
- **2 NFC pins:** NF1/NF2 — usable as GPIO if NFC is not needed (configure NFCPINS.PROTECT = Disabled)
- **2 USB pins:** D−/D+
- **2 SWD debug pins:** SWDIO / SWDCLK
- **3 power supply pins:** VDD, VDH (VDDH), DCH (DC/DC)
- **1 USB supply pin:** VBS (VBUS)
- **3 GND pins:** pins 5, 21, 24

---

## Notes

- **VDD ≥ 3.3V** required for guaranteed maximum TX output power.
- **VDH (VDDH):** Connect to VDD if not using USB or high-voltage GPIO. Required by the nRF52840 VDDH rail.
- **DCH (DCCH):** Connect a 10µH inductor to VDD for the internal DC/DC converter (required if using DC/DC regulator mode for lower power consumption).
- **RST (pin 26 / P0.18):** Dual-function: external active-low module reset and QSPI CSN. Pull high (100kΩ) for normal operation if not used as reset input.
- **NF1/NF2 as GPIO:** Requires writing NFCPINS.PROTECT = 0 (Disabled) in UICR at programming time.
- **5V tolerance:** IO pins are not 5V tolerant. Use 3.3V logic only; add series resistors (1–5.1kΩ) if interfacing with 5V devices.
