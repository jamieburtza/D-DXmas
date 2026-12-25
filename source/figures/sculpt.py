"""Sculpts the four heroes from the MakeHuman base mesh (CC0) into site/heroes/N.bin + N.jpg.
Usage: python3 sculpt.py <makehuman data folder> <mpfb data folder> <out folder> [hero]"""
import sys,json,os,numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from PIL import Image
MH,MP,OUT=sys.argv[1:4]
A=np.array;rn=np.linalg.norm
unit=lambda v:v/np.maximum(rn(v,axis=-1,keepdims=True),1e-9)
V0=[];VT=[];F=[];FT=[];g=''
for l in open(MH+'/3dobjs/base.obj'):
    p=l.split()
    if not p:continue
    if p[0]=='v':V0.append([float(x) for x in p[1:4]])
    elif p[0]=='vt':VT.append([float(x) for x in p[1:3]])
    elif p[0]=='g':g=p[1]
    elif p[0]=='f' and g=='body':
        q=[x.split('/') for x in p[1:]];F.append([int(x[0])-1 for x in q]);FT.append([int(x[1])-1 for x in q])
V0=A(V0);VT=A(VT);F=A(F);FT=A(FT);NB=13380
GR=json.load(open(MP+'/mesh_metadata/basemesh_vertex_groups.json'))
idx=lambda n:np.concatenate([np.arange(a,b+1) for a,b in GR[n]])
WJ=json.load(open(MP+'/rigs/standard/weights.default.json'))['weights'];RIG=json.load(open(MP+'/rigs/standard/rig.default.json'));RIG=RIG.get('bones',RIG)
BN=list(WJ);W=np.zeros((len(V0),len(BN)))
for j,b in enumerate(BN):
    if WJ[b]:
        a=A(WJ[b]);W[a[:,0].astype(int),j]=a[:,1]
W/=np.maximum(W.sum(1,keepdims=True),1e-9);BI={b:j for j,b in enumerate(BN)}
wsum=lambda pre:W[:, [j for b,j in BI.items() if any(b.startswith(p) for p in pre)]].sum(1)
def target(n):
    i=[];d=[]
    for l in open(f'{MH}/targets/{n}.target'):
        if l[0]=='#' or not l.strip():continue
        p=l.split();i.append(int(p[0]));d.append([float(x) for x in p[1:4]])
    return A(i,int),A(d).reshape(-1,3)
def morph(t):
    v=V0.copy()
    for n,w in t.items():
        for s in(['l-','r-'] if '/*' in n else ['']):
            i,d=target(n.replace('*',s));
            if len(i):v[i]+=d*w
    return v
def macro(sex,old,mus,wt,tall):
    t={}
    ages=[('young',1-old),('old',old)]
    M=[('maxmuscle',mus),('averagemuscle',1-mus)] if mus>=0 else [('minmuscle',-mus),('averagemuscle',1+mus)]
    X=[('maxweight',wt),('averageweight',1-wt)] if wt>=0 else [('minweight',-wt),('averageweight',1+wt)]
    for a,wa in ages:
        t[f'macrodetails/caucasian-{sex}-{a}']=wa
        for m,wm in M:
            for x,wx in X:
                if wa*wm*wx:
                    t[f'macrodetails/universal-{sex}-{a}-{m}-{x}']=wa*wm*wx
                    if tall:t[f"macrodetails/height/{sex}-{a}-{m}-{x}-{'max' if tall>0 else 'min'}height"]=wa*wm*wx*abs(tall)
    return t
def normals(v,f):
    n=np.zeros_like(v);
    if f.shape[1]==4:fn=np.cross(v[f[:,2]]-v[f[:,0]],v[f[:,3]]-v[f[:,1]])
    else:fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    for k in range(f.shape[1]):np.add.at(n,f[:,k],fn)
    return unit(n)
def arc(a,b):
    a,b=unit(a),unit(b);c=np.cross(a,b);d=a@b;K=A([[0,-c[2],c[1]],[c[2],0,-c[0]],[-c[1],c[0],0]]);return np.eye(3)+K+K@K/(1+d+1e-9)
def rot(ax,t):
    x=unit(ax);K=A([[0,-x[2],x[1]],[x[2],0,-x[0]],[-x[1],x[0],0]]);return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
