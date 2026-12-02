# Grow Controller C3 - Production Documentation

## Project Overview
- **Project**: Grow Controller C3
- **Revision**: v0.3
- **Date**: 2026-12-01
- **Designer**: Tino Schneider
- **KiCad Version**: 7.x (original), 9.0.2 (current system)

## Design Constraints
- **Hard constraint**: 100% through-hole (THT) components only - NO SMD soldering
- **PCB**: 2-layer, 1.6mm FR4, 160x130mm
- **Mounting**: 4x M3 mounting holes

## Bill of Materials (BOM) Summary

| Category | Unique Parts | Total Components |
|----------|-------------|------------------|
| MCU & Socket | 2 | 2 |
| ICs (SMD) | 1 | 1 ⚠ |
| Regulators | 1 | 1 |
| MOSFETs | 1 | 8 |
| Diodes | 3 | 10 |
| Capacitors | 3 | 14 |
| Inductors | 1 | 2 |
| Resistors | 2 | 11 |
| Fuses | 1 | 2 |
| Connectors | 2 | 8 |
| **Total** | **18** | **59** |

## Critical Design Notes

### ⚠ SMD Component Exception
**U2 (PCA9685)** - 16-channel PWM driver in SOIC-28 package
- This is the ONLY SMD component in the design
- No through-hole equivalent exists for PCA9685
- **Options**:
  1. Use SMD breakout board (recommended)
  2. Hand-solder SOIC-28 (requires fine-pitch soldering)
  3. Replace with alternative THT PWM driver (e.g., TLC5940 in DIP, but different interface)

### Power Supply Section
- **Input**: 12V DC via J1 (MKDS 2.5/2)
- **Protection**: F1 (500mA polyfuse) + D1 (SMAJ5.0A TVS)
- **Regulation**: U3 (LM2596S-5.0) 3A buck converter → 5V
- **Output caps**: C1, C2 (470uF) + C3 (100nF)
- **Inductor**: L1 (100uH)
- **Freewheeling diode**: D2 (1N5822 Schottky)

### Microcontroller Section
- **U1**: ESP32-C3 Super Mini module (socketed via 2x8 pin header)
- **Socket**: PREC008DAAN-RC 16-pin socket
- **Decoupling**: C4, C6 (10uF) + C5, C7-C14 (100nF × 9)

### Motor Driver Section (6 channels)
Each channel (Q1-Q7, D3-D9, R1-R10, J8-J13):
- **MOSFET**: IRLZ44N (logic level, TO-220)
- **Flyback diode**: 1N4007 (DO-41)
- **Gate resistor**: 4.7kΩ (axial)
- **Decoupling**: 100nF (axial)
- **Output**: MKDS 2.5/2 terminal block (5.08mm pitch)

### Fan Control (Channel 7)
- **Q**: IRLZ44N
- **D**: 1N4007
- **R**: 4.7kΩ
- **Output**: J7 (MKDS 2.5/3 - 3 position for PWM+tach)

### I2C Expansion
- **U2**: PCA9685 (I2C address 0x40)
- **Pull-ups**: R3 (10kΩ) on SDA/SCL
- **OE control**: PCA_OE net from ESP32

### SSR Control Outputs (6 channels)
- SSR_LIGHT, SSR_EXHAUST, SSR_CIRCULATION, SSR_HEATER, SSR_WATER_PUMP, DOSE_1-6
- Driven via PCA9685 PWM outputs
- 3.3V logic level compatible

## PCB Specifications

### Layer Stackup
- **Layer 1 (F.Cu)**: Signal + Power pours
- **Layer 2 (B.Cu)**: Signal + Ground pour
- **Edge.Cuts**: Board outline 160x130mm

### Design Rules
- **Min trace width**: 0.25mm (6mil)
- **Min via drill**: 0.3mm (12mil)
- **Min clearance**: 0.2mm (8mil)
- **Power traces (12V, 5V)**: 1.0mm (40mil) minimum
- **Motor traces**: 1.5mm (60mil) minimum

### Net Classes
| Class | Nets | Trace Width | Clearance |
|-------|------|-------------|-----------|
| Default | Logic signals | 0.25mm | 0.2mm |
| Power_12V | 12V_PUMPS | 1.0mm | 0.3mm |
| Power_5V | 5V_USB, 3V3 | 0.5mm | 0.2mm |
| I2C | I2C_SDA, I2C_SCL | 0.25mm | 0.2mm |

## Manufacturing Files Required

### Gerber Files (RS-274X)
- F.Cu (Top Copper)
- B.Cu (Bottom Copper)
- F.SilkS (Top Silkscreen)
- B.SilkS (Bottom Silkscreen)
- F.Mask (Top Solder Mask)
- B.Mask (Bottom Solder Mask)
- F.Paste (Top Paste) - for stencil if needed
- Edge.Cuts (Board Outline)

### Drill Files (Excellon)
- PTH (Plated Through Hole) - all holes
- NPTH (Non-Plated Through Hole) - mounting holes only

