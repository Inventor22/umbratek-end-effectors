"""Component-mode static solve. Condensed K exact for the chosen rigid interfaces."""
import numpy as np
from scipy.linalg import block_diag,null_space
from elastic import rigid,stress
from model import cache
import csv
from pathlib import Path
from functools import lru_cache
OUT=Path(__file__).resolve().parent
@lru_cache(None)
def component(name,h):
    with np.load(cache/(name+'_'+str(h)+'.npz')) as z:
        return dict(z)
def build(h,trial=False,seat=False,plate=True,nose=False,tilt=None):
    parts={}
    port={}
    keys=[]
    n=0
    for part,tag in [('Palm','Palm'),('Bridge','Bridge'),('Drive','Drive'),('Driven','Driven'),
                     ('Outer L','Outer'),('Outer R','Outer'),('Jaw L','Jaw'),('Jaw R','Jaw')]:
        if not plate and part=='Bridge': continue
        f=('T_' if trial and tag in ['Drive','Driven','Outer'] else '')+tag
        d=component(f,h)
        ix=slice(n,n+len(d['k']))
        parts[part]=(d,ix)
        for joint in d['names']:
            port[part,joint]=n
            n+=6
        keys.append(d['k'])
    k=block_diag(*keys)
    identity=np.eye(n)
    def q(part,joint):
        j=port[part,joint]
        a=identity[j:j+6]
        # Reflect polar displacements and axial rotations separately on left parts.
        if part.endswith(' L'): a=a*np.array([-1,1,1,1,-1,-1])[:,None]
        return a
    rows=[]
    def tie(a,b=0,rotation=True):
        diff=a-b
        rows.extend(diff if rotation else diff[[0,1,2,3,5]])
    tie(q('Palm','base'))
    for i,link in enumerate(('Outer L','Driven','Outer R')):
        shaft='shaft'+str(i)
        tie(q(link,'lower'),q('Palm',shaft),False)
        if plate: tie(q('Bridge',shaft),q('Palm',shaft))
    if seat:
        for i in range(2):
            tie(q('Palm','seat'+str(i)),q('Bridge','seat'+str(i)))
    for side,link in [(' L','Drive'),(' R','Driven')]:
        tie(q('Jaw'+side,'pin0'),q(link,'top'),False)
        tie(q('Jaw'+side,'pin1'),q('Outer'+side,'top'),False)
    motor=q('Palm','case')
    horn=q('Drive','lower')
    rel=horn-motor
    spring=np.zeros_like(k)
    if tilt is None: tie(rel)
    else:
        # Same motor centre and locked command, finite angular stiffness about X,Z.
        tie(rel[[0,1,2,4]])
        spring=tilt*(rel[[3,5]].T@rel[[3,5]])
        k+=spring
    if nose:
        # Ideal radial bearing at outer end of drive, relative to rigid motor case.
        tie((q('Drive','nose')[:3]-rigid(np.array([[0.,7.,0.]]))@motor)[[0,2]])
    # Engaged frictionless flank with 20-degree line of action through pitch point.
    phi=np.deg2rad(20)
    normal=np.array([np.sin(phi),0,-np.cos(phi)])
    contact=normal@(q('Driven','mesh')-q('Drive','mesh'))[:3]
    rows.append(contact)
    c=np.array(rows)
    a=null_space(c)
    assert a.shape[1]==len(k)-len(c)
    left=q('Jaw L','pad')
    right=q('Jaw R','pad')
    f=np.column_stack((right[0]-left[0],right[1],left[1]))
    ka=a.T@k@a
    assert np.linalg.eigvalsh(ka).min()>0
    u=a@np.linalg.solve(ka,a.T@f)
    reactions=k@u-f
    multipliers=np.linalg.lstsq(c.T,reactions,rcond=None)[0]
    err=np.abs(c.T@multipliers-reactions).max()
    assert err<1e-5 and abs(c@u).max()<1e-8,(err,abs(c@u).max())
    case_forces=horn@(k-spring)@u
    base=q('Palm','base')@reactions
    # Entire grip must be self-equilibrating. A +Y pad load is 119.5 above the foot.
    assert abs(base[:,0]).max()<1e-4,base
    assert abs(base[:,1]-[0,-1,0,119.5,0,-11.5]).max()<1e-4,base
    assert abs(base[:,2]-[0,-1,0,119.5,0,11.5]).max()<1e-4,base
    assert abs(multipliers[-1,0]-48/18/np.cos(phi))<1e-5,multipliers[-1]
    if not nose: assert abs(case_forces[4,0]-96)<1e-4,case_forces
    energies={part:.5*((d['k']@u[ix])*u[ix]).sum(axis=0) for part,(d,ix) in parts.items()}
    energies['Servo tilt']=.5*((spring@u)*u).sum(axis=0)
    disp=np.diag(f.T@u)
    assert max(abs(sum(energies.values())-.5*disp))<1e-7
    return dict(parts=parts,energies=energies,u=u,disp=disp,case=case_forces,base=base,
                gear=multipliers[-1],nose=multipliers[-3:-1] if nose else None,
                err=err,left=left@u,right=right@u)
if __name__=='__main__':
    import sys
    r=build(float(sys.argv[1]))
    print(r['disp'],r['case'],r['gear'],r['energies'])
