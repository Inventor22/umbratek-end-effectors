# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["gmsh==4.15.2","numpy>=2","scipy==1.18.1","pypardiso"]
# ///
"""F4 one-piece support, 23 mm gap. Units N, mm, radians and MPa."""
from pathlib import Path
import sys, csv, argparse
from hashlib import sha256
from functools import lru_cache

HERE = Path(__file__).resolve().parent
F2 = HERE.parents[1]/'PETG'/'FEA'
F3 = HERE.parents[1]/'Anchored'/'FEA'
sys.dont_write_bytecode = True
sys.path.insert(0,str(F2))
from solve import np, PyPardisoSolver
from scipy.linalg import block_diag, null_space
import model
from mesh_parts import mesh, labels
from elastic import rigid, reduce_part

# F4 STEP is in assembly coordinates. Other component meshes use the F2
# transforms and the reinforced 13.6 mm web solids used for F3.
labels['Frame'] = str(HERE.parent/'STEP'/'Integral cradle')
BEARING_Y = 12.15

def interfaces(name,p,surf):
    if name!='Frame':
        return model.ports(name,p,surf)
    sets = model.ports('Palm',p,surf)
    del sets['seat0'],sets['seat1']
    x,y,z = p.T
    surface = np.zeros(len(p),bool)
    surface[surf] = True
    # Each port is a single rigid through-shaft joining front and rear patches.
    # Taking the union here before reduction eliminates 18 redundant DOF.
    for i in range(3):
        key = 'shaft'+str(i)
        origin,mask = sets[key]
        rear = mask & (y>=-4.51) & (y<=.01)
        front = mask & (y>=7.99) & (y<=15.51)
        assert rear.sum()>10 and front.sum()>10
        print('  shaft',i,'rear/front nodes',rear.sum(),front.sum(),flush=True)
        sets[key] = (origin,rear|front)
    # Only the outer ring's nominal contact land is tied to the bearing.
    seat = (abs(np.hypot(x+18,z-83)-5)<.01) & (y>=10.149) & (y<=13.351)
    sets['bearing'] = ([-18,BEARING_Y,83],surface & seat)
    return sets

@lru_cache(None)
def part(name,h):
    # Optional read-only reuse of the F2 trials on the mesh sizes in its study.
    old = model.cache/f'{name}_{h}.npz'
    if args.reuse_f2 and name!='Frame' and old.exists():
        with np.load(old) as f:
            return {k:f[k] for k in ('names','k','origins','checks')}
    if name.startswith('T_'):
        path = F2/'Trial links'/({'T_Drive':'Drive','T_Driven':'Driven','T_Outer':'Idler'}[name]+'.step')
    else:
        path = F2.parent/'STEP'/(labels[name]+'.step')
    key = sha256(path.read_bytes())
    for script in [Path(__file__),F2/'elastic.py',F2/'mesh_parts.py',F2/'model.py']:
        key.update(script.read_bytes())
    local = HERE/'__pycache__'/f'{name}_{h}_{key.hexdigest()[:12]}.npz'
    if local.exists():
        with np.load(local) as f: return dict(f)
    p,t,s,v = mesh(name,h)
    sets = interfaces(name,p,s)
    for tag,(o,mask) in sets.items():
        r = p[mask]
        print(name,tag,len(r),np.round([r.min(0),r.max(0)],2).tolist(),flush=True)
    _,k,checks = reduce_part(name,p,t,v,sets,PyPardisoSolver)
    data = dict(names=np.array(list(sets)),k=k,origins=np.array([o for o,m in sets.values()]),
                checks=checks,nodes=len(p),tets=len(t))
    local.parent.mkdir(exist_ok=True)
    np.savez(local,**data)
    return data

