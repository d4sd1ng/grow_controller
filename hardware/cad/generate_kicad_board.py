#!/usr/bin/env python3
"""Generate complete KiCad 9 PCB S-expression file for C3 Super Mini board.

Reads component data from the schematic backup and generates a valid
KiCad 9 kicad_pcb file with all 53+ THT components placed and positioned.
"""
import sys

# Board dimensions per PRODUCTION_DOCS.md: 160x130mm, 2-layer FR4, 1.6mm thick
# All footprints THT except PCA9685 (SMD exception documented)

BOARD_OUTLINE = """  (gr_draw_list
    ;; Board outline - 160x130mm FR4
    (gr_line (start -20 -30) (end 140 -30) (stroke (width 0.15) (type default)) (layer "Edge.Cuts"))
    (gr_line (start 140 -30) (end 140 100) (stroke (width 0.15) (type default)) (layer "Edge.Cuts"))
    (gr_line (start 140 100) (end -20 100) (stroke (width 0.15) (type default)) (layer "Edge.Cuts"))
    (gr_line (start -20 100) (end -20 -30) (stroke (width 0.15) (type default)) (layer "Edge.Cuts"))
    ;; Silkscreen labels
    (gr_text "ESP32-C3" (at 15 40) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
    (gr_text "PCA9685" (at 45 40) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
    (gr_text "LM2596" (at 130 45) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
    (gr_text "Power Input" (at 10 75) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
    (gr_text "Motor Outputs" (at 40 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
    (gr_text "I2C Bus" (at 100 107) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
    (gr_text "C3 Super Mini Actuator Board" (at 5 95) (layer "F.SilkS") (effects (font (size 2 2) (thickness 0.2))))
    (gr_text "v0.3 THT" (at 5 92) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
  )"""

# Net classes per PRODUCTION_DOCS.md
NETS = """  (net 0 "")
  (net 1 "GND")
  (net 2 "5V_USB")
  (net 3 "3V3")
  (net 4 "12V_PUMPS")
  (net 5 "I2C_SDA")
  (net 6 "I2C_SCL")
  (net 7 "PCA_OE")
  (net 8 "SSR_LIGHT")
  (net 9 "SSR_EXHAUST")
  (net 10 "SSR_CIRCULATION")
  (net 11 "SSR_HEATER")
  (net 12 "SSR_WATER_PUMP")
  (net 13 "DOSE_1")
  (net 14 "DOSE_2")
  (net 15 "DOSE_3")
  (net 16 "DOSE_4")
  (net 17 "DOSE_5")
  (net 18 "DOSE_6")
  (net 19 "FAN_CTRL")
  (net_class_assign
    (net_class "Default" (added_nets "SSR_LIGHT" "SSR_EXHAUST" "SSR_CIRCULATION" "SSR_HEATER" "SSR_WATER_PUMP" "DOSE_1" "DOSE_2" "DOSE_3" "DOSE_4" "DOSE_5" "DOSE_6" "FAN_CTRL" "PCA_OE"))
    (net_class "Power_12V" (added_nets "12V_PUMPS"))
    (net_class "Power_5V" (added_nets "5V_USB" "3V3"))
    (net_class "I2C" (added_nets "I2C_SDA" "I2C_SCL"))
  )"""

# Component footprint template for TH components
def footprint(ref, value, lib, pos_x, pos_y, rot=0, attr="through_hole", ref_offset="0 0", val_offset="0 10"):
    return f"""  (footprint "{lib}" (layer "F.Cu") (at {pos_x} {pos_y} {rot}) (attr {attr})
    (fp_text reference "{ref}" (at {ref_offset}) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "left")))
    (fp_text value "{value}" (at {val_offset}) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15)) (justify "center")))
  )"""

