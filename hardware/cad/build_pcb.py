import pcbnew
import os

# Create board
board = pcbnew.BOARD()
board.SetFileName("c3_super_mini.kicad_pcb")

# Set layer names
board.SetLayerName(pcbnew.F_Cu, "F.Cu")
board.SetLayerName(pcbnew.B_Cu, "B.Cu")
board.SetLayerName(pcbnew.Edge_Cuts, "Edge.Cuts")
board.SetLayerName(pcbnew.F_SilkS, "F.SilkS")
board.SetLayerName(pcbnew.B_SilkS, "B.SilkS")
board.SetLayerName(pcbnew.F_Mask, "F.Mask")
board.SetLayerName(pcbnew.B_Mask, "B.Mask")
board.SetLayerName(pcbnew.F_Paste, "F.Paste")
board.SetLayerName(pcbnew.B_Paste, "B.Paste")
board.SetLayerName(pcbnew.F_Fab, "F.Fab")
board.SetLayerName(pcbnew.B_Fab, "B.Fab")
board.SetLayerName(pcbnew.F_Adhes, "F.Adhes")
board.SetLayerName(pcbnew.B_Adhes, "B.Adhes")
board.SetLayerName(pcbnew.F_CrtYd, "F.CrtYd")
board.SetLayerName(pcbnew.B_CrtYd, "B.CrtYd")

# Board setup
board.GetDesignSettings().SetTrackWidth(pcbnew.FromMM(0.25))
board.GetDesignSettings().SetViaSize(pcbnew.FromMM(0.6))
board.GetDesignSettings().SetViaDrill(pcbnew.FromMM(0.3))
board.GetDesignSettings().SetMinTrackWidth(pcbnew.FromMM(0.2))
board.GetDesignSettings().SetMinViaSize(pcbnew.FromMM(0.4))
board.GetDesignSettings().SetMinViaDrill(pcbnew.FromMM(0.25))
board.GetDesignSettings().SetMinMicroViaSize(pcbnew.FromMM(0.2))
board.GetDesignSettings().SetMinMicroViaDrill(pcbnew.FromMM(0.1))
board.GetDesignSettings().m_PadToMaskClearance = pcbnew.FromMM(0.051)
board.GetDesignSettings().m_AllowSoldermaskBridgesInFootprints = False

# Add nets
net_codes = {}
def get_netcode(name):
    if name not in net_codes:
        net = pcbnew.NETINFO_ITEM(board, name)
        board.Add(net)
        net_codes[name] = net.GetNet()
    return net_codes[name]

# Define all nets from schematic
nets = [
    "GND", "12V", "5V", "3V3",
    "MOTOR1", "MOTOR2", "MOTOR3", "MOTOR4", "MOTOR5", "MOTOR6",
    "FAN_CTRL", "FAN_12V", "FAN_GND",
    "I2C_SDA", "I2C_SCL",
    "ESP32_EN", "ESP32_GPIO0", "ESP32_GPIO1", "ESP32_GPIO2", "ESP32_GPIO3",
    "ESP32_GPIO4", "ESP32_GPIO5", "ESP32_GPIO6", "ESP32_GPIO7",
    "ESP32_GPIO8", "ESP32_GPIO9", "ESP32_GPIO10",
    "PWM_1", "PWM_2", "PWM_3", "PWM_4", "PWM_5", "PWM_6", "PWM_7",
    "LM2596_FB", "LM2596_EN",
    "C1_12V", "C2_5V", "C3_5V",
]

for n in nets:
    get_netcode(n)

print(f"Created {len(net_codes)} nets")

# Helper to add footprint
def add_footprint(board, lib_id, ref, value, pos_x_mm, pos_y_mm, orient_deg=0, layer=pcbnew.F_Cu):
    fp = pcbnew.FOOTPRINT(board)
    fp.SetReference(ref)
    fp.SetValue(value)
    
    # Load footprint from library
    lib_path = os.path.join(os.path.dirname(__file__), "Grow_C3.pretty")
    if lib_id.startswith("Grow_C3:"):
        lib_name = "Grow_C3"
        footprint_name = lib_id.split(":")[1]
        # Try to load from local library
        io = pcbnew.FOOTPRINT_IO()
        try:
            loaded_fp = io.FootprintLoad(lib_path, footprint_name)
            if loaded_fp:
                # Copy properties
                fp.CopyFrom(loaded_fp)
                fp.SetReference(ref)
                fp.SetValue(value)
            else:
                print(f"Warning: Could not load {lib_id}")
        except Exception as e:
            print(f"Error loading {lib_id}: {e}")
    else:
        # Standard library
        io = pcbnew.FOOTPRINT_IO()
        try:
            loaded_fp = io.FootprintLoad(lib_id.split(":")[0], lib_id.split(":")[1])
            if loaded_fp:
                fp.CopyFrom(loaded_fp)
                fp.SetReference(ref)
                fp.SetValue(value)
            else:
                print(f"Warning: Could not load {lib_id}")
        except Exception as e:
            print(f"Error loading {lib_id}: {e}")
    
    fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(pos_x_mm), pcbnew.FromMM(pos_y_mm)))
    if orient_deg != 0:
        fp.SetOrientation(pcbnew.EDA_ANGLE(orient_deg, pcbnew.DEGREES_T))
    fp.SetLayer(layer)
    board.Add(fp)
    return fp

