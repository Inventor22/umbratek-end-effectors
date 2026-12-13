# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["gmsh==4.15.2","numpy>=2","scipy==1.18.1","pypardiso"]
# ///
"""Compare assembled grippers at 23 mm gap in N, mm, MPa and radians."""
from pathlib import Path
import sys, csv, argparse
from hashlib import sha256
from functools import lru_cache

HERE = Path(__file__).resolve().parent
F2 = HERE.parents[1]/'PETG'/'FEA'
sys.path.insert(0, str(F2))
sys.dont_write_bytecode = True
from solve import np, PyPardisoSolver
from scipy.linalg import block_diag, null_space
import model
from mesh_parts import mesh, labels
from elastic import rigid, reduce_part

# The F3 parts are already positioned in the assembly frame.
labels.update(Deck=str(HERE.parent/'STEP'/'Anchored palm'),
              Yoke=str(HERE.parent/'STEP'/'Front yoke'))
BOLTS = (-45.5, -18., 18., 45.5)
BORE_RADIUS = 5.0
BEARING_Y = 12.15

def interfaces(name, p, surf):
    if name not in ('Deck','Yoke'):
        return model.ports(name,p,surf)
    deck = name == 'Deck'
    sets = model.ports('Palm' if deck else 'Bridge',p,surf)
    del sets['seat0'], sets['seat1']
    x,y,z = p.T
    surface = np.zeros(len(p),bool)
    surface[surf] = True
    for i,cx in enumerate(BOLTS):
        r = np.hypot(x-cx,y-17.5)
        seat = 58.7 if deck else 67.2
        # Annular bolt head and inscribed nut face, clear of the stem.
        ring = (np.abs(z-seat)<.003) & (r>=2.195) & (r<=(3.805 if deck else 3.505))
        sets['bolt'+str(i)] = ([cx,17.5,63.8], surface & ring)
    if not deck:
        bore = (abs(np.hypot(x+18,z-83)-BORE_RADIUS)<.01) & (y>=10.949) & (y<=14.151)
        sets['bearing'] = ([-18,BEARING_Y,83], surface & bore)
    return sets

@lru_cache(None)
def part(name,h):
    # F2 cache is only read when explicitly requested. A clean rebuild works
    # from STEP + Python sources without creating anything in the F2 folder.
    baseline = model.cache/f'{name}_{h}.npz'
    if args.reuse_f2 and name not in ('Deck','Yoke') and baseline.exists():
        with np.load(baseline) as f:
            return {key:f[key] for key in ('names','k','origins','checks')}
    if name.startswith('T_'):
        cad = F2/'Trial links'/({'T_Drive':'Drive','T_Driven':'Driven','T_Outer':'Idler'}[name]+'.step')
    else:
        cad = F2.parent/'STEP'/(labels[name]+'.step')
    parameters = str((BORE_RADIUS,BEARING_Y)) if name=='Yoke' else ''
    source = Path(__file__).read_bytes().split(b'def interfaces(')[1].split(b'@lru_cache')[0]
    key = sha256(cad.read_bytes()+source+parameters.encode()).hexdigest()[:12]
    local = HERE/'__pycache__'/f'{name}_{h}_{key}.npz'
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

def analyze(h,edition):
    f3 = edition.startswith('F3')
    nose = edition=='F3'
    bolted = f3 and edition!='F3 loose'
    prefix = '' if edition=='F2' else 'T_'
    pieces = [('Palm','Deck' if f3 else 'Palm'),('Bridge','Yoke' if f3 else 'Bridge'),
              ('Drive',prefix+'Drive'),('Driven',prefix+'Driven'),
              ('Outer L',prefix+'Outer'),('Outer R',prefix+'Outer'),('Jaw L','Jaw'),('Jaw R','Jaw')]
    blocks,port,idx = [],{},{}
    n = 0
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
        # Mirror X for left-hand parts but reflect rotations as axial vectors.
        if body.endswith(' L'): a = a*np.array([-1,1,1,1,-1,-1])[:,None]
        return a
    rows = list(q('Palm','base'))
    def hinge(a,b):
        rows.extend((a-b)[[0,1,2,3,5]])
    for i,link in enumerate(('Outer L','Driven','Outer R')):
        tag = 'shaft'+str(i)
        hinge(q(link,'lower'),q('Palm',tag))
        rows.extend(q('Bridge',tag)-q('Palm',tag))
    for side,link in [(' L','Drive'),(' R','Driven')]:
        hinge(q('Jaw'+side,'pin0'),q(link,'top'))
        hinge(q('Jaw'+side,'pin1'),q('Outer'+side,'top'))
    horn = q('Drive','lower')
    rows.extend(horn-q('Palm','case'))
    if bolted:
        for i in range(4):
            tag='bolt'+str(i)
            rows.extend(q('Bridge',tag)-q('Palm',tag))
    if nose:
        # A rigid stub reaches the bearing midplane. Only radial displacement
        # is continuous across the race. No Y thrust or angular coupling.
        arm = rigid(np.array([[0.,BEARING_Y-7.5,0.]])) @ q('Drive','nose')
        rows.extend((arm-q('Bridge','bearing')[:3])[[0,2]])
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
    assert np.max(abs(q('Palm','base')@R-np.array([
        [0,0,0,0,0,0],[0,-1,0,119.5,0,-11.5],[0,-1,0,119.5,0,11.5]]).T))<1e-4
    assert abs(lamb[-1,0]-48/(18*np.cos(phi)))<1e-5
    horn_load = horn@R
    assert abs(horn_load[4,0]-96)<1e-4
    energies = {b:np.sum(u[sl]*(K[sl,sl]@u[sl]),axis=0)/d for b,sl in idx.items()}
    assert np.max(abs(sum(energies.values())-1))<1e-6
    for j,case in enumerate(('Grip','Side R','Side L')):
        yield dict(mesh_mm=h,model=edition,load=case,displacement_mm_per_N=d[j],
                   stiffness_N_per_mm=1/d[j],horn_bending_Nmm=np.linalg.norm(horn_load[[3,5],j]),
                   extra_bearing_radial_N=np.linalg.norm(lamb[-3:-1,j]) if nose else 0.,
                   palm_energy_pct=100*energies['Palm'][j],yoke_energy_pct=100*energies['Bridge'][j],
                   links_energy_pct=100*sum(energies[b][j] for b in ('Drive','Driven','Outer L','Outer R')),
                   gear_normal_N=lamb[-1,j],horn_torque_Nmm=horn_load[4,j],residual=residual)

if __name__=='__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--reuse-f2',action='store_true',help='Use F2 caches from the same CAD and solver versions.')
    ap.add_argument('--prepare',choices=['Deck','Yoke'],help='Condense one new part only.')
    ap.add_argument('--sizes',type=float,nargs='+',default=[1.65,1.15,.85])
    args = ap.parse_args()
    output=[]
    for h in args.sizes:
        if args.prepare:
            part(args.prepare,h)
            continue
        for name in ['F2','F2 solid links','F3 loose','F3 bolts','F3']:
            rows = list(analyze(h,name))
            print(h,name,[round(float(row['displacement_mm_per_N']),6) for row in rows],flush=True)
            output.extend(rows)
    if output:
        with (HERE/'Compliance.csv').open('w',encoding='utf8',newline='') as stream:
            w = csv.DictWriter(stream,fieldnames=list(output[0]))
            w.writeheader()
            w.writerows(output)