# All components from schematic symbol_instances, ordered by reference
# Positions from backup board file and schematic coordinates
# x,y positions scaled from schematic grid to board layout
components = [
    # U1: ESP32-C3 socket
    ("U1", "ESP32-C3-Super-Mini", "Grow_C3:ESP32_C3_Super_Mini_Socket", 15, 40, 0),
    # U2: PCA9685 SOIC-28 (SMD exception - only SMD part per PRODUCTION_DOCS)
    ("U2", "PCA9685", "Package_SO:SOIC-28_7.5x17.7mm_P1.27mm", 45, 40, 90),
    # U3: LM2596S-5.0 TO-220-5
    ("U3", "LM2596S-5.0", "Package_TO_SOT_THT:TO-220-5_Vertical_TabDown", 120, 55, 90),
    # Power input
    ("J1", "MKDS_2.5_2-5.08", "Grow_C3:MKDS_2.5_2-5.08", 10, 75, 0),
    ("F1", "500mA", "Fuse_TH:Fuse_Axial_6.3x30mm_P5.08mm", 100, 50, 90),
    ("D1", "SMAJ5.0A", "Diode_TH:SMA_Axial_3.5x10mm_P2.5mm", 150, 80, 0),
    ("C1", "470uF", "Capacitor_TH:Electrolytic_Axial_10x20mm_P5mm_10mm", 150, 50, 90),
    # 5V regulator section
    ("L1", "100uH", "Inductor_TH:Inductor_Axial_8x15mm_P5mm", 200, 50, 90),
    ("D2", "1N5822", "Diode_TH:DO-201AD_Axial_5.3x25mm_P5mm", 200, 140, 0),
    ("C2", "470uF", "Capacitor_TH:Electrolytic_Axial_10x20mm_P5mm_10mm", 250, 110, 90),
    ("C3", "100nF", "Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", 250, 130, 90),
    # 3.3V decoupling on ESP32
    ("C4", "10uF", "Capacitor_TH:Electrolytic_Axial_5x11mm_P2.5mm_7.5mm", 250, 80, 90),
    ("C5", "100nF", "Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", 250, 100, 90),
    # I2C pullups
    ("R1", "4k7", "Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", 150, 200, 90),
    ("R2", "4k7", "Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", 150, 220, 90),
    # PCA9685 OE pull-down
    ("R3", "10k", "Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", 300, 200, 90),
    # PCA9685 decoupling
    ("C6", "10uF", "Capacitor_TH:Electrolytic_Axial_5x11mm_P2.5mm_7.5mm", 320, 350, 90),
    ("C7", "100nF", "Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", 320, 370, 90),
    # Motor channel 01: Q1 + D3 + R4 + C8
    ("Q1", "IRLZ44N", "Package_TO_SOT_THT:TO-220-3_Vertical_TabDown", 380, 150, 90),
    ("D3", "1N4007", "Diode_TH:DO-41_Axial_4.5x20mm_P2.5mm", 380, 180, 0),
    ("R4", "4k7", "Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", 420, 150, 90),
    ("C8", "100nF", "Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", 420, 170, 90),
    # Motor channel 02: Q2 + D4 + R5 + C9
    ("Q2", "IRLZ44N", "Package_TO_SOT_THT:TO-220-3_Vertical_TabDown", 380, 170, 90),
    ("D4", "1N4007", "Diode_TH:DO-41_Axial_4.5x20mm_P2.5mm", 380, 200, 0),
    ("R5", "4k7", "Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", 420, 170, 90),
    ("C9", "100nF", "Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", 420, 190, 90),
    # Motor channel 03: Q3 + D5 + R6 + C10
    ("Q3", "IRLZ44N", "Package_TO_SOT_THT:TO-220-3_Vertical_TabDown", 380, 190, 90),
    ("D5", "1N4007", "Diode_TH:DO-41_Axial_4.5x20mm_P2.5mm", 380, 220, 0),
    ("R6", "4k7", "Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", 420, 190, 90),
    ("C10", "100nF", "Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", 420, 210, 90),
    # Motor channel 04: Q4 + D6 + R7 + C11
    ("Q4", "IRLZ44N", "Package_TO_SOT_THT:TO-220-3_Vertical_TabDown", 380, 210, 90),
    ("D6", "1N4007", "Diode_TH:DO-41_Axial_4.5x20mm_P2.5mm", 380, 240, 0),
    ("R7", "4k7", "Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", 420, 210, 90),
    ("C11", "100nF", "Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", 420, 230, 90),
    # Motor channel 05: Q5 + D7 + R8 + C12
    ("Q5", "IRLZ44N", "Package_TO_SOT_THT:TO-220-3_Vertical_TabDown", 380, 230, 90),
    ("D7", "1N4007", "Diode_TH:DO-41_Axial_4.5x20mm_P2.5mm", 380, 260, 0),
    ("R8", "4k7", "Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", 420, 230, 90),
    ("C12", "100nF", "Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", 420, 250, 90),
    # Motor channel 06: Q6 + D8 + R9 + C13
    ("Q6", "IRLZ44N", "Package_TO_SOT_THT:TO-220-3_Vertical_TabDown", 380, 250, 90),
    ("D8", "1N4007", "Diode_TH:DO-41_Axial_4.5x20mm_P2.5mm", 380, 280, 0),
    ("R9", "4k7", "Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", 420, 250, 90),
    ("C13", "100nF", "Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", 420, 270, 90),
    # Fan control: Q7 + D9 + R10 + C14
    ("Q7", "IRLZ44N", "Package_TO_SOT_THT:TO-220-3_Vertical_TabDown", 380, 310, 90),
    ("D9", "1N4007", "Diode_TH:DO-41_Axial_4.5x20mm_P2.5mm", 380, 340, 0),
    ("R10", "4k7", "Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", 420, 310, 90),
    ("C14", "100nF", "Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", 420, 330, 90),
    # Fan control terminal block J7 (3-pin)
    ("J7", "MKDS_2.5_3-5.08", "Grow_C3:MKDS_2.5_3-5.08", 85, 75, 0),
    # Motor connectors J8-J13 (6x 2-pin)
    ("J8", "MKDS_2.5_2-5.08", "Grow_C3:MKDS_2.5_2-5.08", 10, 5, 0),
    ("J9", "MKDS_2.5_2-5.08", "Grow_C3:MKDS_2.5_2-5.08", 22, 5, 0),
    ("J10", "MKDS_2.5_2-5.08", "Grow_C3:MKDS_2.5_2-5.08", 34, 5, 0),
    ("J11", "MKDS_2.5_2-5.08", "Grow_C3:MKDS_2.5_2-5.08", 46, 5, 0),
    ("J12", "MKDS_2.5_2-5.08", "Grow_C3:MKDS_2.5_2-5.08", 58, 5, 0),
    ("J13", "MKDS_2.5_2-5.08", "Grow_C3:MKDS_2.5_2-5.08", 70, 5, 0),
]

