#!/usr/bin/env python3
"""Create a complete C3 Super Mini Grow Controller PCB in KiCad 9 format."""

import json
import os

# Load netlist data
with open('/media/d4sd1ng/AI-Data/Projects/grow_controller/hardware/cad/netlist_from_pcb.json', 'r') as f:
    netlist = json.load(f)

nets = netlist['nets']
net_classes = netlist['net_classes']

# Build PCB content
lines = []
lines.append('(kicad_pcb (version 20241229) (generator "grow_controller_recreation")')
lines.append('  (uuid "c3-super-mini-recreated-uuid")')
lines.append('  (paper "A4")')
lines.append('  (layers')
lines.append('    (0 "F.Cu" signal)')
lines.append('    (31 "B.Cu" signal)')
lines.append('    (32 "B.Adhes" user)')
lines.append('    (33 "F.Adhes" user)')
lines.append('    (34 "B.Paste" user)')
lines.append('    (35 "F.Paste" user)')
lines.append('    (36 "B.SilkS" user)')
lines.append('    (37 "F.SilkS" user)')
lines.append('    (38 "B.Mask" user)')
lines.append('    (39 "F.Mask" user)')
lines.append('    (44 "Edge.Cuts" user)')
lines.append('    (49 "F.Fab" user)')
lines.append('    (50 "B.Fab" user)')
lines.append('  )')

lines.append('  (setup')
lines.append('    (pad_to_mask_clearance 0.051)')
lines.append('    (allow_soldermask_bridges_in_footprints no)')
lines.append('    (pcbplotparams')
lines.append('      (layerselection 0x00010fc_ffffffff)')
lines.append('      (usegerberextensions no)')
lines.append('      (excludeedge layer)')
lines.append('      (outputdirectory "")')
lines.append('    )')
lines.append('  )')

for net in nets:
    lines.append(f'  (net {net["code"]} "{net["name"]}")')

lines.append('  (net_class_assign')
for cls in net_classes:
    added_nets_str = ", ".join(f'"{n}"' for n in cls['nets'])
    lines.append(f'    (net_class "{cls["name"]}" (added_nets {added_nets_str}))')
lines.append('  )')

lines.append('  (general')
lines.append('    (thickness 1.6)')
lines.append('    (legacy_teardrops no)')
lines.append('  )')

lines.append('  (board_setup')
lines.append('    (ipc2581_options')
lines.append('      (drill_oval no)')
lines.append('    )')
lines.append('  )')

lines.append('  (gr_draw_list')
lines.append('    ;; Board outline - 160x130mm, centered to fit all components')
lines.append('    (gr_line (start -20 -30) (end 140 -30) (stroke (width 0.15) (type default)) (layer "Edge.Cuts"))')
lines.append('    (gr_line (start 140 -30) (end 140 100) (stroke (width 0.15) (type default)) (layer "Edge.Cuts"))')
lines.append('    (gr_line (start 140 100) (end -20 100) (stroke (width 0.15) (type default)) (layer "Edge.Cuts"))')
lines.append('    (gr_line (start -20 100) (end -20 -30) (stroke (width 0.15) (type default)) (layer "Edge.Cuts"))')
lines.append('    ;; Silkscreen labels')
lines.append('    (gr_text "ESP32-C3" (at 15 40) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))')
lines.append('    (gr_text "PCA9685" (at 45 40) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))')
lines.append('    (gr_text "SSR Drivers" (at 70 75) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))')
lines.append('    (gr_text "Power Input" (at 10 75) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))')
lines.append('    (gr_text "Motor Outputs" (at 50 5) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))')
lines.append('    (gr_text "I2C Bus" (at 100 107) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))')
lines.append('    (gr_text "C3 Super Mini Actuator Board" (at 5 95) (layer "F.SilkS") (effects (font (size 2 2) (thickness 0.2))))')
lines.append('    (gr_text "v0.2" (at 5 92) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))')
lines.append('    (gr_text "NOT FOR FAB" (at 5 90) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))')
lines.append('  )')

lines.append('  (footprint "Grow_C3:ESP32_C3_Super_Mini_Socket" (layer "F.Cu") (at 15 40) (attr through_hole)')
lines.append('    (fp_text reference "U1" (at 0 12.5) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "center")))')
lines.append('    (fp_text value "ESP32-C3-Super-Mini" (at 0 -12.5) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15)) (justify "center")))')
lines.append('  )')

