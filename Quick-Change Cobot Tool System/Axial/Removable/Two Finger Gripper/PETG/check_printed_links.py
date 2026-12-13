# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["numpy>=2", "scipy>=1.13", "trimesh>=4.4", "shapely>=2"]
# ///
"""Inspect the exported, bed-oriented STL files. All distances in millimetres."""
from pathlib import Path
from math import asin, degrees

import numpy as np
from shapely.affinity import rotate, translate
from shapely.geometry import Polygon
import trimesh

HERE=Path(__file__).resolve().parent


def read_mesh(path):
    mesh=trimesh.load_mesh(path)
    assert mesh.is_watertight and mesh.is_volume and mesh.body_count==1,path
    assert mesh.nondegenerate_faces().all() and mesh.unique_faces().all(),path
    assert abs(mesh.bounds[0,2])<1.e-4,path
    return mesh


def undersides(mesh):
    # Only flat, downward-facing surfaces. This indicator compares orientations
    # and cannot substitute for checking the toolpath layer by layer.
    flat=mesh.face_normals[:,2]<-.999999
    resting=flat & (mesh.triangles_center[:,2]<.001)
    return mesh.area_faces[resting].sum(),mesh.area_faces[flat & ~resting].sum()


def section(mesh):
    # Cut the extruded flanks clear of the first layer and any bore bevels.
    # The print rotation maps (X,Z) in the gripper to (X,-Z) on the plate.
    loops=mesh.section([0,0,1],[0,0,3.9]).discrete
    outer=max((Polygon(loop[:,:2]) for loop in loops),key=lambda p:p.area)
    assert outer.is_valid
    return outer


def check():
    parts={}
    for name in ("Left drive","Right driven","Outer link","Left jaw","Right jaw","Grip pad"):
        mesh=read_mesh(HERE/"STLs"/(name+".stl"))
        bed,overhead=undersides(mesh)
        print(name, "bed and overhead flats, mm^2", round(bed,2), round(overhead,2))
        if name.endswith("jaw"):
            assert 920<bed<935 and 20<overhead<21
            old=trimesh.load_mesh(HERE.parent/"Robust"/"STLs"/(name+".stl"))
            previous=undersides(old)[1]
            print("  Previous overhead",round(previous,2),"mm^2. Reduction",
                  round(100*(1-overhead/previous),1),"%")
        else:
            assert overhead<.01
        parts[name]=mesh

    drive,driven,idler=(section(parts[n]) for n in ("Left drive","Right driven","Outer link"))
    distances=[]
    for i in range(601):
        gap=i/10
        a=degrees(asin((gap/2-11.5)/48))
        left=translate(rotate(drive,-a,(0,0)),xoff=-18)
        right=translate(rotate(driven,a,(0,0)),xoff=18)
        outer_l=translate(rotate(idler,-a,(0,0)),xoff=-45.5)
        outer_r=translate(rotate(idler,a,(0,0)),xoff=45.5)
        pair=left.distance(right)
        outer=min(left.distance(outer_l),right.distance(outer_r))
        assert pair>.19 and outer>5,(gap,pair,outer)
        distances.append((pair,outer))
    print("601 openings. Minimum unloaded outline distances, mm",
          "gear pair",round(min(d[0] for d in distances),4),
          "gear to idler",round(min(d[1] for d in distances),4))


if __name__=="__main__":
    check()
