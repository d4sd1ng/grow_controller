"""PCB pad/net contract check (not schematic ERC). Run with KiCad Python."""
import pcbnew as p
from pathlib import Path
from collections import Counter
import csv
root=Path(__file__).resolve().parent
def check(filename,contract):
    board=p.LoadBoard(str(root/filename))
    fs={f.GetReference():f for f in board.GetFootprints()}
    errors=[]
    for ref,expected in contract.items():
        pads={a.GetNumber():a.GetNetname() for a in fs[ref].Pads()}
        if pads!=expected:errors.append((ref,expected,pads))
    smd=[(f.GetReference(),a.GetNumber()) for f in fs.values() for a in f.Pads() if a.GetAttribute()==p.PAD_ATTRIB_SMD]
    if smd:errors.append(('SMD',smd))
    assert not errors,errors
    print(filename, 'checked',len(contract),'footprints; SMD pads:',len(smd))
    return board
def pairs(*nets): return {str(i+1):net for i,net in enumerate(nets)}
c3={
 'J1':pairs('12V_RAW','GND'), 'F1':pairs('12V_RAW','12V_FUSED'),
 'QREV':pairs('REV_GATE','12V_FUSED','+12V_IN'), 'DZ1':pairs('+12V_IN','REV_GATE'),
 'RREV':pairs('REV_GATE','GND'), 'U_BUCK':pairs('+12V_IN','GND','+5V_BUCK'),
 'D1':pairs('+5V_DIODE','+5V_BUCK'), 'JP1':pairs('+5V_DIODE','+5V_PROTECTED'),
 'K1':pairs('GND','CTRL1_GPIO','GND','CTRL2_GPIO','GND','CTRL3_GPIO','GND','CTRL4_GPIO','','','',''),
 'K2':pairs(*[n for i in range(1,7) for n in ('+12V_IN',f'M{i}_SW')]),
 'K3':pairs('GND','CTRL5_GPIO'),
 'J_PCA_CTRL':pairs('GND','PCA_OE_GPIO20','I2C_SCL_GPIO10','I2C_SDA_GPIO7','3V3_LOGIC',''),
 'J_PCA_PWM':pairs(*[f'M{i}_CTRL' for i in range(1,7)],'',''),
 'R_OE':pairs('3V3_LOGIC','PCA_OE_GPIO20'), 'C_PCA':pairs('3V3_LOGIC','GND'),
 'CBIN':pairs('+12V_IN','GND'), 'CBOUT':pairs('+5V_BUCK','GND'),'CIN':pairs('+12V_IN','GND'),
 'U_C3':pairs('+5V_PROTECTED','GND','3V3_LOGIC','CTRL4_GPIO','CTRL3_GPIO','','CTRL2_GPIO','CTRL1_GPIO','CTRL5_GPIO','','I2C_SDA_GPIO7','','','I2C_SCL_GPIO10','PCA_OE_GPIO20','')
}
for a in [f'M{i}' for i in range(1,7)]:
    c3['Q'+a]=pairs(a+'_GATE',a+'_SW','GND')
    c3['D'+a]=pairs('+12V_IN',a+'_SW')
    c3['RG_'+a]=pairs(a+'_DRV',a+'_GATE')
    c3['RPD_'+a]=pairs('GND',a+'_GATE')
    c3['RIN_'+a]=pairs(a+'_CTRL','GND')
for i,(a,z) in enumerate([('M1','M2'),('M3','M4'),('M5','M6')],1):
    c3['U_DRV'+str(i)]=pairs('',a+'_CTRL','GND',z+'_CTRL',z+'_DRV','+5V_BUCK',a+'_DRV','')
    for prefix in ['CD','CDX']:c3[prefix+str(i)]=pairs('+5V_BUCK','GND')
