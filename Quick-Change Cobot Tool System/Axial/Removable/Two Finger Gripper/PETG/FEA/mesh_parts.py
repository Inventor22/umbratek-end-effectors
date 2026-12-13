"""Conforming Gmsh tetrahedra. Map print-ready/part STEP back to the 23 mm pose."""
import numpy as np
import gmsh
from pathlib import Path
here=Path(__file__).resolve().parent
labels=dict(Drive="Left drive",Driven="Right driven",Outer="Outer link",
            Jaw="Right jaw",Palm="Servo palm",Bridge="Front bridge")
def mesh(name,h):
    trial=name.startswith('T_')
    key=name.removeprefix('T_')
    f=(here/'Trial links'/((key if key!='Outer' else 'Idler')+'.step') if trial
       else here.parent/'STEP'/(labels[key]+'.step'))
    gmsh.initialize([],readConfigFiles=False)
    try:
        for k,v in [('General.Terminal',0),('General.NumThreads',3),
                    ('Mesh.MeshSizeMax',h),('Mesh.MeshSizeMin',.48*h),
                    ('Mesh.MeshSizeFromCurvature',12), ('Mesh.MeshSizeExtendFromBoundary',0),
                    ('Mesh.ElementOrder',1),('Mesh.Optimize',1),('Mesh.RandomSeed',1)]:
            gmsh.option.setNumber(k,v)
        gmsh.model.add(name)
        gmsh.model.occ.importShapes(str(f))
        gmsh.model.occ.synchronize()
        assert len(gmsh.model.getEntities(3))==1
        exact=gmsh.model.occ.getMass(*gmsh.model.getEntities(3)[0])
        m=gmsh.model.mesh
        m.generate(3)
        tags,xyz,_=m.getNodes()
        lookup=np.zeros(tags.max()+1,dtype=np.int32)
        lookup[tags]=np.arange(len(tags))
        t=lookup[m.getElementsByType(4)[1]].reshape(-1,4)
        surf=lookup[m.getElementsByType(2)[1]].reshape(-1,3)
        p=xyz.reshape(-1,3)
    finally:
        gmsh.finalize()
    assert np.unique(t).size==len(p) and len(surf)
    x,y,z=p.T
    if key in ('Drive','Driven','Outer'):
        if not trial: p=np.array([x,z+.5,-y]).T
        p=p+np.array([{'Drive':-18,'Driven':18,'Outer':45.5}[key],0,83])
    elif key=='Jaw':
        p=np.array([z+13.5,y,131-x]).T
    print(name,len(p),len(t),np.round([p.min(0),p.max(0)],2).tolist(),round(exact,1),flush=True)
    return np.ascontiguousarray(p),t,surf,exact

if __name__=='__main__':
    for key in [*labels,'T_Drive','T_Driven','T_Outer']:mesh(key,1.65)
