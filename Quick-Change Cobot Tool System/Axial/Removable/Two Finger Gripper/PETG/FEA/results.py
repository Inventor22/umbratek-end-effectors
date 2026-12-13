"""Generate quantitative tables and optional surface fields for ParaView."""
from assembly import *
def cases(h):
    return {n:build(h,**opts) for n,opts in [
        ('F2',{}),('Solid links',dict(trial=True)),
        ('Plate omitted',dict(plate=False)),('Fixed seats',dict(seat=True)),
        ('Solid + fixed seats',dict(seat=True,trial=True)),('Outboard',dict(nose=True)),
        ('Tilt sensitivity',dict(tilt=10000)),('Tilt + outboard',dict(tilt=10000,nose=True)),
        ('Solid + fixed + outboard',dict(trial=True,seat=True,nose=True))]}
def percentile(x,v,q):
    ids=np.argsort(x)
    return x[ids[(np.cumsum(v[ids])>=q*v.sum()).argmax()]]
def field(r,part,j):
    d,ix=r['parts'][part]
    u=(d['a']@r['u'][ix,j]).reshape(-1,3)
    p,t=d['p'],d['t']
    mirror=part.endswith(' L')
    if mirror: p=p*[-1,1,1]; u=u*[-1,1,1]; t=t[:,[0,1,3,2]]
    vol,vm,work=stress(p,t,u)
    assert abs(work.sum()-r['energies'][part][j])<1e-7
    return p,t,d['s'],u,vol,vm,work

def weighted_patch(xyz,val,radius=3.):
    # Center of mass of the most energetic local neighbourhood, on a 2 mm grid.
    from scipy.ndimage import convolve
    lo=xyz.min(0)-1
    idx=np.int32((xyz-lo)/2)
    w=np.zeros(idx.max(0)+1)
    np.add.at(w,tuple(idx.T),val)
    k=np.indices((5,)*3)-2
    smoothed=convolve(w,(np.linalg.norm(k,axis=0)*2<=radius).astype(float),mode='constant')
    center=lo+2*np.array(np.unravel_index(smoothed.argmax(),w.shape))+1
    mask=np.linalg.norm(xyz-center,axis=1)<radius+1
    return np.average(xyz[mask],axis=0,weights=val[mask])
def csvout(name,rows):
    with (OUT/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,list(rows[0]))
        w.writeheader()
        w.writerows(rows)
loads=['Squeeze','Side R','Side L']
def tables(sizes):
    comp=[]; parts=[]; checks=[]
    for h in sizes:
        variants=cases(h)
        for name,r in variants.items():
            d=r['disp']
            row=dict(mesh_mm=h,model=name,gap_mm_per_N=d[0],right_mm_per_N=d[1],left_mm_per_N=d[2],
                     gap_N_per_mm=1/d[0],right_N_per_mm=1/d[1],left_N_per_mm=1/d[2],
                     mesh_N=r['gear'][0],horn_torque_Nmm=r['case'][4,0],equilibrium_residual=r['err'])
            for i,tag in enumerate(['grip','side_right','side_left']):
                row[tag+'_horn_radial_N']=np.linalg.norm(r['case'][[0,2],i])
                row[tag+'_horn_moment_Nmm']=np.linalg.norm(r['case'][[3,5],i])
                row[tag+'_outboard_reaction_N']=0 if r['nose'] is None else np.linalg.norm(r['nose'][:,i])
            comp.append(row)
            print(h,name,' / '.join('%.4f'%b for b in d),flush=True)
            if h!=sizes[-1] or name not in ('F2','Solid links','Solid + fixed seats'):continue
            for part,(val,ix) in r['parts'].items():
                if name in ('F2','Solid links'):
                    checks.append(dict(model=name,part=part,nodes=len(val['p']),tets=len(val['t']),
                        CAD_mm3=val['volume'],signed_volume_error=val['checks'][3],internal_residual=val['checks'][0],
                        symmetry_error=val['checks'][1],rigid_patch_error=val['checks'][2]))
                for j,load in enumerate(loads):
                    p,t,s,u,v,vm,energy=field(r,part,j)
                    share=energy.sum()*200/d[j]
                    hot=weighted_patch(p[t].mean(axis=1),energy)
                    p99=percentile(vm,v,.99)
                    parts.append(dict(model=name,load=load,part=part,energy_percent=share,volume_p99_VM_MPa=p99,
                        peak_VM_MPa=vm.max(),hot_x=hot[0],hot_y=hot[1],hot_z=hot[2],
                        max_displacement_mm=np.max(np.linalg.norm(u,axis=1))))
                    if name=='F2' and share>1:
                        print(load,part,round(share,1),'% p99',round(p99,3),'peak',round(vm.max(),2),hot.round(1))
    csvout('Compliance',comp); csvout('Regions',parts); csvout('Checks',checks)
if __name__=='__main__':
    import sys
    tables(list(map(float,sys.argv[1:])) or [1.65,1.15,.85])
