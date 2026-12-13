"""Arrange the PETG gripper STLs and dry-slice review copies in Bambu Studio."""
import argparse
from dataclasses import dataclass
import csv
import re
import shutil
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from xml.sax.saxutils import quoteattr
from zipfile import ZipFile, ZIP_DEFLATED

import numpy as np
import trimesh

HERE=Path(__file__).resolve().parent
STLS=HERE.parent/"STLs"
CORE="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
PATH_KEY="{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}path"
NS={"m":CORE}
CONTENT='''<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
</Types>'''
RELS='''<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>'''


@dataclass(frozen=True)
class Plate:
    name:str
    rows:tuple
    support:bool=False
    height:str="0.20"
    walls:int=5
    infill:int=40
    tpu:bool=False

    @property
    def filename(self):
        return self.name + ".3mf"


PLATES=(
    Plate("00 Cradle test",(("Cradle gauge",),),False),
    Plate("01 Arm enclosure",(("Arm enclosure",),),True),
    Plate("02 Receiver lid",(("Receiver lid",),),True),
    Plate("03 Servo palm",(("Servo palm",),),True),
    Plate("04 Gears and links",(("Left drive","Outer link","Outer link","Right driven"),),False,"0.16",5,55),
    Plate("05 Jaws and bridge",(("Left jaw","Right jaw"),("Front bridge",))),
    Plate("06 Fork and bezel",(("Wide fork","Outlet bezel"),),False,"0.16",5,100),
    Plate("07 Accessory blank",(("Accessory blank",),),True),
    Plate("08 Grip pads - TPU",(("Grip pad","Grip pad"),),False,"0.20",3,100,True)
)


def layout(plate):
    """No rotations, mirrors or rescaling. Recenter each tray with 10 mm gaps."""
    rows=[]
    for row in plate.rows:
        parts=[]
        for name in row:
            m=trimesh.load_mesh(STLS/(name+".stl"))
            assert (m.is_volume and m.is_watertight and m.body_count==1
                    and m.nondegenerate_faces().all()),name
            assert abs(m.bounds[0,2])<0.01,(name,m.bounds)
            m.apply_translation(-m.bounds[0])
            parts.append((name,m))
        rows.append(parts)
    gap=10
    heights=[max(m.extents[1] for _,m in row) for row in rows]
    y=-(sum(heights)+gap*(len(rows)-1))/2
    parts=[]
    for row,dy in zip(rows,heights):
        x=-(sum(m.extents[0] for _,m in row)+gap*(len(row)-1))/2
        for name,m in row:
            m.apply_translation([x,y+(dy-m.extents[1])/2,0])
            assert np.max(np.abs(m.bounds[:,:2])) <= 78, (name,m.bounds)
            parts.append((name,m))
            x+=m.extents[0]+gap
        y+=dy+gap
    return parts


def make_geometry(parts,path,origin=(90,90)):
    xml=['<?xml version="1.0" encoding="UTF-8"?>',
        f'<model unit="millimeter" xml:lang="en-US" xmlns="{CORE}"><resources>']
    build=[]
    for idx,(name,m) in enumerate(parts,1):
        xml.append(f'<object id="{idx}" type="model" name={quoteattr(name)}><mesh><vertices>')
        xml.extend(f'<vertex x="{x:.7f}" y="{y:.7f}" z="{z:.7f}"/>' for x,y,z in m.vertices)
        xml.append('</vertices><triangles>')
        xml.extend(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a,b,c in m.faces)
        xml.append('</triangles></mesh></object>')
        build.append(f'<item objectid="{idx}" transform="1 0 0 0 1 0 0 0 1 {origin[0]} {origin[1]} 0"/>')
    xml.extend(['</resources><build>',*build,'</build></model>'])
    path.parent.mkdir(exist_ok=True,parents=True)
    with ZipFile(path,'w',ZIP_DEFLATED,compresslevel=6) as z:
        z.writestr("[Content_Types].xml",CONTENT)
        z.writestr("_rels/.rels",RELS)
        z.writestr("3D/3dmodel.model","\n".join(xml))