# Board outline - 120x100mm
edge = board.GetLayerEdges()
edge.Add(pcbnew.SHAPE_POLY_SET())
board.SetBoardOutline([
    pcbnew.VECTOR2I(0, 0),
    pcbnew.VECTOR2I(pcbnew.FromMM(120), 0),
    pcbnew.VECTOR2I(pcbnew.FromMM(120), pcbnew.FromMM(100)),
    pcbnew.VECTOR2I(0, pcbnew.FromMM(100)),
])

# Add all footprints with positions (mm)
# Format: (lib_id, ref, value, x, y, orient)

footprints = [
    # Power input section (left side)
    ("Grow_C3:MKDS_2.5_2-5.08", "J1", "PWR-12V", 10, 80),
    ("Fuse_TH:Fuse_Axial_6.3x30mm_P5.08mm", "F1", "500mA", 18, 75),
    ("Diode_TH:SMA_Axial_3.5x10mm_P2.5mm", "D1", "SMAJ5.0A", 26, 75),
    ("Capacitor_TH:Electrolytic_Axial_10x20mm_P5mm_10mm", "C1", "470uF", 34, 75),
    
    # LM2596 section (middle-left)
    ("Inductor_TH:Inductor_Axial_8x15mm_P5mm", "L1", "100uH", 50, 70),
    ("Package_TO_SOT_THT:TO-220-5_Vertical_TabDown", "U3", "LM2596S-5.0", 60, 70),
    ("Diode_TH:DO-201AD_Axial_5.3x25mm_P5mm", "D2", "1N5822", 70, 70),
    ("Capacitor_TH:Electrolytic_Axial_10x20mm_P5mm_10mm", "C2", "470uF", 80, 70),
    ("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C3", "100nF", 87, 70),
    
    # ESP32-C3 Super Mini (middle-top)
    ("Grow_C3:ESP32_C3_Super_Mini_Socket", "U1", "ESP32-C3-Super-Mini", 20, 20),
    
    # PCA9685 (middle)
    ("Package_SO:SOIC-28_7.5x17.7mm_P1.27mm", "U2", "PCA9685", 50, 20),
    
    # Motor connectors J8-J13 (right side, top row)
    ("Grow_C3:MKDS_2.5_2-5.08", "J8", "MOTOR-01", 100, 15),
    ("Grow_C3:MKDS_2.5_2-5.08", "J9", "MOTOR-02", 100, 25),
    ("Grow_C3:MKDS_2.5_2-5.08", "J10", "MOTOR-03", 100, 35),
    ("Grow_C3:MKDS_2.5_2-5.08", "J11", "MOTOR-04", 100, 45),
    ("Grow_C3:MKDS_2.5_2-5.08", "J12", "MOTOR-05", 100, 55),
    ("Grow_C3:MKDS_2.5_2-5.08", "J13", "MOTOR-06", 100, 65),
    
    # Fan connector J7 (right side, bottom)
    ("Grow_C3:MKDS_2.5_3-5.08", "J7", "FAN-CONTROL", 100, 80),
    
    # MOSFETs, diodes, resistors, caps for 6 motors + 1 fan (7 channels)
    # Positioned between PCA9685 and motor connectors
]

# Add motor driver components (7 channels: 6 motors + 1 fan)
for i in range(7):
    ch = i + 1
    y = 15 + i * 10  # 15, 25, 35, 45, 55, 65, 75
    x_base = 75
    
    footprints.extend([
        (f"Package_TO_SOT_THT:TO-220-3_Vertical_TabDown", f"Q{ch}", "IRLZ44N", x_base, y),
        (f"Diode_TH:DO-41_Axial_4.5x20mm_P2.5mm", f"D{ch+2}", "1N4007", x_base + 10, y),
        (f"Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", f"R{ch}", "4k7", x_base + 20, y),
        (f"Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", f"C{ch+10}", "100nF", x_base + 30, y),
    ])

# Additional decoupling caps
footprints.extend([
    ("Capacitor_TH:Electrolytic_Axial_5x11mm_P2.5mm_7.5mm", "C4", "10uF", 15, 15),
    ("Capacitor_TH:Electrolytic_Axial_5x11mm_P2.5mm_7.5mm", "C5", "10uF", 45, 15),
    ("Capacitor_TH:Electrolytic_Axial_5x11mm_P2.5mm_7.5mm", "C6", "10uF", 75, 15),
    ("Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", "R8", "10k", 15, 30),
    ("Resistor_TH:R_Axial_DIN0727_20_10mm_P2.5mm", "R9", "10k", 45, 30),
    ("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C7", "100nF", 15, 10),
    ("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C8", "100nF", 30, 10),
    ("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C9", "100nF", 45, 10),
    ("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C10", "100nF", 60, 10),
    ("Capacitor_TH:Electrolytic_Axial_3x7mm_P2.5mm_5mm", "C11", "100nF", 75, 10),
])

# Add all footprints
for fp_data in footprints:
    add_footprint(board, *fp_data)

print(f"Added {len(footprints)} footprints")

# Save board
pcbnew.SaveBoard("c3_super_mini.kicad_pcb", board)
print("Board saved")

# Verify
board2 = pcbnew.LoadBoard("c3_super_mini.kicad_pcb")
print(f"Reloaded: {board2 is not None}")
if board2:
    count = 0
    for fp in board2.GetFootprints():
        count += 1
        print(f"  {fp.GetReference()}: {fp.GetFPID().GetLibItemName()} at {fp.GetPosition()}")
    print(f"Total: {count}")