def analyze(h,nose):
    pieces = [('Frame','Frame'),('Drive','T_Drive'),('Driven','T_Driven'),
              ('Outer L','T_Outer'),('Outer R','T_Outer'),('Jaw L','Jaw'),('Jaw R','Jaw')]
    blocks,port,idx = [],{},{}
    n=0
    for body,name in pieces:
        d = part(name,h)
        idx[body] = slice(n,n+len(d['k']))
        blocks.append(d['k'])
        for label in d['names']:
            port[body,label] = n
            n += 6
    K = block_diag(*blocks)
    eye = np.eye(n)
    def q(body,key):
        j = port[body,key]
        a = eye[j:j+6]
        if body.endswith(' L'):
            # Translation is a polar vector. Rotation is axial.
            a = a*np.array([-1,1,1,1,-1,-1])[:,None]
        return a
    rows = list(q('Frame','base'))
    def hinge(a,b):
        rows.extend((a-b)[[0,1,2,3,5]])
    for i,link in enumerate(('Outer L','Driven','Outer R')):
        hinge(q(link,'lower'),q('Frame','shaft'+str(i)))
    for side,link in [(' L','Drive'),(' R','Driven')]:
        hinge(q('Jaw'+side,'pin0'),q(link,'top'))
        hinge(q('Jaw'+side,'pin1'),q('Outer'+side,'top'))
    horn = q('Drive','lower')
    rows.extend(horn-q('Frame','case'))
    if nose:
        # Rigid dowel from front rim of drive bore to bearing midplane.
        # Only X and Z displacements are coupled. No thrust or angular restraint.
        journal = rigid(np.array([[0.,BEARING_Y-7.5,0.]])) @ q('Drive','nose')
        rows.extend((journal-q('Frame','bearing')[:3])[[0,2]])
    phi = np.deg2rad(20)
    normal = np.array([np.sin(phi),0,-np.cos(phi)])
    rows.append(normal@(q('Driven','mesh')-q('Drive','mesh'))[:3])
    C = np.array(rows)
    A = null_space(C)
    assert A.shape[1]==n-len(C)
    left,right = q('Jaw L','pad'),q('Jaw R','pad')
    f = np.column_stack((right[0]-left[0],right[1],left[1]))
    kr = A.T@K@A
    assert np.linalg.eigvalsh(kr).min()>0
    u = A@np.linalg.solve(kr,A.T@f)
    d = np.diag(f.T@u)
    R = K@u-f
    lamb = np.linalg.lstsq(C.T,R,rcond=None)[0]
    residual = np.abs(C.T@lamb-R).max()
    assert residual<1e-5 and abs(C@u).max()<1e-8
    assert np.max(abs(q('Frame','base')@R-np.array([
        [0,0,0,0,0,0],[0,-1,0,119.5,0,-11.5],[0,-1,0,119.5,0,11.5]]).T))<1e-4
    assert abs(lamb[-1,0]-48/(18*np.cos(phi)))<1e-5
    horn_load = horn@R
    assert abs(horn_load[4,0]-96)<1e-4
    energies = {b:np.sum(u[sl]*(K[sl,sl]@u[sl]),axis=0)/d for b,sl in idx.items()}
    assert np.max(abs(sum(energies.values())-1))<1e-6
    for j,case in enumerate(('Grip','Side R','Side L')):
        yield dict(mesh_mm=h,model='F4' if nose else 'F4 no bearing',load=case,
                   displacement_mm_per_N=d[j],stiffness_N_per_mm=1/d[j],
                   horn_bending_Nmm=np.linalg.norm(horn_load[[3,5],j]),
                   extra_bearing_radial_N=np.linalg.norm(lamb[-3:-1,j]) if nose else 0.,
                   frame_energy_pct=100*energies['Frame'][j],
                   links_energy_pct=100*sum(energies[b][j] for b in ('Drive','Driven','Outer L','Outer R')),
                   gear_normal_N=lamb[-1,j],horn_torque_Nmm=horn_load[4,j],residual=residual)

def reference(h):
    # F3 includes the F2 reference solved under the same conditions.
    with (F3/'Compliance.csv').open(encoding='utf8',newline='') as stream:
        for r in csv.DictReader(stream):
            if float(r['mesh_mm'])!=h or r['model'] not in ('F2','F3'): continue
            r['frame_energy_pct'] = float(r.pop('palm_energy_pct'))+float(r.pop('yoke_energy_pct'))
            yield r

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--reuse-f2',action='store_true',help='Read unchanged F2 linkage and jaw caches.')
    ap.add_argument('--sizes',type=float,nargs='+',default=[1.65,1.15,.85])
    args=ap.parse_args()
    output=[]
    for h in args.sizes:
        rows = list(reference(h))
        assert len(rows)==6, 'Choose a matching F3 mesh size, 1.65, 1.15 or 0.85.'
        for nose in (False,True):
            rows.extend(analyze(h,nose))
        for row in rows:
            print(h,row['model'],row['load'],round(float(row['displacement_mm_per_N']),7),
                  'horn',round(float(row['horn_bending_Nmm']),4),flush=True)
        output.extend(rows)
        with (HERE/'Compliance.csv').open('w',encoding='utf8',newline='') as stream:
            w = csv.DictWriter(stream,fieldnames=list(output[-1]))
            w.writeheader()
            w.writerows(output)
