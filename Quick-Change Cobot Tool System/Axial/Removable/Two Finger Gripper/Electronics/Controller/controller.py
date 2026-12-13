"""Generate editable KiCad controller, local footprints, schematic and BOM.
Run with Python 3.10+ in this directory. Coordinates in mm, front, +y down.
Nothing is fetched from a library. See README.md for pin conventions.
"""
from pathlib import Path
import csv
import json
import uuid
from math import hypot, ceil
import itertools

OUT = Path(__file__).resolve().parent
parts, tracks, vias = {}, [], []
nets = {'': 0}
def uid(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "urn:utra:two-finger:ctrl:"+str(name)))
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
    if ref in ("D2","C2"): pins.reverse()
    add(ref,val,fp,center,case,pins,desc)

add("J1","Tool leads","Tool4",(2,17),(0,0),[
    (s,s,2,y,2.25,2.25,1.1) for s,y in zip(("VIN_RET","VIN","CLOSE","OPEN"),(9,14,20,25))],
    "Four insulated leads from the removable tool board. Pin 1 square.")
pair("F1","T1.6A 125VDC","UMT_250",(5.8,18.3),(10.1,3),
    ("IN","VIN"),("OUT","FUSED"),8.6,(3,3.4),"Schurter UMT 250, 1.6 A time-lag. Check fault current.",True)
pair("D1","S1M","SMA",(9.9,20.5),(5.2,2.8),("K","VIN_PROT"),("A","FUSED"),4.2,(2.1,2),
    "S1M 1 A SMA, reverse polarity block", True)
pair("C1","100n 100V","C1206",(9.5,6),(3.2,1.6),("1","VIN_PROT"),("2","VIN_RET"),3,(1.5,1.8),
    "1206 X7R ceramic 100 V",True)
# THN data sheet bottom view transposed (x',y')=(y,x) to put inputs on left.
add("U1","THN 15-4811WI","THN15",(24.7,14),(25.4,25.4),[
    (s,net,x,y,2.5,2.5,1.4) for s,net,x,y in (
    ("+VIN","VIN_PROT",14.54,16.54),("-VIN","VIN_RET",14.54,11.46),
    ("+OUT","V5",34.86,24.16),("TRIM","",34.86,14),
    ("-OUT","GND",34.86,3.84),("CTRL","",14.54,3.84))],
    "TRACO Power THN 15-4811WI isolated 5 V 3 A converter, 18-75 V input")
for i,(pin,cmd,y) in enumerate([("D0","CLOSE",29.35),("D1","OPEN",33.4)],1):
    pair(f"R{i}","1k","R0805",(18.7,y-.635),(2,1.25),("1",cmd),("2","LED_"+cmd),
         2,(1.1,1.4),"0805 1% 0.125 W")
    add(f"U{i+1}","VOS618A-3T","VOS618",(26,y),(7.2,2.9),[
        (name,net,x,yp,1.25,.9) for name,net,x,yp in (
            ("A","LED_"+cmd,22.875,y-.635),("K","VIN_RET",22.875,y+.635),
            ("E","GND",29.125,y+.635),("C",cmd+"_N",29.125,y-.635))],
        "Vishay VOS618A-3T phototransistor optocoupler SSOP-4")
    pair(f"R{i+2}","10k","R0805",(59.7,3.6 if i==1 else 6.15),(2,1.25),
         ("1","V3V3"),("2",cmd+"_N"),2,(1.1,1.4),"0805 1% 0.125 W")
# Original XIAO RP2040, USB faces +X. Pin 1 is D0.
add("A1","XIAO RP2040","XIAO_SMD",(59.5,18),(21,17.8),[
    (name,net,67.12-2.54*(i if i<7 else 13-i),9.48 if i<7 else 26.52,1.65,3.2)
    for i,(name,net) in enumerate(zip(
    ["D0 GP26","D1 GP27","D2","D3","D4","D5","D6 GP0 TX","D7 GP1 RX","D8","D9","D10","3V3","GND","5V"],
    ["CLOSE_N","OPEN_N","","","","","TX","DATA","","","","V3V3","GND","VMCU"]))],
    "Seeed Studio XIAO RP2040 original, no headers, USB toward right edge")
pair("D2","SS14","SMA",(60.25,33.55),(5.2,2.8),("A","V5"),("K","VMCU"),
     4.2,(2.1,2),"SS14 SMA. Cathode toward XIAO. Prevents USB backfeed toward servo.")
pair("R5","330R","R0805",(48,12.2),(2,1.25),("1","TX"),("2","DATA"),
     2,(1.1,1.4),"0805 1% 0.125 W",True)
pair("R6","10k","R0805",(56,30.7),(2,1.25),("1","DATA"),("2","V3V3"),
     2,(1.1,1.4),"0805 1% 0.125 W")
pair("C2","470u 10V","Al8",(42.8,20),(8.5,8.5),("-","GND"),("+","V5"),
     7,(3.5,2.1),"Panasonic EEEFK1A471P, positive end faces servo lead row",True)
