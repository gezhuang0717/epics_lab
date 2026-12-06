"""Editable concept drawings; intentionally no unverified connector pinout."""
from pathlib import Path
from html import escape
import hashlib
import json
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[2]
DEST=ROOT/'integration/diagrams'


def draw(name,title,nodes,edges,notes):
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="700" viewBox="0 0 1200 700">',
           '<defs><marker id="arrow" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8Z" fill="#276879"/></marker></defs>',
           '<rect width="1200" height="700" fill="white"/>',
           '<style>text{font-family:Arial,"Songti SC",sans-serif;fill:#193541} .title{font-size:29px;font-weight:bold} .main{font-size:22px;font-weight:bold} .sub{font-size:18px} .note{font-size:19px}</style>',
           f'<text x="35" y="45" class="title">{escape(title)}</text>',
           '<text x="35" y="78" class="note">CONCEPT / 概念图 · exact model, pinout and physical commissioning unverified / 实物未验</text>']
    for edge in edges:
        a,b,label,*route=edge
        x,y=nodes[a][0:2];u,v=nodes[b][0:2]
        # Routes attach to the nearest horizontal sides; labels sit above.
        if u>x: x1,y1,x2,y2=x+270,y+47,u,v+47
        elif u<x: x1,y1,x2,y2=x,y+47,u+270,v+47
        elif v>y: x1,y1,x2,y2=x+135,y+94,u+135,v
        else: x1,y1,x2,y2=x+135,y,u+135,v+94
        path=f'M{x1},{y1} L{x2},{y2}'
        label_x,label_y=(x1+x2)/2,(y1+y2)/2-12
        if route:path,label_x,label_y=route[0]
        label_width=len(label)*8.8+12
        parts += [f'<path d="{path}" stroke="#276879" stroke-width="3" fill="none" marker-end="url(#arrow)"/>',
                  f'<rect x="{label_x-label_width/2}" y="{label_y-21}" width="{label_width}" height="27" rx="3" fill="white"/>',
                  f'<text x="{label_x}" y="{label_y}" text-anchor="middle" class="sub">{escape(label)}</text>']
    for key,(x,y,en,zh) in nodes.items():
        assert 0<=x<=930 and 100<=y<=500
        parts += [f'<rect x="{x}" y="{y}" width="270" height="94" rx="12" fill="#eef6f8" stroke="#93b3bc" stroke-width="2"/>',
                  f'<text x="{x+135}" y="{y+36}" text-anchor="middle" class="main">{escape(en)}</text>',
                  f'<text x="{x+135}" y="{y+68}" text-anchor="middle" class="sub">{escape(zh)}</text>']
    for i,note in enumerate(notes):
        parts.append(f'<text x="35" y="{610+i*28}" class="note">{escape(note)}</text>')
    parts.append('</svg>')
    target=DEST/(name+'.svg');target.write_text('\n'.join(parts)+'\n');ET.parse(target)


def main():
    DEST.mkdir(exist_ok=True)
    draw('system-overview','One laboratory, explicit communication owners / 实验室与通信所有权',
         {'pc':(40,150,'EPICS IOC + client','软件与记录'),'net':(465,150,'Isolated Ethernet','隔离实验网'),'wago':(880,150,'WAGO process I/O','过程输入输出'),
          'serial':(40,405,'Serial bridge / gauge','串口桥与规管'),'gas':(465,405,'Valve + mass flow','阀门与流量'),'hv':(880,405,'iseg controller / crate','控制器与机箱')},
         [('pc','net','CA / TCP'),('net','wago','Modbus TCP'),('serial','pc','RS232 / TCP'),('wago','gas','Verified I/O'),('net','hv','CA / SNMP / CAN gateway',('M600,150 L600,115 L1175,115 L1175,452 L1150,452',920,106))],
         ['One owner per physical connection; every instrument needs identity, cable and independent feedback.',
          '每个实物连接只有一个所有者；逐台确认型号、电缆与独立反馈。',
          'Power, protection and mechanical/gas circuits are separate engineering tasks / 供电与保护需独立设计。'])
    draw('wago-bench','First WAGO bench: dummy loads and meter check / 首次低能台架',
         {'pc':(40,150,'PC / local IOC','电脑与本机IOC'),'head':(465,150,'750-362 candidate','候选耦合器'),'io':(880,150,'DI / DO / AI / AO','完整有序端子表'),
          'supply':(40,405,'Enclosed 24V supply','封闭限流电源'),'meter':(465,405,'Meter + dummy input','电表与模拟输入'),'end':(880,405,'750-600 end module','端站模块')},
         [('pc','head','Ethernet / 502'),('head','io','Internal I/O bus'),('supply','head','Verify supply domains'),('io','meter','0..10V only, if matched'),('io','end','Ordered stack')],
         ['Candidate terminals:750-430 DI,750-530 DO,750-468 voltage AI,750-559 AO; verify every suffix.',
          'Do not infer register offsets or terminal numbers from this diagram / 不由此图推断地址或针脚。',
          '24V field I/O is not Pi3.3V GPIO; independent meter reading is not an AO register echo.'])
    draw('gas-line','Gas admission: command and measurement / 进气：请求与测量',
         {'gas':(40,150,'Approved gas supply','批准气源与减压'),'mfc':(465,150,'Exact mass flow device','准确MFC型号'),'valve':(880,150,'Shutoff / process valve','独立截止与过程阀'),
          'ioc':(40,405,'IOC + I/O driver','IOC与接口驱动'),'pressure':(465,405,'Gauge + controller','规管与控制器'),'chamber':(880,405,'Chamber + pump','真空腔与泵')},
         [('gas','mfc','Gas direction'),('mfc','valve','Specified tubing'),('valve','chamber','Process gas'),('ioc','mfc','One selected setpoint'),('pressure','ioc','Pressure + validity'),('chamber','pressure','Vacuum port')],
         ['MFC gas/calibration, pressure differential, full scale and standard conditions must match the experiment.',
          'Fail-close behavior and independent shutoff need device verification / 失效关闭与独立截止需实物核实。',
          'Flow command ACK is not measured flow; coil command is not valve position / 请求确认不能替代测量。'])
    draw('iseg-paths','Choose one verified iseg control route / 选择已核实的iseg控制路径',
         {'client':(40,150,'EPICS client / records','客户端与记录'),'controller':(465,150,'CC24 / chosen controller','准确控制器与固件'),'crate':(880,150,'Matched crate/modules','兼容机箱与模块'),
          'permit':(40,405,'Independent inhibit','独立禁止与联锁'),'load':(465,405,'Rated load + monitor','额定负载与独立监测'),'record':(880,405,'Identity / limits / logs','型号、限值与日志')},
         [('client','controller','CA / SNMP'),('controller','crate','CAN / bus'),('permit','crate','Hardware inhibit',('M310,452 L880,197',530,325)),('crate','load','Rated HV cable',('M880,197 L735,452',850,370)),('crate','record','Readback / quality')],
         ['Different controllers/modules expose different protocols; never assume shared PV names or CAN IDs.',
          'First software exercise uses only calculated soft records / 首次软件练习仅使用计算软记录。',
          'No HV wiring, voltage/polarity or energization is approved by this concept / 此图不批准高压连接。'])
    receipt={'scope':'editable conceptual drawings, not approved wiring','files':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in DEST.glob('*.svg') if not p.name.startswith('._')}}
    assert len(receipt['files'])==4
    (ROOT/'integration/evidence/CONNECTION_DIAGRAMS.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(len(receipt['files']),'editable diagrams')


if __name__=='__main__':main()
