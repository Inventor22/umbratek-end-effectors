# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0", "pyvista>=0.47", "numpy", "pillow>=10"]
# ///
"""Animate every component as a rigid body about its own pivot."""
from math import cos, sin, pi, radians
import argparse
import sys
import numpy as np
import pyvista as pv
from PIL import Image, ImageDraw
import gripper as g
sys.path.insert(0,str(g.HERE.parents[3]/"Pen Holder"))
from render_pen_holder import font, to_polydata

cli=argparse.ArgumentParser(description=__doc__)
options=cli.add_mutually_exclusive_group()
options.add_argument("--integrated",action="store_true",help="use the one-piece palm")
options.add_argument("--robust",action="store_true",help="use the wide key and reinforced jaws")
options.add_argument("--compact",action="store_true",help="use the horizontal ROBOTIS servo")
options.add_argument("--enclosed",action="store_true",help="use the round internal power board and bridge")
options.add_argument("--fixed-hub",action="store_true",help="use arm-side conversion and plug-in palm")
options.add_argument("--petg",action="store_true",help="use PETG carrier and matched hub")
args=cli.parse_args()
integrated=args.integrated
if args.petg:
    import petg
    import petg_hub
    hub,out=petg.HUB,petg.OUT
    fixed=[*petg_hub.hub(),*petg.drive(),*petg.f.cable()]
    moving=petg.moving
    title="PETG   /   XL330"
elif args.fixed_hub:
    import fixed_hub as fixed_model
    hub,out=fixed_model.HUB,fixed_model.OUT
    fixed=[*fixed_model.hub(),*fixed_model.drive(),*fixed_model.cable()]
    moving=fixed_model.moving
    title="FIXED HUB   /   XL330"
elif args.enclosed:
    import enclosed
    hub,out=enclosed.HUB,enclosed.OUT
    fixed=[*enclosed.wrist(),*enclosed.cartridge(),*enclosed.upper()]
    moving=enclosed.moving
    title="ENCLOSED   /   XL330"
elif args.compact:
    import compact
    hub,out=compact.HUB,compact.OUT
    fixed=[*compact.wrist(),*compact.structure(),*compact.drive()]
    moving=compact.moving
    title="COMPACT   /   XL330"
elif args.robust:
    import robust
    hub,out=robust.HUB,robust.OUT
    fixed=[*robust.wrist(),*robust.structure(),*robust.drive()]
    moving=robust.moving
    title="WIDE LOCK"
else:
    hub=g.HUB-(g.DROP if integrated else 0)
    out=g.HERE/"Integrated" if integrated else g.HERE
    fixed=[*g.wrist(integrated),*g.fixed(integrated)]
    moving=lambda gap:g.rotating(gap,integrated)
    title="INTEGRATED PALM" if integrated else "FOUR-BAR MOTION"
out.mkdir(exist_ok=True)

paper="#f3f6f8"
pl=pv.Plotter(off_screen=True,window_size=(1280,1280),lighting="none")
pl.set_background(paper)
for point,strength in [((-100,320,370),.89),((240,90,140),.50),((-150,-250,240),.45),((20,20,-140),.20)]:
    pl.add_light(pv.Light(position=point,focal_point=(0,0,80),intensity=strength,light_type="scene light"))
target_z=80-(g.HUB-hub)/2
camera=(-165,405,target_z+72) if (args.compact or args.enclosed) else (-72,450,target_z+57)
if args.fixed_hub or args.petg:
    camera=(195,-409,target_z+78)
pl.camera_position=[camera,(0,0,target_z),(0,0,1)]
pl.enable_parallel_projection()
pl.camera.parallel_scale=105 if (args.enclosed or args.fixed_hub or args.petg) else 97

def add(obj,color):
    try:
        mesh,_=to_polydata(obj)
    except AttributeError as exc:
        if "NbNodes" not in str(exc):
            raise
        # OCCT can leave a tiny seam on imported STEP surfaces without a
        # per-face triangulation. Use its whole-shape STL mesher for display.
        from tempfile import TemporaryDirectory
        from pathlib import Path
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/"view.stl"
            g.export_stl(obj,path,tolerance=.005,angular_tolerance=.1)
            mesh=pv.read(str(path))
            assert mesh.n_cells and abs(mesh.volume-obj.volume)<obj.volume*.01
            mesh=mesh.compute_normals(split_vertices=True,feature_angle=40)
    return pl.add_mesh(mesh,color=color,ambient=.23,diffuse=.77,specular=.17,
                       specular_power=27,reset_camera=False)


def transform(label,gap):
    # At the neutral 23 mm gap the links are vertical.
    a=radians(g.theta(gap))
    matrix=np.eye(4)
    sign=1 if label.startswith("Right") else -1
    if label.endswith(("finger","pad","screw","bush")):
        matrix[:3,3]=[sign*g.LINK*sin(a),0,g.LINK*(cos(a)-1)]
    else:
        angle=a*sign
        matrix[0,0]=matrix[2,2]=cos(angle)
        matrix[0,2]=sin(angle)
        matrix[2,0]=-sin(angle)
        centre=np.array([sign*(g.OUTER if label.endswith("Idler") else g.PIVOT),0,hub])
        matrix[:3,3]=centre-matrix[:3,:3]@centre
    return matrix


for _,part,col in fixed:
    add(part,col)
actors={name:add(part,col) for name,part,col in moving(2*(g.PIVOT-g.OFFSET))}
imgs=[]
for i in range(27):
    gap=30*(1+cos(pi*i/26))
    for name,actor in actors.items():
        actor.user_matrix=transform(name,gap)
    pl.reset_camera_clipping_range()
    pl.render()
    sheet=Image.new("RGB",(1280,1490),paper)
    sheet.paste(Image.fromarray(pl.screenshot(return_img=True)),(0,103))
    d=ImageDraw.Draw(sheet)
    d.text((56,38),"UTRA   /   PARALLEL 60",font=font(38,True),fill=g.INK)
    d.text((1224,38),title,font=font(31,True),fill="#127566",anchor="ra")
    d.text((56,1386),f"Opening   {gap:04.1f} mm",font=font(43,True),fill=g.INK)
    z=hub+g.LINK*cos(radians(g.theta(gap)))+26
    d.text((1224,1390),f"Pad centre   Z {z:05.1f} mm",font=font(39),fill=g.INK,anchor="ra")
    imgs.append(sheet.resize((640,745),Image.Resampling.LANCZOS))
pl.close()
pal=Image.fromarray(np.vstack([np.asarray(i)[::6,::6] for i in imgs])).quantize(256)
imgs=[i.quantize(palette=pal,dither=Image.Dither.NONE) for i in imgs]
imgs+=imgs[-2:0:-1]
imgs[0].save(out/"Linkage.gif",append_images=imgs[1:],save_all=True,loop=0,
             optimize=False,duration=[1000 if n in (0,26) else 65 for n in range(len(imgs))])