### Fab Notes
- **Material**: FR4, Tg170
- **Thickness**: 1.6mm ±10%
- **Copper weight**: 1oz (35μm) standard, 2oz (70μm) for power layers if possible
- **Surface finish**: HASL lead-free or ENIG
- **Solder mask**: Green, matte
- **Silkscreen**: White
- **Min hole size**: 0.3mm (PTH), 3.2mm (mounting)
- **UL marking**: Required

## Assembly Instructions

### Component Placement Order
1. **Low profile**: Resistors, diodes, small capacitors
2. **Medium profile**: Inductors, polyfuses, IC sockets
3. **High profile**: Electrolytic capacitors, MOSFETs (TO-220), voltage regulator (TO-220-5)
4. **Connectors**: Terminal blocks (MKDS), pin headers
5. **Module**: ESP32-C3 Super Mini into socket (last)

### Soldering Notes
- All components are through-hole - wave soldering compatible
- MOSFETs (TO-220): Use thermal pad or heatsink if >1A continuous
- LM2596S-5.0 (TO-220-5): Requires heatsink for 3A operation
- Terminal blocks (MKDS): Ensure fully seated before soldering
- ESP32 socket: Solder after all other components to avoid heat damage

### Inspection Points
- [ ] All diodes oriented correctly (stripe = cathode)
- [ ] Electrolytic capacitors polarity correct
- [ ] MOSFET pinout: Gate (left), Drain (center), Tab=Drain (right) - TO-220
- [ ] LM2596 pinout per datasheet (TO-220-5)
- [ ] Terminal block polarization correct
- [ ] No solder bridges on PCA9685 breakout (if used)
- [ ] Mounting holes clear

## Testing Checklist

### Visual Inspection
- [ ] PCB clean, no debris
- [ ] All components placed per BOM
- [ ] No cold solder joints
- [ ] No solder bridges
- [ ] Correct component orientation

### Electrical Test (unpowered)
- [ ] Continuity: 12V input → F1 → D1 → U3 input
- [ ] Continuity: U3 output → C1/C2/C3 → 5V rail
- [ ] Continuity: 5V rail → ESP32 socket VCC pins
- [ ] Continuity: GND plane continuous
- [ ] Resistance: 12V rail to GND > 1MΩ (no shorts)
- [ ] Resistance: 5V rail to GND > 100kΩ (no shorts)
- [ ] Each motor output: MOSFET Drain to terminal block
- [ ] Each motor output: Flyback diode cathode to 12V rail

### Powered Test (12V input)
- [ ] 12V input current < 100mA (no load)
- [ ] 5V output: 4.95V - 5.05V
- [ ] 3V3 output (ESP32): 3.2V - 3.4V
- [ ] ESP32 boots, WiFi accessible
- [ ] I2C scan detects PCA9685 at 0x40
- [ ] PCA9685 PWM outputs toggle
- [ ] Each motor channel: PWM drives MOSFET gate
- [ ] SSR outputs toggle (3.3V logic)

## Ordering Information

See `ORDERING_LIST.csv` for complete part numbers and supplier references.

### Recommended Suppliers
1. **LCSC** (lcsc.com) - Best for Asian components, low MOQ
2. **Mouser** (mouser.com) - Good stock, fast EU shipping
3. **DigiKey** (digikey.com) - Comprehensive catalog
4. **AliExpress** - ESP32-C3 Super Mini modules

### Estimated Cost (prototype quantities)
- PCB fabrication (5pcs, 2-layer, 160x130mm): ~$20-50
- Components (per board): ~$40-60
- Assembly (manual): ~2-3 hours

## Known Issues / Limitations

1. **PCA9685 SMD**: Only SMD component - requires breakout board
2. **No DRC/ERC validation**: KiCad 9 tools incompatible with KiCad 7 files
3. **Gerber generation blocked**: Must recreate PCB in KiCad 9 or use KiCad 7
4. **Netlist not exported**: Schematic format incompatible with KiCad 9 CLI

## Recommended Next Steps

1. **Recreate PCB in KiCad 9**: Import schematic, re-layout PCB using same footprints
2. **Run DRC/ERC**: Validate design rules and electrical connections
3. **Generate Gerbers**: Export manufacturing files from KiCad 9
4. **Order PCBs**: Submit Gerbers to fab (JLCPCB, PCBWay, Aisler, etc.)
5. **Order components**: Use ORDERING_LIST.csv
6. **Assemble prototype**: Follow assembly instructions
7. **Test & iterate**: Validate against test checklist

## File Inventory

| File | Description | Status |
|------|-------------|--------|
| `c3_super_mini.kicad_sch` | Schematic (KiCad 7 format) | ✓ Complete |
| `c3_super_mini.kicad_pcb.backup` | PCB layout (KiCad 7 format) | ✓ Complete but incompatible with KiCad 9 |
| `Grow_C3.pretty/` | Custom footprint library | ✓ Complete |
| `BOM.csv` | Bill of Materials | ✓ Generated |
| `ORDERING_LIST.csv` | Component ordering list | ✓ Generated |
| `PRODUCTION_DOCS.md` | This document | ✓ Generated |

---

*Generated: 2026-12-01*
*Status: Design complete, manufacturing files pending KiCad 9 recreation*
