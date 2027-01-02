"""crossing.py: the planet crossing in the 44 public ESPRESSO velocities of TIC 61024636 (night of 8-9 July 2021), fitted together with the TESS dip of 2020.
Then: the possible periods, every predicted crossing of 2027 (next_dips_2027.csv) and the largest mass for each period (mass_by_period.csv). Needs numpy and scipy; takes about two minutes.
The planet is a real disc of points (light and mean speed of the hidden part of the star); exposures of 600 s are averaged."""
import os, csv, time, numpy as np
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: np.genfromtxt(os.path.join(HERE, n), delimiter=',', skip_header=1)
J=True; CUR=False; rng=np.random.default_rng(61)
V=rd('espresso_velocities_2021.csv'); t,v,e=V[:,0]-2459404,V[:,1]+15290,V[:,2]; assert len(t)==44
L=rd('tess_dip_2020.csv'); lt=L[:,0]-2459054.313; ok=np.abs(lt)<.4; lt,lf=lt[ok],-L[ok,1]; out=np.abs(lt)>.14; s0=1.4826*np.median(np.abs(np.diff(lf[out])-np.median(np.diff(lf[out]))))/2**.5
if np.median(lf[~out])>0: lf=-lf
# tables: hidden light F and its mean distance from the middle R, for planet distance z and size k (the hidden part is symmetric about the line to the middle, so its centre lies on that line)
KG=np.linspace(.08,.16,17); ZG=np.linspace(0,1.3,1301); i=np.arange(3000)+.5; r=np.sqrt(i/3000); a=i*2.399963229728653; GX,GY=r*np.cos(a),r*np.sin(a)
def table(u1,u2):
    F=np.zeros((17,1301)); R=F.copy(); tot=np.pi*(1-u1/3-u2/6)
    for j,k in enumerate(KG):
        x=ZG[:,None]+k*GX; z=x*x+(k*GY)**2; mu=1-np.sqrt(np.clip(1-z,0,1)); w=np.where(z<1,(1-u1*mu-u2*mu*mu)*np.pi*k*k/3000/tot,0); F[j]=w.sum(1); R[j]=(w*x).sum(1)
    return F,R
TV,TL=table(.55,.18),table(.36,.22)
def look(T,z,k):
    a=np.clip(z/.001,0,1299.999); i=a.astype(int); f=a-i; c=(k-.08)/.005; j=np.clip(c.astype(int),0,15); g=c-j; return [((1-g)*((1-f)*Q[j,i]+f*Q[j,i+1])+g*((1-f)*Q[j+1,i]+f*Q[j+1,i+1])) for Q in T]
SUB=np.array([-.4,-.2,0,.2,.4])*600/86400; TS=(t[:,None]+SUB).ravel(); LS=(lt[:,None]+SUB).ravel()
# p: tc, T14 [d], b, k, vsini [m/s], lambda, gamma, slope, curvature, ln jitter | light: t0, offset, slope
def chord(p): return 2*np.sqrt(np.maximum((1+p[:,3:4])**2-p[:,2:3]**2,1e-9))/p[:,1:2]
def rv(p):
    p=np.atleast_2d(p); X=(TS-p[:,:1])*chord(p); b=p[:,2:3]; z=np.sqrt(X*X+b*b)+1e-12; F,R=look(TV,z,p[:,3:4]); an=-p[:,4:5]*R*(X*np.cos(p[:,5:6])-b*np.sin(p[:,5:6]))/z/(1-F); x=TS-.8
    return (an+p[:,6:7]+p[:,7:8]*x+p[:,8:9]*x*x).reshape(len(p),-1,5).mean(2)
def light(p):
    p=np.atleast_2d(p); X=(LS-p[:,10:11])*chord(p); F,_=look(TL,np.sqrt(X*X+p[:,2:3]**2),p[:,3:4]); return (2.5*np.log10(1-F)*1000).reshape(len(p),-1,5).mean(2)+p[:,11:12]+p[:,12:13]*lt