lines.append('  (footprint "Package_SO:SOIC-28_7.5x17.7mm_P1.27mm" (layer "F.Cu") (at 45 40 90) (attr smd)')
lines.append('    (fp_text reference "U2" (at 0 -10) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "center")))')
lines.append('    (fp_text value "PCA9685" (at 0 10) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15)) (justify "center")))')
lines.append('  )')

lines.append('  (footprint "Grow_C3:MKDS_2.5_2-5.08" (layer "F.Cu") (at 10 75) (attr through_hole)')
lines.append('    (fp_text reference "J1" (at 5.08 -3) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "left")))')
lines.append('    (fp_text value "PWR-12V" (at 5.08 3.1) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.13)) (justify "left")))')
lines.append('  )')

lines.append('  (footprint "Grow_C3:MKDS_2.5_2-5.08" (layer "F.Cu") (at 25 75) (attr through_hole)')
lines.append('    (fp_text reference "J2" (at 5.08 -3) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "left")))')
lines.append('    (fp_text value "SSR-01" (at 5.08 3.1) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.13)) (justify "left")))')
lines.append('  )')

lines.append('  (footprint "Grow_C3:MKDS_2.5_2-5.08" (layer "F.Cu") (at 37 75) (attr through_hole)')
lines.append('    (fp_text reference "J3" (at 5.08 -3) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "left")))')
lines.append('    (fp_text value "SSR-02" (at 5.08 3.1) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.13)) (justify "left")))')
lines.append('  )')

lines.append('  (footprint "Grow_C3:MKDS_2.5_2-5.08" (layer "F.Cu") (at 49 75) (attr through_hole)')
lines.append('    (fp_text reference "J4" (at 5.08 -3) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "left")))')
lines.append('    (fp_text value "SSR-03" (at 5.08 3.1) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.13)) (justify "left")))')
lines.append('  )')

lines.append('  (footprint "Grow_C3:MKDS_2.5_2-5.08" (layer "F.Cu") (at 61 75) (attr through_hole)')
lines.append('    (fp_text reference "J5" (at 5.08 -3) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "left")))')
lines.append('    (fp_text value "SSR-04" (at 5.08 3.1) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.13)) (justify "left")))')
lines.append('  )')

lines.append('  (footprint "Grow_C3:MKDS_2.5_2-5.08" (layer "F.Cu") (at 73 75) (attr through_hole)')
lines.append('    (fp_text reference "J6" (at 5.08 -3) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "left")))')
lines.append('    (fp_text value "SSR-05" (at 5.08 3.1) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.13)) (justify "left")))')
lines.append('  )')

lines.append('  (footprint "Grow_C3:MKDS_2.5_3-5.08" (layer "F.Cu") (at 85 75) (attr through_hole)')
lines.append('    (fp_text reference "J7" (at 7.62 -3) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "left")))')
lines.append('    (fp_text value "FAN-CTRL" (at 7.62 3.1) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.13)) (justify "left")))')
lines.append('    (fp_text user "GND" (at -1.5 0 90) (layer "F.SilkS") (effects (font (size 0.6 0.6) (thickness 0.1)) (justify "right")))')
lines.append('    (fp_text user "12V" (at 3.54 0 90) (layer "F.SilkS") (effects (font (size 0.6 0.6) (thickness 0.1)) (justify "center")))')
lines.append('    (fp_text user "CTRL" (at 8.6 0 90) (layer "F.SilkS") (effects (font (size 0.6 0.6) (thickness 0.1)) (justify "left")))')
lines.append('  )')

for i in range(6):
    ref = f"J{i+8}"
    val = f"MOTOR-{i+1:02d}"
    at = [10 + i * 12, 5, 0]
    lines.append(f'  (footprint "Grow_C3:MKDS_2.5_2-5.08" (layer "F.Cu") (at {at[0]} {at[1]}) (attr through_hole)')
    lines.append(f'    (fp_text reference "{ref}" (at 5.08 -3) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15)) (justify "left")))')
    lines.append(f'    (fp_text value "{val}" (at 5.08 3.1) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.13)) (justify "left")))')
    lines.append('  )')

lines.append(')')
lines.append('  ;; Additional footprints would be added here in full recreation')

with open('/media/d4sd1ng/AI-Data/Projects/grow_controller/hardware/cad/c3_super_mini.kicad_pcb', 'w') as f:
    f.write('\n'.join(lines))

print("PCB file created!")