def verify_geometry(parts,path,origin):
    """Compare delivered project meshes, orientations and positions with source STLs."""
    def transform(points,node):
        if "transform" not in node.attrib:
            return points
        T=np.fromstring(node.attrib["transform"],sep=" ").reshape(4,3)
        return points@T[:3,:]+T[3]
    with ZipFile(path) as z:
        assert z.testzip() is None and not any(f.endswith('.gcode') for f in z.namelist())
        root=ET.fromstring(z.read("3D/3dmodel.model"))
        assert root.get("unit")=="millimeter"
        objects=root.findall("m:build/m:item",NS)
        assert len(objects)==len(parts),(path,len(objects),len(parts))
        for (name,mesh),item in zip(parts,objects):
            def extract(model,node):
                obj=model.find(f"m:resources/m:object[@id='{node.get('objectid')}']",NS)
                component=obj.find("m:components/m:component",NS)
                if component is not None:
                    model=ET.fromstring(z.read(component.attrib[PATH_KEY].lstrip("/")))
                    pts,nt=extract(model,component)
                else:
                    pts=np.array([[float(v.get(k)) for k in 'xyz'] for v in
                                  obj.findall("m:mesh/m:vertices/m:vertex",NS)])
                    nt=len(obj.findall("m:mesh/m:triangles/m:triangle",NS))
                return transform(pts,node),nt
            vertices,count=extract(root,item)
            expected=mesh.bounds+np.array([*origin,0])
            bounds=np.array([vertices.min(axis=0),vertices.max(axis=0)])
            assert count==len(mesh.faces),(name,count,len(mesh.faces))
            assert np.max(np.abs(bounds-expected))<.005,(name,bounds,expected)
        if "Metadata/model_settings.config" in z.namelist():
            settings=ET.fromstring(z.read("Metadata/model_settings.config"))
            for stat in settings.iter("mesh_stat"):
                assert not any(int(n) for k,n in stat.attrib.items() if k!='face_count'),stat.attrib


def read(typ, name):
    f=PROFILES/typ/(name+'.json')
    d=json.loads(f.read_bytes())
    cfg=read(typ,d['inherits']) if d.get('inherits') else {}
    cfg.update(d)
    cfg.pop('inherits',None)
    if typ=='machine':
        for n in sorted((PROFILES/'machine').glob(name+' template *.json')):
            for k,v in json.loads(n.read_bytes()).items():
                if k.endswith('gcode'):cfg[k]=v
    return cfg


def profiles(p):
    names=["Bambu Lab H2C 0.4 nozzle",
           ("0.20mm Standard" if p.height=="0.20" else "0.16mm High Quality")+" @BBL H2C",
           ("Bambu TPU 95A" if p.tpu else "Generic PETG")+" @BBL H2C 0.4 nozzle"]
    a,b,c=[read(k,n) for k,n in zip(('machine','process','filament'),names)]
    a['printer_settings_id'],b['print_settings_id'],c['filament_settings_id']=names[0],names[1],[names[2]]
    palm=p.name.startswith('03')
    b.update(wall_loops=str(p.walls),top_shell_layers='5',bottom_shell_layers='5',
             sparse_infill_density=f'{p.infill}%',
             sparse_infill_pattern='concentric' if p.infill==100 else 'gyroid',
             support_type='tree(auto)' if palm else 'normal(auto)',
             support_on_build_plate_only=str(int(palm)),
             support_threshold_angle='35',support_top_z_distance='0.24',
             support_bottom_z_distance='0.24',support_object_xy_distance='0.4',
             enable_support=str(int(p.support)),enable_prime_tower='0')
    return a,b,c


def export_cfg(w,d):
    w.mkdir(exist_ok=True,parents=True)
    for k,f in zip(['machine','process','filament'],d):
        (w/(k+'.json')).write_text(json.dumps(f),encoding='utf8')


def add_instances(data):
    """Bambu Studio 2.9 CLI skips the plate manifest on fixed 3MF layouts.
    Link the generated object IDs to this one bed for project re-import.
    """
    if b'<model_instance>' in data:
        return data
    ids=re.findall(rb'<object id="(\d+)"',data)
    assert ids
    entries=b''.join(
        b'    <model_instance>\n'
        b'      <metadata key="object_id" value="%s"/>\n'
        b'      <metadata key="instance_id" value="0"/>\n'
        b'      <metadata key="identify_id" value="%i"/>\n'
        b'    </model_instance>\n'%(oid,idx+15)
        for idx,oid in enumerate(ids))
    return data.replace(b'  </plate>',entries+b'  </plate>')


def strip_paths(sliced,project):
    """Deliver the editable project without printer-ready paths or printer commands for a job."""
    with ZipFile(sliced) as src, ZipFile(project,'w',ZIP_DEFLATED,compresslevel=6) as dst:
        for name in src.namelist():
            if '.gcode' in name or name.endswith('model_settings.config.rels') or name=='Metadata/plate_1.json':
                continue
            data=src.read(name)
            if name=='Metadata/model_settings.config':
                data=re.sub(rb'key="gcode_file" value="[^"]*"',
                            b'key="gcode_file" value=""',data)
                data=add_instances(data)
            dst.writestr(name,data)