sensor={
 'K1':pairs('3V3','DHT1_DATA','GND','3V3','DHT2_DATA','GND','3V3','DHT3_DATA','GND','3V3','DS18_DATA','GND'),
 'K2':pairs('3V3','LEVEL_TX','GND','5V_USB_BOARD','GND','EC_ANALOG_UNVERIFIED','5V_USB_BOARD','GND','GND','PH_PO_UNVERIFIED','PHASE_BUTTON','GND'),
 'K3':pairs('3V3','GND','I2C_BH_SDA','I2C_BH_SCL','3V3','GND','I2C_MAIN_SDA','I2C_MAIN_SCL','RGB_R_LED','RGB_G_LED','RGB_B_LED','GND'),
 'K4':pairs('SERVICE_BUTTON','GND'),
 'U_ESP32':pairs('EN','GPIO36_NC','GPIO39_NC','GPIO34_NC','GPIO35_NC','GPIO32_NC','RGB_R_GPIO','DHT1_DATA','DHT2_DATA','DHT3_DATA','I2C_BH_SCL','GPIO12_NC','I2C_BH_SDA','GND','5V_USB_BOARD','3V3','GND','GPIO15_NC','GPIO2_NC','RGB_G_GPIO','PHASE_BUTTON','RGB_B_GPIO','GPIO5_NC','LEVEL_TX','SERVICE_BUTTON','I2C_MAIN_SDA','GPIO3_NC','GPIO1_NC','I2C_MAIN_SCL','DS18_DATA'),
 'U_ADS1115':pairs('3V3','GND','I2C_MAIN_SCL','I2C_MAIN_SDA','GND','ALRT_NC','PH_A0_CONDITIONED_UNVERIFIED','EC_ANALOG_UNVERIFIED','A2_NC','A3_NC'),
 'R_PH_TOP':pairs('PH_PO_UNVERIFIED','PH_A0_CONDITIONED_UNVERIFIED'),
 'R_PH_BOTTOM':pairs('PH_A0_CONDITIONED_UNVERIFIED','GND')
}
for i in range(1,4):sensor[f'R_DHT{i}']=pairs('3V3',f'DHT{i}_DATA')
sensor['R_DS18']=pairs('3V3','DS18_DATA')
for i,bus in [(0,'MAIN'),(1,'BH')]:
    for signal in ['SCL','SDA']:sensor[f'R_I2C{i}_{signal}']=pairs('3V3',f'I2C_{bus}_{signal}')
for color in 'RGB':sensor[f'R_RGB_{color}']=pairs(f'RGB_{color}_GPIO',f'RGB_{color}_LED')
for name,contract in [('c3_terminal_THT_CANDIDATE_NOT_FOR_ORDER.kicad_pcb',c3),('sensor_terminal_routing_CANDIDATE_NOT_FOR_ORDER.kicad_pcb',sensor)]:
    board=check(name,contract)
    if name.startswith('c3'):
        power={'12V_RAW','12V_FUSED','+12V_IN','GND'}
        for track in board.GetTracks():
            if track.GetNetname() in power:
                assert not isinstance(track,p.PCB_VIA)
                assert p.ToMM(track.GetWidth())>=1.6
        print('Power nets: >=1.6mm, no vias.')
        refs={f.GetReference() for f in board.GetFootprints()}
        assert len(refs)==66 and len(contract)==58
        assert not any('FAN' in ref or ref in {'U_DRV4','CD4','CDX4'} for ref in refs)
        assert not any('FAN' in pad.GetNetname() for fp in board.GetFootprints() for pad in fp.Pads())
        assert not any('FAN' in track.GetNetname() for track in board.GetTracks())
        for track in board.GetTracks():
            if track.GetNetname().endswith('_SW'):
                assert p.ToMM(track.GetWidth())>=.8
        print('No fan power footprints or PCB fan nets. Existing relay and pump net contracts unchanged.')
    else:
        for i,j,dx,dy in [('H5','H8',36,25.4),('H9','H12',35,25)]:
            fs={f.GetReference():f for f in board.GetFootprints()}
            a,z=fs[i].GetPosition(),fs[j].GetPosition()
            assert abs(p.ToMM(z.x-a.x)-dx)<.001 and abs(p.ToMM(z.y-a.y)-dy)<.001
        print('Sensor module hole patterns verified.')
    with (root/('C3_THT_ASSEMBLY.csv' if name.startswith('c3') else 'SENSOR_THT_ASSEMBLY.csv')).open('w',newline='') as f:
        out=csv.writer(f);out.writerow(['reference','value','position_x_mm','position_y_mm','rotation_deg','footprint','pads'])
        for fp in sorted(board.GetFootprints(),key=lambda f:f.GetReference()):
            pt=fp.GetPosition()
            out.writerow([fp.GetReference(),fp.GetValue(),p.ToMM(pt.x),p.ToMM(pt.y),fp.GetOrientationDegrees(),fp.GetFPID().GetLibItemName(),'; '.join(f'{a.GetNumber()}={a.GetNetname()}' for a in fp.Pads())])
