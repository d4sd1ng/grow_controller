import re

with open('c3_super_mini.kicad_pcb', 'r') as f:
    content = f.read()

# Parse all footprint blocks with their full content
footprints = []
pos = 0
while True:
    m = re.search(r'\(footprint\s+"', content[pos:])
    if not m:
        break
    start = pos + m.start()
    count = 0
    for i, ch in enumerate(content[start:]):
        if ch == '(':
            count += 1
        elif ch == ')':
            count -= 1
            if count == 0:
                end = start + i + 1
                block = content[start:end]
                footprints.append((start, end, block))
                pos = end
                break

print(f"Total footprints: {len(footprints)}")

# Map existing footprints to references
# Top row (y=5): 6x MKDS_2.5_2 -> J8-J13 (MOTOR-01..06)
# Bottom row (y=75): first MKDS_2.5_2 -> J1 (PWR-12V), MKDS_2.5_3 -> J7 (FAN-CONTROL)
# ESP32 at (15,40) -> U1
# SOIC-28 at (45,40) -> U2

# We'll rebuild the footprint section
# First, let's extract the non-footprint parts of the file
# Find the last footprint end
last_end = footprints[-1][1] if footprints else 0
# The file structure: header ... footprints ... nets ... footer
# We'll replace the footprint section

# Build new footprint blocks with proper references
new_footprints = []

# Existing footprints with assigned references (in order they appear)
# Index 0: ESP32 socket at (15, 40) -> U1
# Index 1: SOIC-28 at (45, 40) -> U2
# Index 2-7: MKDS_2.5_2 at y=5 (x=10,22,34,46,58,70) -> J8,J9,J10,J11,J12,J13
# Index 8: MKDS_2.5_3 at (85, 75) -> J7
# Index 9-14: MKDS_2.5_2 at y=75 (x=10,22,34,46,58,70) -> J1 + 5 extras (remove extras or keep as unassigned)

# Let's create a new PCB content by replacing the footprint blocks
# We'll keep the first 9 footprints (0-8) with references, and replace the last 6 (9-14) with J1 + new components

# Actually, simpler approach: reconstruct the entire footprint section
# Keep header up to first footprint
first_fp_start = footprints[0][0]
header = content[:first_fp_start]

# Find where footprints end (before nets section)
# Look for the nets section start
nets_match = re.search(r'\n\s*\(nets\s', content)
if nets_match:
    nets_start = nets_match.start()
    footer = content[nets_start:]
else:
    footer = ""

# Now build new footprint section
fp_lines = []

def add_fp(name, ref, value, at_x, at_y, layer="F.Cu", rotate=0):
    """Generate a footprint block"""
    return f'''  (footprint "{name}"
    (layer "{layer}")
    (property "Reference" "{ref}" (at 0 0) (layer "F.SilkS")
      (effects (font (size 1 1)) (justify "left")))
    (property "Value" "{value}" (at 0 0) (layer "F.Fab")
      (effects (font (size 1 1)) (justify "left")))
    (at {at_x} {at_y} {rotate})
    (uuid "00000000-0000-0000-0000-000000000000")
  )'''

# 1. ESP32-C3 Super Mini Socket (U1)
fp_lines.append(add_fp("Grow_C3:ESP32_C3_Super_Mini_Socket", "U1", "ESP32-C3-Super-Mini", 15, 40))

# 2. PCA9685 SOIC-28 (U2)
fp_lines.append(add_fp("Package_SO:SOIC-28_7.5x17.7mm_P1.27mm", "U2", "PCA9685", 45, 40))

# 3-8. Motor connectors J8-J13 (top row y=5)
motor_x = [10, 22, 34, 46, 58, 70]
for i, x in enumerate(motor_x):
    fp_lines.append(add_fp("Grow_C3:MKDS_2.5_2-5.08", f"J{i+8}", f"MOTOR-0{i+1}", x, 5))

# 9. Fan connector J7 (MKDS 3-pin at 85, 75)
fp_lines.append(add_fp("Grow_C3:MKDS_2.5_3-5.08", "J7", "FAN-CONTROL", 85, 75))

# 10. Power input J1 (MKDS 2-pin at 10, 75) - first of bottom row
fp_lines.append(add_fp("Grow_C3:MKDS_2.5_2-5.08", "J1", "PWR-12V", 10, 75))

# Now add all missing through-hole components
# Position them logically around the board
# Power section near J1 (left side, y=75 area)
# MOSFETs near motor connectors (right side)
# Regulator in middle

# Power input components (near J1 at x=10, y=75)
fp_lines.append(add_fp("Fuse_TH:Fuse_Axial_6.3x30mm_P5.08mm", "F1", "500mA", 15, 65))
fp_lines.append(add_fp("Diode_TH:SMA_Axial_3.5x10mm_P2.5mm", "D1", "SMAJ5.0A", 22, 65))
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_10x20mm_P5mm_10mm", "C1", "470uF", 29, 65))

# Inductor and LM2596 (middle area)
fp_lines.append(add_fp("Inductor_TH:Inductor_Axial_8x15mm_P5mm", "L1", "100uH", 45, 60))
fp_lines.append(add_fp("Package_TO_SOT_THT:TO-220-5_Vertical_TabDown", "U3", "LM2596S-5.0", 55, 60))
fp_lines.append(add_fp("Diode_TH:DO-201AD_Axial_5.3x25mm_P5mm", "D2", "1N5822", 65, 60))
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_10x20mm_P5mm_10mm", "C2", "470uF", 75, 60))
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C3", "100nF", 82, 60))

# MOSFETs and diodes for 6 motor channels + fan (7 total)
# Place near motor connectors (right side, y=5 area)
mosfet_x_start = 100
for i in range(7):
    y_pos = 5 + i * 8  # Stack vertically
    fp_lines.append(add_fp("Package_TO_SOT_THT:TO-220-3_Vertical_TabDown", f"Q{i+1}", "IRLZ44N", mosfet_x_start, y_pos))
    fp_lines.append(add_fp("Diode_TH:DO-41_Axial_4.5x20mm_P2.5mm", f"D{i+3}", "1N4007", mosfet_x_start + 8, y_pos))
    fp_lines.append(add_fp("Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", f"R{i+1}", "4k7", mosfet_x_start + 16, y_pos))
    fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", f"C{i+10}", "100nF", mosfet_x_start + 24, y_pos))

# Additional caps and resistors per schematic
# C_10uF_Axial x3, R_10k_TH x2, C_100nF_Axial more, etc.
# Add decoupling caps near ESP32 and PCA9685
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_5x11mm_P2.5mm_7.5mm", "C4", "10uF", 5, 30))
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_5x11mm_P2.5mm_7.5mm", "C5", "10uF", 35, 30))
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_5x11mm_P2.5mm_7.5mm", "C6", "10uF", 65, 30))
fp_lines.append(add_fp("Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", "R8", "10k", 5, 50))
fp_lines.append(add_fp("Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", "R9", "10k", 35, 50))
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C7", "100nF", 5, 20))
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C8", "100nF", 20, 20))
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C9", "100nF", 35, 20))
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C10", "100nF", 50, 20))
fp_lines.append(add_fp("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C11", "100nF", 65, 20))

# Reconstruct file
new_content = header + "\n" + "\n".join(fp_lines) + "\n" + footer

with open('c3_super_mini.kicad_pcb.new', 'w') as f:
    f.write(new_content)

print(f"Generated {len(fp_lines)} footprints")
print("Written to c3_super_mini.kicad_pcb.new")