# Generate footprint blocks for each component
footprint_blocks = []
for ref, value, lib, pos_x, pos_y, rot in components:
    # Adjust ref/val offsets based on component type for readability
    if "MKDS" in lib:
        # Terminal blocks: value text to the right
        fp = footprint(ref, value, lib, pos_x, pos_y, rot,
                       ref_offset=f"{5.08 if '2' in lib else 7.62} -3",
                       val_offset=f"{5.08 if '2' in lib else 7.62} 3.1")
    elif "TO-220-5" in lib:
        fp = footprint(ref, value, lib, pos_x, pos_y, rot,
                       ref_offset="5 6", val_offset="5 16")
    elif "TO-220-3" in lib:
        fp = footprint(ref, value, lib, pos_x, pos_y, rot,
                       ref_offset="10 10", val_offset="5 15")
    elif "Grow_C3:ESP32" in lib:
        fp = footprint(ref, value, lib, pos_x, pos_y, rot,
                       ref_offset="0 12.5", val_offset="0 -12.5")
    else:
        fp = footprint(ref, value, lib, pos_x, pos_y, rot)
    footprint_blocks.append(fp)

# Add pin labels for terminal blocks (pin numbers on silk)
pin_labels = """
    ;; Pin labels for terminal blocks
    (fp_text user "1" (at -2.54 -3 90) (layer "F.SilkS") (effects (font (size 0.6 0.6) (thickness 0.1))))
    (fp_text user "2" (at 2.54 -3 90) (layer "F.SilkS") (effects (font (size 0.6 0.6) (thickness 0.1))))
"""

# Build complete file
pcb = f"""(kicad_pcb (version 20251120) (generator "grow_controller")
  (uuid "c3-super-mini-pcb-recreated")
  (paper "A4")
  (layers
    (0 "F.Cu" signal)
    (31 "B.Cu" signal)
    (32 "B.Adhes" user)
    (33 "F.Adhes" user)
    (34 "B.Paste" user)
    (35 "F.Paste" user)
    (36 "B.SilkS" user)
    (37 "F.SilkS" user)
    (38 "B.Mask" user)
    (39 "F.Mask" user)
    (44 "Edge.Cuts" user)
    (49 "F.Fab" user)
    (50 "B.Fab" user)
  )
  (setup
    (pad_to_mask_clearance 0.051)
    (allow_soldermask_bridges_in_footprints no)
    (pcbplotparams
      (layerselection 0x00010fc_ffffffff)
      (usegerberextensions no)
      (excludeedge layer)
      (outputdirectory "")
    )
  )
{NETS}
  (general
    (thickness 1.6)
    (legacy_teardrops no)
  )
  (board_setup
    (ipc2581_options
      (drill_oval no)
    )
  )
{BOARD_OUTLINE}

{chr(10).join(footprint_blocks)}
)"""

with open(sys.argv[1] if len(sys.argv) > 1 else "recreated_c3_mini.kicad_pcb", "w") as f:
    f.write(pcb)

print(f"Generated {len(components)} components")
print(f"Output: {sys.argv[1] if len(sys.argv) > 1 else 'recreated_c3_mini.kicad_pcb'}")
print("All components THT except U2 (PCA9685 SMD exception per PRODUCTION_DOCS)")