def frame(a,b):
    a=unit(a);b=unit(b-a*(a@b));return np.stack([a,b,np.cross(a,b)],1)
tri=lambda f:np.concatenate([f[:,[0,1,2]],f[:,[0,2,3]]])
rng=np.random.default_rng(7)
def noise3(p,s,seed=0):
    r=np.random.default_rng(seed);o=np.zeros(len(p))
    for _ in range(7):o+=np.sin(p@(unit(r.normal(size=3))*s*r.uniform(.6,1.5))+r.uniform(0,6.3))
    return o/3.2

class Hero:
    def __init__(s,t,pose):
        s.parts=[];s.hem={};s.hair=[];s.v=morph(t);s.J=lambda n:s.v[idx('joint-'+n)].mean(0);s.R=None
        J={n[6:]:s.v[idx(n)].mean(0) for n in GR if n.startswith('joint-')};s.j=J
        G={b:(np.eye(3),np.zeros(3)) for b in BN};ab=lambda R,p,q:(R,q-R@p);s.grip={}
        for sd,S in(('l','L'),('r','R')):
            P=pose[sd];sh,el,wr=J[f'{sd}-shoulder'],J[f'{sd}-elbow'],J[f'{sd}-hand'];a=rn(el-sh);b=rn(wr-el)
            tg=sh+A(P['at']);d=tg-sh;L=min(rn(d),(a+b)*.995);dn=unit(d);x=(a*a-b*b+L*L)/(2*L);h=np.sqrt(max(a*a-x*x,0));pl=A(P['pole'],float);pl=unit(pl-dn*(pl@dn));E=sh+dn*x+pl*h;T=sh+dn*L
            R1=arc(el-sh,E-sh);R2=arc(R1@(wr-el),T-E)@R1
            k=[J[f'{sd}-finger-{f}-1'] for f in(2,3,4,5)];kn=unit(k[0]-k[3]);fw=unit(k[1]-wr)   # knuckle axis (little to index), hand forward
            Rh=frame(A(P['axis'],float),A(P['fwd'],float))@frame(kn,fw).T if 'axis' in P else R2
            X=(E-R1@sh*0-R1@(el-sh));  # shoulder stays put
            for q in('upperarm01','upperarm02'):G[f'{q}.{S}']=ab(R1,sh,sh)
            half=rot([0,0,1],0);
            for q in('lowerarm01','lowerarm02'):G[f'{q}.{S}']=ab(R2,el,E)
            for q in['wrist']+[f'metacarpal{i}' for i in range(1,5)]:G[f'{q}.{S}']=ab(Rh,wr,T)
            pn=unit(np.cross(kn,fw))*(1 if sd=='r' else -1)   # points out of the palm (checked against thumbs below)
            th=J[f'{sd}-finger-1-3']-J[f'{sd}-finger-1-1'];
            if pn@(J[f'{sd}-finger-1-4']-wr)<0:pn=-pn
            for f in range(1,6):
                c=P.get('curl',1.1) if f>1 else P.get('thumb',.45);pr=(Rh,T-Rh@wr)
                for q in(1,2,3):
                    p0,p1=J[f'{sd}-finger-{f}-{q}'],J[f'{sd}-finger-{f}-{q+1}'];dr=unit(p1-p0)
                    ax=np.cross(dr,pn) if f>1 else np.cross(dr,unit(pn*.5+unit(k[2]-J[f'{sd}-finger-1-1'])*.9))
                    Rl=rot(ax,c*(1 if q<3 else .7));Rg=pr[0]@Rl;pv=pr[0]@p0+pr[1];pr=ab(Rg,p0,pv);G[f'finger{f}-{q}.{S}']=pr
            km=np.mean(k,0);gp=km+pn*P.get('gap',.42)+fw*.12;s.grip[sd]=(Rh@gp+T-Rh@wr,Rh@kn,Rh@pn,Rh@fw);s.j[f'{sd}W']=T;s.j[f'{sd}E']=E
        Rm=np.stack([G[b][0] for b in BN]);tm=np.stack([G[b][1] for b in BN]);v=s.v
        s.rest=v.copy();RR=np.einsum('vb,bij->vij',W,Rm);s.v=np.einsum('vij,vj->vi',RR,v)+W@tm
        no=W.sum(1)<.5;s.v[no]=s.rest[no];s.n=normals(s.v[:NB],F);s.floor=s.v[:NB,1].min();s.kd=cKDTree(s.v[:NB])
        s.hd=wsum(['head','jaw','levator','oculi','orbic','oris','risor','special','temporalis','tongue','eye']);s.neck=wsum(['neck']);s.arm=wsum(['upperarm']);s.fore=wsum(['lowerarm']);s.hand=wsum(['wrist','metacarpal','finger']);s.leg=wsum(['upperleg']);s.shin=wsum(['lowerleg']);s.foot=wsum(['foot','toe'])
    def add(s,name,v,f,uv=None,col=None,n=None):
        f=tri(f) if f.shape[1]==4 else f;s.parts.append((name,v,normals(v,f) if n is None else n,uv,col,f))
    def shell(s,name,mask,off,smooth=0,noise=None,uvs=1,rim=True,sub=0,col=None,pin=True):
        keep=mask[F].all(1);f=F[keep];ft=FT[keep];u,inv=np.unique(f,return_inverse=True);f2=inv.reshape(f.shape);v=s.v[u].copy();n=s.n[u]
        E=np.concatenate([f2[:,[i,(i+1)%4]] for i in range(4)]);
        cnt=np.zeros(len(u));np.add.at(cnt,E[:,0],1);np.add.at(cnt,E[:,1],1)
        es=np.sort(E,1);ue,c=np.unique(es,axis=0,return_counts=True);b=np.zeros(len(u),bool);b[ue[c==1].ravel()]=1
        be=ue[c==1];bc=np.zeros(len(u));np.add.at(bc,be[:,0],1);np.add.at(bc,be[:,1],1)
        def lap(v,k):
            for _ in range(k):
                a=np.zeros_like(v);np.add.at(a,E[:,0],v[E[:,1]]);np.add.at(a,E[:,1],v[E[:,0]]);a/=cnt[:,None];q=v*.45+a*.55
                a=np.zeros_like(v);np.add.at(a,be[:,0],v[be[:,1]]);np.add.at(a,be[:,1],v[be[:,0]]);q[b]=v[b]*.5+.5*a[b]/bc[b][:,None];v=q
            return v
        soft=lap(v,min(smooth,45));n=normals(soft,f2);o=off(s.rest[u],u) if callable(off) else off;o=np.broadcast_to(o,(len(u),)).astype(float);v=soft+n*o[:,None]
        for _ in range(3):
            q=lap(v,2);d=((q-soft)*n).sum(1);v=q+n*(np.maximum(o*.8-d,0)*~b)[:,None]
        uv=np.zeros((len(u),2));uv[f2.ravel()]=VT[ft.ravel()]
        for _ in range(sub):v,f2,uv=subdiv(v,f2,uv)
        if noise:
            nn=normals(v,f2);v=v+nn*noise(v)[:,None]
        if rim:
            nn=normals(v,f2);E=np.concatenate([f2[:,[i,(i+1)%4]] for i in range(4)]);k=np.sort(E,1);ue,ix,c=np.unique(k,axis=0,return_index=True,return_counts=True);be=E[ix[c==1]];bv=np.unique(be);m={x:len(v)+i for i,x in enumerate(bv)};v=np.concatenate([v,v[bv]-nn[bv]*.16]);uv=np.concatenate([uv,uv[bv]]);f2=np.concatenate([f2,A([[b_,a_,m[a_],m[b_]] for a_,b_ in be])])
        s.add(name,v,f2,uv*uvs,col(v) if col else None)
    def grid(s,name,fn,nu,nv,uvs=(1,1),closed=False,thick=0,shade=None):
        U,Vv=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv));p=fn(U.ravel(),Vv.ravel());i=np.arange(nu*nv).reshape(nv,nu);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
        uv=np.stack([U.ravel()*uvs[0],Vv.ravel()*uvs[1]],1);n=normals(p,f)
        if closed:
            m=unit(n[i[:,0]]+n[i[:,-1]]);n[i[:,0]]=m;n[i[:,-1]]=m
        s.add(name,p,f,uv,shade(U.ravel(),Vv.ravel()) if shade else None,n)
        s.hem[len(s.parts)-1]=uvs[1]
    def strands(s,name,roots,dirs,length,width,col,step,seg=9,hn=None):
        p=roots.copy();d=unit(dirs);P=[p.copy()];L=length/seg
        for k in range(seg):p,d=step(p,d,L,k/seg);P.append(p.copy())
        P=np.stack(P,1);T=np.gradient(P,axis=1);c=hn(P.reshape(-1,3)).reshape(P.shape) if hn else unit(P-P.mean((0,1)))
        s.hair.append((P,unit(np.cross(unit(T),c)),unit(c),width,np.clip(col,0,1)**1.9))
    def sample(s,mask,n,ok=None):
        if ok is not None:
            p,q=s.sample(mask,n*3);k=np.flatnonzero(ok(p))[:n];return p[k],q[k]
        f=tri(F[mask[F].all(1)]);v=s.v;a=rn(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1);q=f[rng.choice(len(f),n,p=a/a.sum())];r=rng.random((n,2));r[r.sum(1)>1]=1-r[r.sum(1)>1];b=np.stack([1-r.sum(1),r[:,0],r[:,1]],1)[...,None];return (v[q]*b).sum(1),unit((s.n[q]*b).sum(1))
    def write(s,i,meta,sc=.172):
        o=A([0,s.floor,0]);blob=[];parts=[];off=0
        def put(a):
            nonlocal off;b=a.tobytes();b+=b'\0'*(-len(b)%4);blob.append(b);r=off;off+=len(b);return r
        for pi,(name,v,n,uv,col,f) in enumerate(s.parts):
            v=(v-o)*sc;lo=v.min(0);hi=v.max(0);q=np.round((v-lo)/np.maximum(hi-lo,1e-6)*65535).astype('<u2');q=np.pad(q,((0,0),(0,1)))
            e={'m':name,'n':len(v),'lo':lo.round(5).tolist(),'sz':(hi-lo).round(5).tolist(),'p':put(q),'no':put(np.pad(np.round(n*127).astype('i1'),((0,0),(0,1)))),'i':put(f.astype('<u4' if len(v)>65535 else '<u2')),'ic':int(f.size),'w':len(v)>65535}
            if pi in s.hem:e['hem']=s.hem[pi]
            if uv is not None:
                ul=uv.min(0);us=np.maximum(uv.max(0)-ul,1e-6);e['uv']=put(np.round((uv-ul)/us*65535).astype('<u2'));e['ul']=ul.round(6).tolist();e['us']=us.round(6).tolist()
            if col is not None:e['c']=put(np.pad(np.clip(col*255,0,255).astype('u1'),((0,0),(0,1)),constant_values=255))
            parts.append(e)
        H=[]
        for P,sd,c,w,col in s.hair:
            P=(P-o)*sc;lo=P.min((0,1));hi=P.max((0,1));H.append({'n':P.shape[0],'s':P.shape[1],'lo':lo.round(5).tolist(),'sz':(hi-lo).round(5).tolist(),'wm':float(w.max()*sc),'p':put(np.round((P-lo)/(hi-lo)*65535).astype('<u2')),'d':put(np.round(sd*127).astype('i1')),'no':put(np.round(c*127).astype('i1')),'w':put(np.round(w/w.max()*255).astype('u1')),'c':put(np.round(col*255).astype('u1'))})
        T=lambda p:((p-o)*sc).round(4).tolist();m={k:T(x) for k,x in meta.items()}
        for sd in 'lr':
            g=s.grip[sd];m[sd]={'p':T(g[0]),'a':g[1].round(4).tolist(),'n':g[2].round(4).tolist(),'f':g[3].round(4).tolist()}
        h=json.dumps({'parts':parts,'hair':H,'at':m}).encode();h+=b' '*(-(len(h)+4)%4);raw=len(h).to_bytes(4,'little')+h+b''.join(blob);import gzip;z=gzip.compress(raw,9,mtime=0);open(f'{OUT}/{i}.bin','wb').write(z);print(i,sum(len(p[5]) for p in s.parts)+sum(x[0].shape[0]*(x[0].shape[1]-1)*2 for x in s.hair),'triangles',len(z)//1024,'KB')
def subdiv(v,f,uv):
    E=np.concatenate([f[:,[i,(i+1)%4]] for i in range(4)]);k=np.sort(E,1);ue,inv=np.unique(k,axis=0,return_inverse=True);inv=inv.reshape(-1);n=len(v);ne=len(ue);nf=len(f)
    fc=v[f].mean(1);fs=np.zeros((ne,3));cn=np.zeros(ne)
    np.add.at(fs,inv,np.tile(fc,(4,1)));np.add.at(cn,inv,1);em=v[ue].mean(1);ep=np.where((cn==2)[:,None],(em*2+fs)/(4),em)
    Q=np.zeros((n,3));qn=np.zeros(n)
    for i in range(4):np.add.at(Q,f[:,i],fc);np.add.at(qn,f[:,i],1)
    R=np.zeros((n,3));r=np.zeros(n)
    for i in(0,1):np.add.at(R,ue[:,i],em);np.add.at(r,ue[:,i],1)
    vn=(Q/qn[:,None]+2*R/r[:,None]+(qn-3)[:,None]*v)/qn[:,None];bd=np.zeros(n,bool);bd[ue[cn==1].ravel()]=1
    B=np.zeros((n,3));bc=np.zeros(n);be=ue[cn==1]
    for i in(0,1):np.add.at(B,be[:,i],em[cn==1]);np.add.at(bc,be[:,i],1)
    vn[bd]=(v[bd]*2+B[bd]/bc[bd][:,None]*2)/4
    e=inv.reshape(4,nf).T+n;c=np.arange(nf)+n+ne;nfv=np.concatenate([np.stack([f[:,i],e[:,i],c,e[:,i-1]],1) for i in range(4)])
    return np.concatenate([vn,ep,fc]),nfv,np.concatenate([uv,uv[ue].mean(1),uv[f].mean(1)])
def skin(h,i,tone,opt):
    """Paint the skin texture (colour) and a bump map in the head's UV space."""
    S=2048;m=(h.hd+h.neck+h.hand)>.25;keep=m[F].any(1);f=tri(F[keep]);t=tri(FT[keep]);P=np.zeros((S,S,3),'f4');M=np.zeros((S,S),bool);uv=VT*S;uv=np.stack([uv[:,0],S-uv[:,1]],1);D=np.zeros((S,S),'f4')
    N0=normals(h.rest[:NB],F)
    for a,b in zip(f,t):
        q=uv[b];x0,y0=np.floor(q.min(0)).astype(int)-1;x1,y1=np.ceil(q.max(0)).astype(int)+2;x0=max(x0,0);y0=max(y0,0)
        X,Y=np.meshgrid(np.arange(x0,min(x1,S)),np.arange(y0,min(y1,S)));d=(q[1]-q[0])[0]*(q[2]-q[0])[1]-(q[1]-q[0])[1]*(q[2]-q[0])[0]
        if abs(d)<1e-6:continue
        u=((X-q[0,0])*(q[2]-q[0])[1]-(Y-q[0,1])*(q[2]-q[0])[0])/d;w=((q[1]-q[0])[0]*(Y-q[0,1])-(q[1]-q[0])[1]*(X-q[0,0]))/d;k=(u>-.08)&(w>-.08)&(u+w<1.08);p=h.rest[a]
        P[Y[k],X[k]]=p[0]+(p[1]-p[0])*u[k][:,None]+(p[2]-p[0])*w[k][:,None];M[Y[k],X[k]]=1
    g=lambda c,r:np.exp(-(((P-c)/A(r))**2).sum(-1));mask=lambda n:np.asarray(Image.open(f'{MP}/textures/mpfb_{n}.jpg').convert('L').resize((S,S)),'f4')/255
    nz=lambda s,k:(lambda a:(a-a.mean())/a.std())(gaussian_filter(np.random.default_rng(k).normal(size=(S,S)).astype('f4'),s,mode='wrap'))
    ey=[h.rest[idx(f'helper-{q}-eye')].mean(0) for q in 'lr'];mo=h.j['mouth'];fz=h.rest[:NB][h.hd[:NB]>.5][:,2].max();no=A([0,(ey[0][1]+mo[1])/2-.05,fz]);C=np.ones((S,S,3),'f4')*A(tone)
    mix=lambda c,a:C.__setitem__(slice(None),C*(1-a[...,None])+A(c)*a[...,None])
    red=A(tone)*A([1.02,.62,.55])
    for e in ey:mix(red,.30*g(e+A([0,-.42,.1]),(.42,.28,.8)))
    mix(red,.38*g(no,(.26,.24,.45)));mix(red,mask('ears')*.3);mix(A(tone)*A([.72,.52,.47]),np.clip(mask('eyelids'),0,1)*opt.get('lid',.45))
    for e in ey:mix(A(tone)*A([.62,.47,.46]),opt.get('bag',.3)*g(e+A([0,-.17,.15]),(.24,.07,.6)));mix(A(tone)*.5,.35*g(e+A([0,.1,.15]),(.26,.07,.6)))
    mix(opt['lip'],np.clip(mask('lips'),0,1)*.8);mix(A(tone)*1.12,mask('fingernails')*.4)
    st=opt.get('stubble',0)
    if st:
        a=np.clip((mo[1]+.32-P[...,1])/.25,0,1)*np.clip((P[...,1]-(mo[1]-1.15))/.4,0,1)*np.clip((P[...,2]-(ey[0][2]-1.1))/.5,0,1)*(1-mask('lips'));mix(opt['hair'],a*st*(.55+.25*np.clip(nz(.8,3),-1,1.5)))
    dr=opt.get('dirt',0)
    if dr:
        z=np.clip((nz(34,21)*.7+nz(9,22)*.45-.75)*1.5,0,1)*(1-mask('lips'));mix((.17,.115,.075),z*.55*dr)
    C*=(1+.045*nz(26,1)+.035*nz(5,2)+.03*nz(1,5))[...,None];fr=opt.get('freckle',0)
    if fr:
        z=np.clip((nz(1.8,9)-1.35)*1.6,0,1)*(g(ey[0]+A([-.1,-.35,.2]),(.5,.35,.8))+g(ey[1]+A([.1,-.35,.2]),(.5,.35,.8))+g(no,(.35,.4,.6)));mix(A(tone)*A([.7,.45,.32]),np.clip(z,0,1)*fr)
    B=.5+.035*nz(1.1,11)+.03*nz(2.4,12);ag=opt.get('age',.2);fy=ey[0][1]
    for k,y in enumerate((.55,.72,.9,1.08)):B-=ag*.28*np.exp(-((P[...,1]-(fy+y+.05*np.cos(P[...,0]*3+k)))/.022)**2)*np.exp(-(P[...,0]/.55)**4)
    for q,e in zip((1,-1),ey):
        for k in range(4):
            a=(k-1.5)*.32;dx=(P[...,0]-e[0])*q;dy=P[...,1]-e[1]+.02;B-=ag*.25*np.exp(-((dy-np.tan(a)*(dx-.2))/.017)**2)*np.exp(-((dx-.42)/.13)**2)*(P[...,2]>e[2]-.9)
        nx=np.abs(P[...,0]);
    B-=ag*.3*np.exp(-((np.abs(P[...,0])-.33-(no[1]-P[...,1])*.3)/.03)**2)*np.exp(-((P[...,1]-(no[1]-.25))/.22)**2)*(P[...,2]>ey[0][2]-.3)
    sc=opt.get('scar')
    if sc:
        d=np.abs((P[...,0]-sc[0])+(P[...,1]-fy-sc[1])*.35);a=np.exp(-(d/.022)**2)*np.clip((.3-np.abs(P[...,1]-fy-sc[1]))/.12,0,1)*(P[...,2]>ey[0][2]-.4);mix(A(tone)*A([.8,.4,.36]),a*.8);B-=a*.2
    C[~M]=tone;im=np.dstack([np.clip(C,0,1)]);im=Image.fromarray((im*255).astype('u1'));im.save(f'{OUT}/{i}.jpg',quality=86)
    Image.fromarray((np.clip(B,0,1)*255).astype('u1')).resize((1024,1024),Image.LANCZOS).save(f'{OUT}/{i}b.jpg',quality=84)
