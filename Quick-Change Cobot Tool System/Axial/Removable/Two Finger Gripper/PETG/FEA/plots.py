"""Engineering figures from the solved surface mesh, with consistent scales."""
from results import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import LinearSegmentedColormap,Normalize
from matplotlib import cm
import meshio
ink='#102f44'
grey='#4d6676'
paper='#f7f9fa'
cmap=LinearSegmentedColormap.from_list('petg',['#142b46','#195676','#15898c','#55b99f','#f1de82','#f89c4d','#dc472e','#931d36'])
norm=Normalize(0,.48,clip=True)
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,
                     'xtick.color':grey,'ytick.color':grey,'axes.edgecolor':'#bfcdd5'})
def fields(r,part,j):
    p,t,s,u,v,vm,energy=field(r,part,j)
    # Volume-weighted nodal average for visualisation only.
    w=np.bincount(t.ravel(),weights=np.repeat(v,4))
    vals=np.bincount(t.ravel(),weights=np.repeat(v*vm,4))/w
    return p,s,u,vals

def maps(h,variants):
    fig=plt.figure(figsize=(14.8,8.35),facecolor=paper)
    fig.text(.036,.934,'Parallel 60   /   Where the printed parts flex',size=22,weight='bold')
    fig.text(.037,.89,'F2    •    23 mm opening    •    Linear static analysis    •    Stress on the undeformed surface, viewed from the front',size=11,color=grey)
    r=variants['F2']
    pointdata={}; cells=[]; coords=[]; parts=[]; start=0
    for j,(title,tag) in enumerate([('01   Grip','1 N outward at each pad'),('02   Driven side','1 N sideways at the right pad'),('03   Servo side','1 N sideways at the left pad')]):
        x0=.035+.321*j
        fig.text(x0,.822,title,size=15,weight='bold')
        fig.text(x0,.784,tag,size=11,color=grey)
        ax=fig.add_axes([x0,.251,.292,.505])
        ax.set(xlim=(-63,63),ylim=(33,179),aspect='equal')
        ax.axis('off')
        for idx,(part,(d,ix)) in enumerate(r['parts'].items()):
            p,s,u,vals=fields(r,part,j)
            if j==0:
                ids,inv=np.unique(s,return_inverse=True)
                coords.append(p[ids].astype('f4'))
                cells.append(inv.reshape(-1,3)+start)
                start+=len(ids)
                parts.extend([idx+1]*len(s))
            else: ids=np.unique(s)
            pointdata.setdefault('VM_MPa_'+['grip','right','left'][j],[]).append(vals[ids].astype('f4'))
            pointdata.setdefault('Displacement_mm_'+['grip','right','left'][j],[]).append(u[ids].astype('f4'))
            # Select outward +Y faces. Mirrored instances reverse winding.
            sign=-1 if part.endswith(' L') else 1
            normals=np.cross(p[s[:,1]]-p[s[:,0]],p[s[:,2]]-p[s[:,0]])
            surf=s[normals[:,1]*sign>1e-10]
            depth=p[surf,1].mean(1)
            order=np.argsort(depth)
            block=(p[surf[order]][:,:,[0,2]],cmap(norm(vals[surf[order]].mean(1))))
            if part=='Palm': frame=[block]
            elif part=='Bridge': bridge=block
            else: frame.append(block)
        frame.append(bridge)
        for xy,col in frame:
            ax.add_collection(PolyCollection(xy,facecolors=col,edgecolors='face',linewidths=.15,antialiased=False))
        if j==0:
            for sign in [-1,1]:
                ax.annotate('',(sign*28,157),(sign*6,157),arrowprops=dict(arrowstyle='-|>',lw=2.4,color='#f89838',mutation_scale=17))
        else:
            xx=[0,12,-12][j]
            ax.scatter([xx],[157],s=111,facecolor='white',edgecolor='#e47b28',lw=1.6,zorder=5)
            ax.scatter([xx],[157],s=16,color='#e47b28',zorder=6)
        fig.text(x0,.216,'%.3f mm'%r['disp'][j],fontsize=17,weight='bold')
        fig.text(x0,.177,['Total increase in gap','Travel of the right pad','Travel of the left pad'][j],fontsize=10,color=grey)
    fig.text(.036,.104,'von Mises stress  /  MPa',size=10.5,weight='bold')
    cax=fig.add_axes([.234,.105,.41,.014])
    cb=fig.colorbar(cm.ScalarMappable(norm=norm,cmap=cmap),cax=cax,orientation='horizontal',ticks=[0,.08,.16,.24,.32,.4,.48],extend='max')
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=8,length=2)
    fig.text(.68,.1,'Surface averages, clipped at 0.48 MPa',fontsize=9.5,color=grey)
    fig.text(.036,.028,'Solid PETG reference, rigid hardware and locked servo. Colour locates concentrations. It does not indicate a failure threshold.',fontsize=9.5,color=grey)
    fig.savefig(OUT/'Stress maps.png',dpi=168)
    plt.close(fig)
    surface=meshio.Mesh(np.vstack(coords),[('triangle',np.vstack(cells).astype('i4'))],
                point_data={k:np.concatenate(a) for k,a in pointdata.items()},
                cell_data={'Part':[np.array(parts,dtype='i4')]})
    meshio.write(OUT/'F2 surface.vtu',surface)
    check=meshio.read(OUT/'F2 surface.vtu')
    assert check.points.shape==surface.points.shape and len(check.point_data)==6
def compare(h,variants):
    names=['F2','Solid links','Fixed seats','Solid + fixed seats']
    vals=np.stack([variants[k]['disp'] for k in names])
    colors=['#264a6b','#247c94','#6a817a','#05806c']
    fig,axes=plt.subplots(1,3,figsize=(14.8,5.1),facecolor=paper)
    fig.subplots_adjust(left=.177,right=.975,top=.65,bottom=.206,wspace=.19)
    fig.text(.036,.88,'What changes stiffness at the pads?',fontsize=21,weight='bold')
    fig.text(.037,.793,'Displacement under the same 1 N load   /   mm    •    Shorter bars mean a stiffer assembly    •    Common scale',fontsize=11,color=grey)
    for j,ax in enumerate(axes):
        ax.set_facecolor(paper)
        ax.set_title(['Grip gap','Right pad sideways','Left pad sideways'][j],loc='left',size=12,weight='bold',color=ink)
        ax.barh(np.arange(4),vals[:,j],color=colors,height=.55,zorder=3)
        ax.set_yticks(np.arange(4),['F2 as drawn','Wider solid links','Rigid plate seats','Both changes'] if not j else ['']*4)
        ax.set_xticks([0,.1,.2,.3])
        ax.set_xlim(0,.34)
        ax.grid(axis='x',c='#d9e0e3',lw=.8)
        ax.invert_yaxis()
        ax.tick_params(axis='both',length=0,pad=6)
        for sp in ax.spines.values(): sp.set_visible(False)
        for k,a in enumerate(vals[:,j]): ax.text(a+.008,k,'%.3f'%a,va='center',size=10,weight='bold')
    fig.text(.036,.053,'The plate seats are an ideal rigid connection to the palm in this comparison. The existing clearance-fit posts cannot guarantee it.',fontsize=10,color=grey)
    fig.savefig(OUT/'Stiffness.png',dpi=146)
    plt.close(fig)
if __name__=='__main__':
    import sys
    h=float(sys.argv[1]) if len(sys.argv)>1 else .85
    v=cases(h)
    compare(h,v)
    maps(h,v)
