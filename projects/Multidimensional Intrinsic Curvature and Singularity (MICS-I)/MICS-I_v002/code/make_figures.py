"""Figures of MICS-I version 002.  Run from code/:  python3 make_figures.py"""
import itertools, math, random
from fractions import Fraction as F
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from mpmath import mp, mpf
from mics2_core import Config, rank
from labels import points
from numeric import coordinates, norm_in, Qnorm
import faces
plt.rcParams.update({"font.size":9,"figure.dpi":150,"savefig.dpi":220,"axes.grid":False})
out=lambda n: plt.savefig(f"../figures/{n}.pdf",bbox_inches="tight")
ints=lambda W: [[int(x) for x in w] for w in W]
SIX=ints(points([1,2,3,4,5,8]))
PLANE=[[3,2],[1,0],[0,2],[1,1],[1,2]]
EIGHT=[[0,0,0],[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[2,0,0],[2,0,1]]
GEN=[3,7,11,2,13,5,17,19]

def fig1():
    """curvature norm, the pyramid sum and the single pyramid norms along a ray"""
    mp.dps=200; c=Config(SIX); W=SIX; m=len(W); r=3
    u=[1.0,0.45,-0.35]; z=[0.2,-0.3,0.1]; ts=np.linspace(-9,9,73)
    total=[]; bound=[]; singles={J:[] for J,_ in c.J}
    for t in ts:
        th=[mpf(float(t*u[i]+z[i])) for i in range(r)]
        p,g,Q,pairs=coordinates(W,[1]*m,th); total.append(float(norm_in(g,Q,pairs))); s=0
        for J,_ in c.J:
            _,gJ,QJ,_=coordinates([W[j] for j in J],[1]*len(J),th)
            DJ=mp.det(gJ)*mp.fsum(p[j] for j in J)**(r+1)
            om=DJ/(mp.fsum(p[j] for j in J)*mp.det(g)); v=om*norm_in(gJ,QJ,pairs)
            singles[J].append(float(v)); s+=v
        bound.append(float(s))
    fig,ax=plt.subplots(figsize=(6.3,3.4))
    labs=[1,2,3,4,5,8]
    for J,v in singles.items():
        ax.semilogy(ts,v,lw=0.9,alpha=0.75,label="J = {"+",".join(str(labs[j]) for j in J)+"}")
    ax.semilogy(ts,bound,"k--",lw=1.2,label=r"$\sum_J\omega_J\|Q_J\|$")
    ax.semilogy(ts,total,"k",lw=2.0,label=r"$\|Q\|$")
    ax.set_xlabel(r"$t$  on the line $\theta=tu+z$"); ax.set_ylim(1e-3,max(bound)*30)
    ax.legend(fontsize=6.5,ncol=2,frameon=False); out("fig01_pyramid_sum"); plt.close()

def fig2():
    """log|Q| against Phi"""
    mp.dps=250; rng=random.Random(3); xs=[]; ys=[]; col=[]
    cfgs=[SIX,ints(points([1,2,3,5,8,9,15,24])),EIGHT,PLANE]
    for n,W in enumerate(cfgs):
        c=Config(W)
        for _ in range(110):
            th=[rng.gauss(0,1) for _ in W[0]]; s=rng.uniform(1,14)/max(1,np.linalg.norm(th))
            th=[t*s for t in th]; u=[F(int(t*10**9),10**9) for t in th]
            v=Qnorm(W,[1]*len(W),[mpf(t) for t in th])
            if v<mpf(10)**-60: continue
            xs.append(float(c.Phi(u))); ys.append(float(mp.log(v))); col.append(n)
    fig,ax=plt.subplots(figsize=(5.0,3.5)); xs=np.array(xs); ys=np.array(ys); col=np.array(col)
    names=["{1,2,3,4,5,8}","{1,2,3,5,8,9,15,24}","eight points","planar five points"]
    for n,nm in enumerate(names): ax.plot(xs[col==n],ys[col==n],".",ms=3.5,label=nm)
    cst=float(np.max(ys-xs)); line=np.array([xs.min(),xs.max()])
    ax.plot(line,line+cst,"k",lw=1,label=r"$\Phi+\mathrm{const}$")
    ax.set_xlabel(r"$\Phi(\theta)$"); ax.set_ylabel(r"$\log\|Q(\theta)\|$"); ax.legend(fontsize=7,frameon=False)
    out("fig02_single_label_bound"); plt.close()

def fig3():
    """rho and Phi around the circle of directions for the planar five points"""
    c=Config(PLANE); ang=np.linspace(0,2*np.pi,1441); rho=[]; phi=[]
    for a in ang:
        u=[F(int(round(math.cos(a)*10**6)),10**6),F(int(round(math.sin(a)*10**6)),10**6)]
        v=c.rho(u); rho.append(np.nan if v is None else float(v)); phi.append(float(c.Phi(u)))
    fig,(a1,a2)=plt.subplots(1,2,figsize=(6.4,2.8),gridspec_kw={"width_ratios":[1,2.3]})
    W=np.array(PLANE); a1.plot(W[:,0],W[:,1],"ko",ms=5)
    for i,(x,y) in enumerate(PLANE): a1.annotate(f"({x},{y})",(x,y),fontsize=7,xytext=(3,3),textcoords="offset points")
    a1.set_aspect("equal"); a1.set_xlim(-0.4,3.7); a1.set_ylim(-0.5,2.6); a1.set_title("points")
    deg=ang*180/np.pi
    a2.plot(deg,phi,lw=1,label=r"$\Phi$"); a2.plot(deg,rho,"k",lw=1.6,label=r"$\rho$")
    a2.axhline(0,color="0.6",lw=0.6); a2.set_xlabel("direction of $u$ (degrees), $|u|=1$"); a2.legend(frameon=False,fontsize=8)
    out("fig03_rho_and_phi"); plt.close()

def fig4():
    """rho/V over the sphere of directions"""
    c=Config(SIX); na,ne=241,121
    az=np.linspace(-180,180,na); el=np.linspace(-90,90,ne); Z=np.zeros((ne,na))
    for i,e in enumerate(el):
        for j,a in enumerate(az):
            v=[math.cos(math.radians(e))*math.cos(math.radians(a)),math.cos(math.radians(e))*math.sin(math.radians(a)),math.sin(math.radians(e))]
            u=[F(int(round(x*10**5)),10**5) for x in v]
            r=c.rho(u); Z[i,j]=max(0.0,float(r/c.V(u))) if r is not None else 0.0
    fig,ax=plt.subplots(figsize=(6.3,3.3))
    im=ax.imshow(Z,origin="lower",extent=[-180,180,-90,90],aspect="auto",cmap="magma_r",vmin=0,vmax=float(F(14,15)))
    q=c.exponents()[0]; best=[]
    for u in c.rays():
        r=c.rho(u)
        if r is None or r<=0: continue
        x=[float(t) for t in u]; n=math.sqrt(sum(t*t for t in x))
        a=math.degrees(math.atan2(x[1],x[0])); e=math.degrees(math.asin(x[2]/n))
        ax.plot(a,e,"o",ms=3,mfc="white",mec="k",mew=0.6)
        if c.V(u)/r==q: ax.plot(a,e,"*",ms=11,mfc="cyan",mec="k")
    ax.set_xlabel("azimuth of $u$ (degrees)"); ax.set_ylabel("elevation (degrees)")
    fig.colorbar(im,ax=ax,label=r"$\max(0,\rho(u))/V(u)$"); out("fig04_direction_sphere"); plt.close()

def fig5():
    """hull of {1,2,3,4,5,8} with edges coloured by local threshold"""
    c=faces.c; P=np.array([[float(x) for x in w] for w in c.W]); labs=faces.labs
    fs=c.facets(); aff=lambda S: rank([[1]+c.W[i] for i in S])-1
    edges={A&B for A,B in itertools.combinations(fs,2) if len(A&B)>=2 and aff(A&B)==1}
    # affine change of coordinates for display only (faces and edges are unchanged)
    X=P-P.mean(0); U,s,Vt=np.linalg.svd(X,full_matrices=False); Y=U
    fig=plt.figure(figsize=(6.2,4.6)); ax=fig.add_subplot(111,projection="3d",computed_zorder=False)
    ax.add_collection3d(Poly3DCollection([[Y[i] for i in f] for f in fs],facecolors=(0.6,0.7,0.85,0.12),edgecolors="none"))
    cmap=plt.get_cmap("plasma"); lo,hi=15/14,5/2
    ax.view_init(22,38); ax.set_axis_off()
    from mpl_toolkits.mplot3d import proj3d
    fig.canvas.draw()
    screen=lambda v: np.array(ax.transData.transform(proj3d.proj_transform(*v,ax.get_proj())[:2]))
    ends=[[screen(Y[i]),screen(Y[j])] for i,j in map(sorted,edges)]
    def away(q,seg):
        a,b=seg; t=np.clip((q-a)@(b-a)/((b-a)@(b-a)),0,1); return np.linalg.norm(q-a-t*(b-a))
    placed=[screen(Y[i]) for i in range(len(labs))]
    for n,G in enumerate(sorted(edges,key=sorted)):
        i,j=sorted(G); rm,q,Gm=faces.local(G); seg=np.array([Y[i],Y[j]])
        if q is None: ax.plot(*seg.T,color="0.55",lw=1,ls=(0,(3,2))); continue
        colour=cmap((float(q)-lo)/(hi-lo)*0.85); ax.plot(*seg.T,color=colour,lw=2.6)
        def room(t):
            c2=screen(Y[i]+t*(Y[j]-Y[i]))
            own=sorted(G)
            others=[away(c2,e) for e,H in zip(ends,edges) if H!=G]
            return min(min(np.linalg.norm(c2-z) for z in placed)*0.6,min(others))-8*abs(t-0.5)
        t=max(np.linspace(0.18,0.82,65),key=room); mid=Y[i]+t*(Y[j]-Y[i])
        placed.append(screen(mid))
        ax.text(*mid,str(q),fontsize=7,ha="center",va="center",zorder=20,
                bbox=dict(boxstyle="round,pad=0.15",fc="white",ec=colour,lw=0.8))
    for i in range(len(labs)):
        ax.scatter(*Y[i],color="k",s=18); ax.text(*(Y[i]*1.13),str(labs[i]),fontsize=10,fontweight="bold")
    out("fig05_stratification"); plt.close()

def fig6():
    """log|Q| along extremal rays of four alphabets"""
    from numeric import primitive
    fig,ax=plt.subplots(figsize=(5.6,3.6))
    for L in ([1,2,3,4,5,8],[1,2,3,4,5,8,9],[1,2,3,5,8,9,15,24],[1,2,3,4,5,8,9,15,24,80]):
        W=ints(points(L)); c=Config(W); q,G,uq,uG=c.exponents(); d=c.data(uq)[2]
        V=c.V(uq); u=[F(x)/V for x in uq]                      # V(u)=1
        rho=c.rho(u); ts=np.linspace(4,30,27); ys=[]
        mp.dps=int(float(max(c.data(u)[2]))*30*0.9)+80
        for t in ts:
            ys.append(float(mp.log(Qnorm(W,[1]*len(W),[mpf(float(t))*mpf(x.numerator)/x.denominator for x in u]))))
        line=ax.plot(ts,ys,"o",ms=3,label=(("{"+",".join(map(str,L))+"}") if len(L)<10 else "ten labels")+fr": $1/q_*={rho}$")[0]
        ax.plot(ts,ys[-1]+float(rho)*(ts-ts[-1]),color=line.get_color(),lw=0.9)
    ax.set_xlabel(r"$t$  along a critical ray normalised by $V(u)=1$"); ax.set_ylabel(r"$\log\|Q(tu)\|$")
    ax.legend(fontsize=7,frameon=False); out("fig06_critical_rays"); plt.close()

def fig7():
    """weights change the exponent"""
    mp.dps=200; ts=np.linspace(0,24,49); fig,ax=plt.subplots(figsize=(5.0,3.2))
    for name,k in (("unit weights",[1]*8),("weights of product form",[x*z for x in (3,7,11,2) for z in (5,13)]),("weights (3,7,11,2,13,5,17,19)",GEN)):
        ys=[float(mp.log(Qnorm(EIGHT,[mpf(v) for v in k],[mpf("0.21"),mpf(float(t)),mpf("0.34")]))) for t in ts]
        ax.plot(ts,ys,lw=1.6,label=name,ls="--" if "product" in name else "-")
    ax.set_xlabel(r"$t$  along $\theta=(0.21,\,t,\,0.34)$"); ax.set_ylabel(r"$\log\|Q\|$"); ax.legend(fontsize=7,frameon=False)
    out("fig07_weights"); plt.close()

def scan():
    labs=[1,2,3,4,5,8,9,15,24,80]; res={}
    from multiprocessing import Pool
    subs=[S for k in range(5,11) for S in itertools.combinations(labs,k)]
    with Pool() as p:
        for r in p.map(_one,subs,chunksize=4):
            if r: res[r[0]]=r[1]
    return res
def _one(S):
    W=points(list(S))
    if len(W[0])!=3: return None
    return S,Config(W).exponents()[0]

def fig8_9():
    res=scan()
    xs=[];ys=[]
    for S,q in res.items():
        if len(S)<6: continue
        m=min(res[T] for T in itertools.combinations(S,5) if T in res); xs.append(float(m)); ys.append(float(q))
    fig,ax=plt.subplots(figsize=(4.0,3.8)); ax.plot(xs,ys,".",ms=3,alpha=0.6); ax.plot([1,1.5],[1,1.5],"k",lw=0.8)
    ax.set_xlabel(r"smallest $q_*$ of a five-label sub-alphabet"); ax.set_ylabel(r"$q_*$ of the alphabet")
    out("fig08_reduction"); plt.close()
    fig,ax=plt.subplots(figsize=(5.6,3.0)); bins=np.linspace(1,1.52,27)
    sizes=range(5,11); data=[[float(q) for S,q in res.items() if len(S)==k] for k in sizes]
    ax.hist(data,bins=bins,stacked=True,label=[f"{k} labels" for k in sizes],color=plt.get_cmap("viridis")(np.linspace(0,0.92,6)))
    ax.set_xlabel(r"$q_*$"); ax.set_ylabel("alphabets of affine rank three"); ax.legend(fontsize=7,frameon=False)
    out("fig09_thresholds"); plt.close()

def fig10():
    """the transverse plane of an edge: which labels make the edge singular"""
    c=Config(SIX); labs=faces.labs
    fig,axs=plt.subplots(1,3,figsize=(6.6,2.5))
    for ax,G in zip(axs,((4,8),(2,8),(3,8))):
        gi=[labs.index(x) for x in G]
        # two transverse affine coordinates vanishing on the edge
        others=[i for i in range(6) if i not in gi]
        base=c.W[gi[0]]; e=[a-b for a,b in zip(c.W[gi[1]],base)]
        def coords(i,b1,b2):
            from mics2_core import inverse
            M=[e,[a-b for a,b in zip(c.W[b1],base)],[a-b for a,b in zip(c.W[b2],base)]]
            inv=inverse(M); v=[a-b for a,b in zip(c.W[i],base)]
            co=[sum(v[s]*inv[s][t] for s in range(3)) for t in range(3)]
            return float(co[1]),float(co[2])
        fs=c.facets(); nb=[f for f in fs if set(gi)<=f]
        b1,b2=[next(i for i in f if i not in gi) for f in nb]
        pts={i:coords(i,b1,b2) for i in range(6)}
        for i,(x,y) in pts.items():
            ax.plot(x,y,"ks" if i in gi else "ko",ms=5 if i not in (b1,b2) else 6)
        groups={}
        for i,p in pts.items(): groups.setdefault((round(p[0],6),round(p[1],6)),[]).append(str(labs[i]))
        for p,n in groups.items(): ax.annotate(",".join(n),p,fontsize=8,xytext=((8,-11) if (p[1]==0 and p[0]>0) else (4,3)),textcoords="offset points")
        xmax=max(p[0] for p in pts.values())*1.25; ymax=max(p[1] for p in pts.values())*1.25
        ax.plot([0,xmax],[0,0],color="0.6",lw=0.8); ax.plot([0,0],[0,ymax],color="0.6",lw=0.8)
        ax.fill_between([1,xmax],1,ymax,color="0.85",zorder=0)
        rm,q,Gm=faces.local(frozenset(gi))
        ax.set_title(f"edge {{{G[0]},{G[1]}}}: "+("regular" if q is None else f"singular, {q}"),fontsize=8)
        ax.set_xlim(-0.2,xmax); ax.set_ylim(-0.2 if ymax<2 else -0.7,ymax); ax.tick_params(labelsize=7)
    plt.tight_layout(); out("fig10_transverse"); plt.close()

if __name__=="__main__":
    import sys
    for f in (fig1,fig2,fig3,fig4,fig5,fig6,fig7,fig8_9,fig10):
        if len(sys.argv)>1 and f.__name__ not in sys.argv[1:]: continue
        f(); print(f.__name__,flush=True)
