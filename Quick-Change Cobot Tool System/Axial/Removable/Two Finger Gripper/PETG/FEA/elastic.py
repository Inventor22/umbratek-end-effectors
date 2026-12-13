"""Small-strain constant-strain tetrahedra and rigid-interface static condensation."""
import numpy as np
import scipy.sparse as sp
E=1810.
NU=.35
L=E*NU/((1+NU)*(1-2*NU))
MU=E/(2*(1+NU))

def shape(p,t):
    d=p[t[:,1:]]-p[t[:,0,None]]
    vol=np.linalg.det(d)/6
    assert vol.min()>1.e-12
    a=np.linalg.inv(d).transpose(0,2,1)
    return vol,np.concatenate((-a.sum(axis=1,keepdims=True),a),axis=1)

def stiffness(p,t,v,g):
    size=len(p)*3
    dof=(t[:,:,None]*3+np.arange(3,dtype=np.int32)).reshape(-1,12)
    k=sp.csr_matrix((size,size))
    # K_ia,jb = V [lambda g_ia g_jb + mu (g_ib g_ja + delta_ab g_i dot g_j)]
    for i in range(0,len(t),32000):
        sl=slice(i,i+32000)
        a=g[sl]
        ij=dof[sl]
        A=np.einsum('nia,njb->niajb',a,a)
        B=L*A + MU*A.transpose(0,1,4,3,2)
        c=MU*(a@a.transpose(0,2,1))
        for j in range(3): B[:,:,j,:,j]+=c
        values=B.reshape(-1,12,12)*v[sl,None,None]
        k+=sp.coo_matrix((values.ravel(),(ij.repeat(12,axis=1).ravel(),
            np.tile(ij,(1,12)).ravel())),shape=(size,size)).tocsr()
    return k

def rigid(d):
    # displacement at nodes = translation + rotation cross (node - origin)
    a=np.zeros((len(d),3,6))
    x,y,z=d.T
    a[:,:,:3]=np.eye(3)
    a[:,0,4],a[:,0,5]=z,-y
    a[:,1,3],a[:,1,5]=-z,x
    a[:,2,3],a[:,2,4]=y,-x
    return a.reshape(-1,6)

def reduce_part(name,p,t,exact,ports,solver):
    v,g=shape(p,t)
    assert abs(v.sum()/exact-1)<.025,(name,v.sum(),exact)
    k=stiffness(p,t,v,g)
    d=6*len(ports)
    A=np.zeros((len(p)*3,d))
    assigned=np.zeros(len(p),bool)
    for i,(s,(o,mask)) in enumerate(ports.items()):
        assert mask.sum()>=4 and not assigned[mask].any(),(name,s,mask.sum())
        r=rigid(p[mask]-o)
        assert np.linalg.matrix_rank(r)==6,(name,s)
        A[np.repeat(mask,3),6*i:6*i+6]=r
        assigned|=mask
    exterior=np.flatnonzero(assigned.repeat(3))
    free=np.flatnonzero(~assigned.repeat(3))
    fixed=A[exterior]
    rhs=k[:,exterior]@fixed
    # MKL PARDISO mtype=11. Use full CSR and solve all port responses together.
    s=solver()
    interior=k[free][:,free].tocsr()
    interior.sort_indices()
    A[free]=s.solve(interior,-rhs[free])
    s.free_memory(everything=True)
    reactions=k@A
    res=np.abs(reactions[free]).max()/np.abs(reactions[exterior]).max()
    kc=fixed.T@reactions[exterior]
    sym=np.max(np.abs(kc-kc.T))/np.max(abs(kc))
    kc=(kc+kc.T)*.5
    rb=np.vstack([rigid(np.array(o)[None,:]).tolist()+np.eye(6)[3:].tolist()
                  for o,_ in ports.values()])
    err=np.max(abs(A@rb-rigid(p)))
    assert res<1e-7 and sym<1e-7 and err<1.e-5,(name,res,sym,err)
    print('  relative residual %.2g, rigid patch error %.2g, CAD volume mismatch %.2f%%'%
          (res,err,100*(v.sum()/exact-1)),flush=True)
    return A,kc,np.array([res,sym,err,v.sum()/exact-1])

def stress(p,t,u):
    v,g=shape(p,t)
    grad=np.einsum('nia,nib->nab',u[t],g)
    s=MU*(grad+grad.transpose(0,2,1))
    for i in range(3): s[:,i,i]+=L*np.trace(grad,axis1=1,axis2=2)
    dev=s-np.eye(3)*np.trace(s,axis1=1,axis2=2)[:,None,None]/3
    vm=np.sqrt(1.5*(dev*dev).sum(axis=(1,2)))
    return v,vm,v*(s*grad).sum(axis=(1,2))*.5