def slice_plate(studio,p,parts):
    with TemporaryDirectory(prefix="utra-") as folder:
        work=Path(folder)
        cfg=profiles(p)
        export_cfg(work,cfg)
        make_geometry(parts,work/"geometry.3mf",(165,160))
        def cli(*args):
            # Some Windows CLI sessions return a startup/handle error without
            # producing a result. Retry fresh local dry runs only in that case.
            report=work/"result.json"
            for _ in range(3):
                report.unlink(missing_ok=True)
                res=subprocess.run([str(studio),"--debug","2",*args],
                    cwd=work,capture_output=True,timeout=300,
                    creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
                if report.exists() or res.returncode not in (0xc0000005,0xc0000008):
                    break
            status=json.loads(report.read_bytes()) if report.is_file() else {}
            if res.returncode or status.get("return_code")!=0:
                raise RuntimeError((res.returncode,status.get("error_string"),p.name))
            return status
        result=cli("--curr-bed-type","Textured PEI Plate","--load-settings",
            "machine.json;process.json","--load-filaments","filament.json",
            "--arrange","0","--slice","1","--export-3mf","sliced.3mf","geometry.3mf")
        t=result["sliced_plates"][0]
        assert t["triangle_count"]==sum(len(m.faces) for _,m in parts),p.name
        assert result["wall_loops"]==p.walls
        assert abs(result["layer_height"]-float(p.height))<.001
        with ZipFile(work/"sliced.3mf") as z:
            proj=json.loads(z.read("Metadata/project_settings.config"))
            assert proj["printer_model"]=="Bambu Lab H2C" and proj["nozzle_diameter"]==["0.4","0.4"]
            assert proj["filament_type"]==(["TPU"] if p.tpu else ["PETG"]),proj["filament_type"]
            assert proj["enable_support"]==str(int(p.support))
            assert proj['sparse_infill_density']==str(p.infill)+'%'
            assert proj['curr_bed_type']=='Textured PEI Plate'
            info=ET.fromstring(z.read("Metadata/slice_info.config"))
            assert info.find(".//metadata[@key='outside']").get("value")=="false"
            layers=int(z.read("Metadata/plate_1.gcode")[:900].split(b"total layer number: ")[1].splitlines()[0])
            assert layers>0
        report=dict(plate=p.name,parts=len(parts),layer_mm=p.height,walls=p.walls,
                    fill_percent=p.infill,material=proj['filament_settings_id'][0],
                    support=('bed only tree' if p.name.startswith('03') else 'normal' if p.support else 'off'),
                    layers=layers,grams=round(sum(f['total_used_g'] for f in t['filaments']),1),
                    minutes=round(t['total_predication']/60),warning=t.get('warning_message',''))
        native=work/"project.3mf"
        strip_paths(work/"sliced.3mf",native)
        verify_geometry(parts,native,(165,160))
        # Ensure a native project actually reopens and slices without passing
        # external presets. Publish only verified, unsliced project archives.
        roundtrip=cli("--slice","1","--export-3mf","reopened.3mf",native.name)
        assert roundtrip['sliced_plates'][0]['triangle_count']==t['triangle_count']
        assert roundtrip['wall_loops']==p.walls
        (HERE/"H2C").mkdir(exist_ok=True)
        shutil.copyfile(native,HERE/"H2C"/p.filename)
        print(report,flush=True)
        return report


def run():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--studio",type=Path,help="Optional Bambu Studio executable to dry-slice with local H2C profiles")
    parser.add_argument("--only",nargs="+",help="Optional plate numbers to rebuild, e.g. 01 02")
    args=parser.parse_args()
    if args.studio:
        global PROFILES
        PROFILES=args.studio.parent/"resources"/"profiles"/"BBL"
    target=HERE/"Geometry"
    results=[]
    for plate in PLATES:
        if args.only and plate.name[:2] not in args.only: continue
        parts=layout(plate)
        print("Checking",plate.name,flush=True)
        make_geometry(parts,target/plate.filename)
        verify_geometry(parts,target/plate.filename,(90,90))
        if args.studio:
            results.append(slice_plate(args.studio.resolve(),plate,parts))
    if len(results)==len(PLATES):
        with (HERE/"H2C check.csv").open("w",encoding="utf8",newline="") as f:
            w=csv.DictWriter(f,list(results[0]))
            w.writeheader()
            w.writerows(results)


if __name__=="__main__":
    run()