for i,v,y in [(3,"10u 16V",28),(4,"1u 16V",31.5)]:
    pair(f"C{i}",v,"C1206",(39.8,y),(3.2,1.6),("1","V5"),("2","GND"),3,(1.5,1.8),
         "1206 X7R ceramic 16 V")
add("J2","XL330","DXL3",(48.5,31),(0,0),[
    (s,net,x,31,2.3,2.3,1.15) for s,net,x in (("GND","GND",45),("5V","V5",48.5),("DATA","DATA",52))],
    "Cut JST EH pigtail. Solder leads in ROBOTIS order, verify connector orientation.")
mounts=[(3,3),(67,3),(3,33),(67,33)]

def tr(net,width,points,b=False):
    for p,q in zip(points,points[1:]):
        if p!=q:
            tracks.append((net,width,p,q,int(b)))
def via(net,*positions):
    for p in positions:
        vias.append((net,p))
# Primary circuits
tr("VIN",.85,[(2,14),(5.8,14)])
tr("FUSED",.85,[(5.8,22.6),(9.9,22.6)])
tr("VIN_PROT",.85,[(9.9,18.4),(12.68,18.4),(14.54,16.54)])
tr("VIN_PROT",.5,[(9.5,4.5),(11.5,4.5)])
via("VIN_PROT",(11.5,4.5))
tr("VIN_PROT",.5,[(11.5,4.5),(11.5,13.5),(14.54,16.54)],True)
tr("VIN_RET",.85,[(2,9),(5.5,9),(7.96,11.46),(14.54,11.46)])
tr("VIN_RET",.5,[(9.5,7.5),(9.5,11.46)])
tr("VIN_RET",.4,[(14.54,11.46),(20.9,17.82),(20.9,34.035)],True)
for y in (29.985,34.035):
    via("VIN_RET",(20.9,y))
    tr("VIN_RET",.35,[(20.9,y),(22.875,y)])
for cmd,y0,y1 in [("CLOSE",20,28.715),("OPEN",25,32.765)]:
    tr(cmd,.32,[(2,y0),(15.7-y1+y0,y0),(15.7,y1)],True)
    via(cmd,(15.7,y1))
    tr(cmd,.32,[(15.7,y1),(17.7,y1)])
    tr("LED_"+cmd,.32,[(19.7,y1),(22.875,y1)])
# Isolated supply. Bulk capacitor near servo feed and paired ground stitching.
tr("V5",1.5,[(34.86,24.16),(42.8,24.16),(48.5,29.86),(48.5,31)])
tr("V5",1.5,[(42.8,23.5),(42.8,24.16)])
tr("V5",.9,[(38.3,24.16),(38.3,31.5)])
tr("GND",1.5,[(34.86,3.84),(40.64,3.84),(42.8,6),(42.8,16.5)])
via("GND",(42.2,13.65),(43.4,13.65),(42.8,12.65))
tr("GND",1.5,[(42.2,13.65),(43.4,13.65)])
tr("GND",1.5,[(42.8,12.65),(42.8,27.2),(45,29.4),(45,31)],True)
tr("GND",1.5,[(42.2,13.65),(43.4,13.65)],True)
tr("GND",.9,[(41.3,28),(41.3,31.5),(44.5,31.5),(45,31)])
tr("GND",.3,[(29.125,29.985),(32.5,29.985),(33.5,30.985),(33.5,34.035),(38.765,34.035),(41.3,31.5)])
tr("GND",.3,[(29.125,34.035),(33.5,34.035)])
tr("V5",.65,[(48.5,31),(48.5,32.55),(49.5,33.55),(58.15,33.55)])
tr("VMCU",.5,[(62.35,33.55),(62.35,32.25),(67.12,27.48),(67.12,26.52)])
# Logic return route
tr("GND",.6,[(42.8,13.65),(49.65,20.5),(54,20.5)],True)
via("GND",(54,20.5))
tr("GND",.55,[(54,20.5),(62.58,20.5),(64.58,22.5),(64.58,26.52)])
tr("V3V3",.32,[(58.7,3.6),(58.7,6.15),(57,6.15)])
via("V3V3",(57,6.15),(57,29))
tr("V3V3",.32,[(57,6.15),(57,29)],True)
tr("V3V3",.32,[(57,30.7),(57,29),(61.5,29),(62.04,28.46),(62.04,26.52)])
# CLOSE/OPEN collector signals, both under the converter secondary only.
for net,sy,x,y,dest,ty in [("CLOSE_N",28.715,30.7,1.05,67.12,3.6),("OPEN_N",32.765,32.1,2.0,64.58,6.15)]:
    via(net,(x,sy),(62.45,ty))
    tr(net,.25,[(29.125,sy),(x,sy)])
    tr(net,.25,[(x,sy),(x,y+1.2),(x+1.2,y),(62.45-ty+y,y),(62.45,ty)],True)
    tr(net,.25,[(60.7,ty),(62.45,ty),(dest,ty+dest-62.45),(dest,9.48)])
tr("TX",.32,[(51.88,9.48),(49.72,9.48),(48,11.2)])
tr("DATA",.32,[(48,13.2),(48,22.64),(51.88,26.52),(51.88,30.88),(52,31),(54.7,31),(55,30.7)])
