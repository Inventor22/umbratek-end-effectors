"""Interface definitions and component condensation for the seated F2 gripper."""
from pathlib import Path
import numpy as np
import sys
from mesh_parts import mesh,labels
from elastic import reduce_part
here=Path(__file__).resolve().parent
cache=here/'__pycache__'/'parts'
def ports(name,p,surf):
    role=name.removeprefix('T_')
    x,y,z=p.T
    surface=np.zeros(len(p),bool)
    surface[surf]=True
    a={}
    def put(key,o,where):
        a[key]=(o,where & surface)
    def cyl(cx,cz,r):
        return abs(np.hypot(x-cx,z-cz)-r)<.012
    if role in ('Drive','Driven','Outer'):
        axis={'Drive':-18,'Driven':18,'Outer':45.5}[role]
        put('top',[axis,4,131],cyl(axis,131,3.18))
        if role=='Drive':
            pilots=np.logical_or.reduce([cyl(axis+i,83+j,1.15)
                      for i,j in [(6,0),(-6,0),(0,6),(0,-6)]])
            put('lower',[axis,.5,83],pilots & (y<=3.501))
            put('nose',[axis,7.5,83],cyl(axis,83,2.5)&(y>6.9))
        else: put('lower',[axis,4,83],cyl(axis,83,3.18))
        if role!='Outer':
            # Facing working flanks near the pitch point at the saved gear phase.
            put('mesh',[0,4,83],(np.hypot(x-.39,z-81.93)<.78))
    elif role=='Jaw':
        for i,cx in enumerate([18,45.5]):
            put('pin'+str(i),[cx,4,131],cyl(cx,131,2.2))
        put('pad',[11.5,0,157],(abs(x-13.5)<.005)&(abs(y)<7.1)&(abs(z-157)<6.1))
    else:
        for i,cx in enumerate([-45.5,18,45.5]):
            put('shaft'+str(i),[cx,4,83],cyl(cx,83,2.175))
        for i,cx in enumerate([-43,43]):
            # Free connector patches in the floating case, coupled in the seat study.
            seat=10.5 if role=='Palm' else 10.9
            put('seat'+str(i),[cx,10.5,69],(abs(y-seat)<.002)&(np.hypot(x-cx,z-69)<3.15))
        if role=='Palm':
            put('base',[0,0,37.5],abs(z-37.5)<.01)
            # Stiff seated motor spanning the shelf and locating cheeks, no clip preload.
            pads=((abs(z-73)<.005)&(x>-27)&(x<6)&(y>-16)&(y<-3))
            walls=((abs(abs(x+10.5)-17.2)<.005)&(y>-19)&(y<-6)&(z>74)&(z<92))
            put('case',[-18,.5,83],pads|walls)
    return a

def condense(name,size,solver,refresh=False):
    f=cache/(name+'_'+str(size)+'.npz')
    if f.exists() and not refresh: return
    p,t,s,exact=mesh(name,size)
    ports0=ports(name,p,s)
    print('  ports',[(k,int(m.sum())) for k,(_,m) in ports0.items()],flush=True)
    a,k,checks=reduce_part(name,p,t,exact,ports0,solver)
    cache.mkdir(parents=True,exist_ok=True)
    np.savez(f,p=p,t=t,s=s,a=a,k=k,checks=checks,names=list(ports0),
             origins=[o for o,_ in ports0.values()],volume=exact)