lo=np.array([.55,.12,0,.08,0,-np.pi,-300,-900,-3000,-4,-.05,-5,-20]); hi=np.array([1.05,.40,1.05,.16,15000,np.pi,300,900,3000,3,.05,5,20])
def lnp(p):
    p=np.atleast_2d(p); bad=(p<lo).any(1)|(p>hi).any(1)|(p[:,2]>=1+p[:,3]-.02); q=np.clip(p,lo,hi); s2=e*e+np.exp(2*q[:,9:10]); l=-.5*np.sum((v-rv(q))**2/s2+np.log(s2),1)
    if J: l-=.5*np.sum(((lf-light(q))/s0)**2,1)+.5*(q[:,10]/.05)**2
    else: l-=.5*((q[:,3]-.1197)/.003)**2+.5*(q[:,10]/1e-3)**2+.5*q[:,11]**2+.5*q[:,12]**2
    if not CUR: l-=.5*(q[:,8]/1e-3)**2
    return np.where(bad,-np.inf,l)
def run(name):
    fr0=[0,1,2,4,5,6,7]
    t0=time.time(); best=None
    for tc in np.arange(.66,.94,.03):
        for lam in (0,1.2,-1.2,3.):
            p0=np.array([tc,.226,.3,.1197,2500,lam,0,-120,0,-1,0,0,0]); fr=[0,1,2,4,5,6,7]+([8] if CUR else [])
            def f(x): p=p0.copy(); p[fr]=x; return np.r_[(v-rv(p)[0])/e,(p[1]-.226)/.02]
            try: R=least_squares(f,p0[fr],bounds=(lo[fr],hi[fr]),x_scale=np.array([.01,.01,.3,500,.5,5,50]+([300] if CUR else [])),max_nfev=40)
            except ValueError: continue
            if best is None or R.cost<best[0]: p=p0.copy(); p[fr]=R.x; best=(R.cost,p)
    p=best[1]; chi=np.sum(((v-rv(p)[0])/e)**2)
    W=60; S=np.array([.002,.003,.1,.001,150,.1,1,6,1e-3 if not CUR else 60,.3,.002 if J else 5e-4,.1,.3]); P=[]
    while len(P)<W:
        q=p+S*rng.normal(size=13); q[2]=abs(q[2])
        if np.isfinite(lnp(q)[0]): P.append(q)
    P=np.array(P); LP=lnp(P); C=[]; n=0
    while time.time()-t0<50:
        for h in (0,1):
            A=np.arange(h,W,2); B=P[1-h::2]
            if rng.random()<.35: g=rng.integers(len(B),size=(len(A),2)); Q=P[A]+(B[g[:,0]]-B[g[:,1]])*(1. if rng.random()<.1 else .5)+1e-7*rng.normal(size=(len(A),13))*S; lz=0
            else: z=((1+rng.random(len(A)))**2)/2; Q=B[rng.integers(len(B),size=len(A))]; Q=Q+(P[A]-Q)*z[:,None]; lz=12*np.log(z)
            q=lnp(Q); ac=np.log(rng.random(len(A)))<q-LP[A]+lz; P[A[ac]]=Q[ac]; LP[A[ac]]=q[ac]
        n+=1; C.append(P.copy())
    C=np.array(C)[len(C)//3:]; h1,h2=C[:len(C)//2,:,0].ravel(),C[len(C)//2:,:,0].ravel(); X=C.reshape(-1,13); N=['tc','T14','b','k','vsini','lam','gam','slope','curve','lnj','t0','o','os']
    q=lambda a: '%.4f (%.4f to %.4f; 3 sigma %.4f to %.4f)'%tuple(np.percentile(a,[50,15.87,84.13,.135,99.865]))
    print('== %s | steps %d | best chi2 %.1f for 44 velocities, steady drift alone %.0f | light scatter %.2f mmag'%(name,n,chi,drift(),s0))
    print(' middle BJD 2459404 +',q(X[:,0]),'| halves %.4f %.4f'%(np.median(h1),np.median(h2)))
    for nm,a in (('length h',X[:,1]*24),('b',X[:,2]),('Rp/Rs',X[:,3]),('v sin i km/s',X[:,4]/1000),('tilt deg',np.degrees(X[:,5])),('slope m/s/d',X[:,7]+2*X[:,8]*(X[:,0]-.8)),('curvature',X[:,8]),('TESS middle - 2459054.313',X[:,10])): print('  ',nm,q(a))
    return X
def drift():
    w=1/e; A=np.c_[np.ones(44),t-.8]*w[:,None]; return np.sum((v*w-A@np.linalg.lstsq(A,v*w,rcond=None)[0])**2)
X=run('steady drift'); CUR=True; Y=run('curved drift allowed')
# periods: of the 17 that fit the two dips, those that also put a crossing at the ESPRESSO time
T1,T2=2459054.313+X[:,10],2459404+X[:,0]; P1=T2-T1; print('TESS middle %.4f +- %.4f | ESPRESSO middle %.4f +- %.4f | between them %.4f +- %.4f d'%(T1.mean(),T1.std(),T2.mean(),T2.std(),P1.mean(),P1.std()))
N=(T2+2*P1); print('June 2023 dip predicted at %.4f +- %.4f'%(N.mean(),N.std())); allp=[float(r['period_d']) for r in csv.DictReader(open(os.path.join(HERE,'periods.csv')))]
off=lambda p: abs(P1.mean()/p-round(P1.mean()/p)); left=[p for p in allp if off(p)<.01]; print('periods left:',left,'| the others miss the crossing by at least %.2f of an orbit'%min(off(p) for p in allp if p not in left)); ms=[round(350.48/p) for p in left]
PB,ET=P1.mean(),T1.mean(); rows=[]
for m in ms:
    p=PB/m; k=np.arange(1,80)
    for c in T2.mean()+k*p:
        if 2461406.5<=c<2461771.5: rows.append((c,p))
mon=np.cumsum([0,31,28,31,30,31,30,31,31,30,31,30,31])
def utc(c): x=c-2461406.5-69.2/86400; q=int(x); mo=int(np.searchsorted(mon,q,side='right')); h=int(round((x-q)*1440)); return '2027-%02d-%02d %02d:%02d'%(mo,q-mon[mo-1]+1,h//60%24,h%60)
with open(os.path.join(HERE,'next_dips_2027.csv'),'w',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(['bjd_tdb','date_utc_approx','period_d','uncertainty_d'])
    for c,p in sorted(rows): n=(c-T2.mean())/PB; w.writerow(['%.3f'%c,utc(c),'%.4f'%p,'%.3f'%np.std(T2+n*P1)])
# mass: the pull on the star in mid-crossing is G m / r^2, and the speed of the crossing gives the distance r for every eccentricity
G,MS,RS,MJ=6.674e-11,1.989e30,6.957e8,1.898e27; n=len(Y); R=rng.normal(.986,.05,n)*RS; M=rng.normal(.93,.06,n)*MS; T14,b,k=Y[:,1]*86400,Y[:,2],Y[:,3]; sl=-(Y[:,7]+2*Y[:,8]*(Y[:,0]-.8))/86400
vt=2*np.sqrt((1+k)**2-b**2)*R/T14; qq=lambda a: np.nanpercentile(a,[50,2.5,97.5]); print('crossing speed km/s %.0f (%.0f-%.0f)'%tuple(qq(vt/1e3)),'| size %.1f (%.1f-%.1f) Earth radii'%tuple(qq(k*R/6.371e6)))
with open(os.path.join(HERE,'mass_by_period.csv'),'w',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(['period_d','lowest_eccentricity','low_95','high_95','largest_mass_jupiter','low_95','high_95','mass_at_e_0.8','mass_at_e_0.9'])
    for m in ms:
        P=PB/m*86400; a=(G*M*P*P/4/np.pi**2)**(1/3); g=vt/(2*np.pi*a/P); e0=np.abs(g*g-1)/(g*g+1)
        def mass(x): r=a*np.sqrt(1-x*x)/g; return np.where((x>=e0-1e-9)&(a*(1-x)>2*R),sl*r*r/G/MJ,np.nan)
        z=['%.4f'%(P/86400)]+['%.2f'%q for q in qq(e0)]+['%.1f'%q for q in qq(mass(e0))]+['%.1f'%np.nanmedian(mass(x)) for x in (.8,.9)]; w.writerow(z); print(z)
