"""Generate editable KiCad power board, local footprints, schematic and BOM.
Run with Python 3.10+ in this directory. Coordinates in mm, front, +y down.
Nothing is fetched from a library. See README.md for pin conventions.
"""
from pathlib import Path
import csv
import json
import uuid

OUT = Path(__file__).resolve().parent
parts, tracks, vias = {}, [], []
nets = {'': 0}
def uid(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "urn:utra:two-finger:power:"+str(name)))
def n(x):
    return f'{x:.5f}'.rstrip('0').rstrip('.') or "0"
def xy(p):
    return f'{n(p[0])} {n(p[1])}'
def add(ref, value, footprint, origin, body, pins, desc):
    # pins are name, net, x, y, w, h, optional drill. All coords board absolute.
    parts[ref] = value, footprint, origin, body, pins, desc
    for pin in pins:
        net=pin[1]
        if net:
            nets.setdefault(net,len(nets))

def pair(ref, val, fp, center, case, a, b, pitch, size, desc, vertical=False):
    x,y=center
    w,h=size
    if vertical:
        locs = [(x,y-pitch/2,h,w),(x,y+pitch/2,h,w)]
        case=case[::-1]
    else:
        locs = [(x-pitch/2,y,w,h),(x+pitch/2,y,w,h)]
    pins=[(name,net,*p) for (name,net),p in zip((a,b),locs)]
    add(ref,val,fp,center,case,pins,desc)

# KiCad relative coordinates in mm (+Y down). BOM and pin list convert to tool +Y up.
mounts=[(-35,0),(0,-35),(35,0),(0,35)]
slots=[(x,y) for x in (8,26) for y in (-8,8)]
heights={'U1':12,'F1':4,'D1':3,'R1':2.5,'C1':2.5,'C2':12,'C3':2.5,
         'C4':2.5,'J1':None,'J2':None}
def row(ref,value,names,y,note):
    add(ref,value,"Leads4",(-.1,y),(0,0),[
        (net,net,x,y,2.2,2.2,1.15) for net,x in zip(names,(-4.6,-1.6,1.4,4.4))],note)
row("J1","Tool input",("VIN","D+","D-","VIN_RET"),-10,
    "4 insulated leads from tool PCB. Confirm raw wrist voltage and differential pinout.")
row("J2","Bridge",("GND","V5","D+","D-"),10,
    "4-wire JST EH pigtail to ROBOTIS 902-0180-000. Pin 2 regulated 5 V only.")
pair("F1","T1.6A 125VDC","UMT_250",(-15,-18),(10.1,3),
    ("OUT","FUSED"),("IN","VIN"),8.5,(2,3.75),"Schurter UMT 250 3403.0168.11 time lag")
pair("D1","STPS2H100A","SMA",(-24.5,-18),(5.35,2.9),
    ("K","VIN_PROT"),("A","FUSED"),4.03,(1.4,1.64),"ST 100 V 2 A Schottky. Stripe to -X.")
pair("C1","100n 100V","C1206",(-19,-14.1),(3.2,1.6),
    ("1","VIN_PROT"),("2","VIN_RET"),3,(1.5,1.8),"1206 X7R 100 V ceramic")
# THN 15 WI bottom-view drawing mirrored into the top view, inputs toward +Y tool.
add("U1","THN 15-4811WI","THN15",(-19,0),(25.4,25.4),[
    (s,net,x,y,2.5,2.5,1.5) for s,net,x,y in (
    ("+VIN","VIN_PROT",-21.54,-10.16),("-VIN","VIN_RET",-16.46,-10.16),
    ("+OUT","V5",-29.16,10.16),("TRIM","",-19,10.16),
    ("-OUT","GND",-8.84,10.16),("CTRL","",-8.84,-10.16))],
    "TRACO Power 18-75 V input to 5 V 3 A. Leave CTRL and TRIM open.")
pair("R1","0R DNP","R1206",(-13,14.5),(3.2,1.6),
     ("1","VIN_RET"),("2","GND"),3,(1.5,1.8),
     "Do not fit by default. Optional 1206 zero ohm bus reference link after verification.")
pair("C2","470u 10V","Al8",(-17,20),(8.5,8.5),("+","V5"),("-","GND"),
     7,(3.5,2.1),"Panasonic EEEFK1A471P. Positive terminal toward -X.")
for ref,v,y in [("C3","10u 16V",17.5),("C4","1u 16V",21)]:
    pair(ref,v,"C1206",(-3.1,y),(3.2,1.6),("1","GND"),("2","V5"),3,(1.5,1.8),
         "1206 X7R 16 V ceramic")

def tr(net,width,points,b=False):
    for p,q in zip(points,points[1:]):
        if p!=q: tracks.append((net,width,p,q,int(b)))
def via(net,*positions):
    for p in positions: vias.append((net,p))

# Fused input. Keep the return path close on the opposite face.
tr("VIN",1,[(-4.6,-10),(-4.6,-14.2),(-8.4,-18),(-10.75,-18)])
tr("FUSED",1,[(-19.25,-18),(-22.485,-18)])
tr("VIN_PROT",1,[(-26.515,-18),(-26.515,-16.515),(-24.1,-14.1),(-21.54,-14.1),(-21.54,-10.16)])
tr("VIN_PROT",.8,[(-21.54,-14.1),(-20.5,-14.1)])
tr("VIN_RET",1,[(4.4,-10),(4.4,-11.7),(1.6,-14.5),(-12.12,-14.5),(-16.46,-10.16)],True)
tr("VIN_RET",.8,[(-17.5,-14.1),(-17.5,-11.2),(-16.46,-10.16)])
# A single intentional bond point. R1 unpopulated on shipment.
tr("VIN_RET",.65,[(-16.46,-10.16),(-16.46,14.5)],True)
via("VIN_RET",(-16.46,14.5))
tr("VIN_RET",.65,[(-16.46,14.5),(-14.5,14.5)])
tr("GND",.65,[(-11.5,14.5),(-8.84,14.5)])

# Wide output feed, bulk at the converter, local ceramics at the bridge pigtail.
tr("V5",1.8,[(-29.16,10.16),(-29.16,13),(-24.16,18),(-5.6,18),(-1.6,14),(-1.6,10)],True)
tr("V5",1.8,[(-29.16,10.16),(-29.16,13),(-22.16,20),(-20.5,20)])
via("V5",(-24.16,18),(-23.1,18))
tr("V5",1.6,[(-24.16,18),(-23.1,18)])
tr("GND",1.8,[(-13.5,20),(-13.5,19.16),(-8.84,14.5),(-8.84,10.16),(-4.76,10.16),(-4.6,10)])
for x,net in ((-4.6,"GND"),(-1.6,"V5")):
    tr(net,1.2,[(x,10),(x,17.5),(x,21)])

# Short parallel RS-485 bypass along the rim of the cable bore.
tr("D+",.32,[(-1.6,-10),(-1.6,-8.5),(-.5,-7.4),(2.65,-7.4),(7,-3.05),
             (7,3.05),(1.4,8.65),(1.4,10)])
tr("D-",.32,[(1.4,-10),(1.4,-8.6),(1.9,-8.1),(2.94,-8.1),(7.7,-3.34),
             (7.7,3.34),(4.4,6.64),(4.4,10)])
