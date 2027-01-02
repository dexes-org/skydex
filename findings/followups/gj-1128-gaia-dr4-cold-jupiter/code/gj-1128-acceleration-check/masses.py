"""GJ 1128: which companion masses fit the Gaia positions (transits.csv), the parent's 27 Gaia velocities and approximate Hubble limits. About 20 s; needs numpy and pandas."""
import pathlib, numpy as np, pandas as pd
H=pathlib.Path(__file__).resolve().parent; Z=pd.read_csv(H/'transits.csv'); o=Z[['t_yr','psi_rad','parallax_factor','al_mas','al_err_mas']].values
base=lambda o: np.column_stack([np.sin(o[:,1]),np.cos(o[:,1]),o[:,2],o[:,0]*np.sin(o[:,1]),o[:,0]*np.cos(o[:,1])])
S,C=np.sin(o[:,1]),np.cos(o[:,1]); t=o[:,0]; rng=np.random.default_rng(0)
v=pd.read_csv(H.parents[3]/'code/gj-1128-gaia-dr4-cold-jupiter/gaia_dr4_rvs_epochs.csv'); tv=v.epoch_yr.values-2017.5; rv=v.radial_velocity_kms.values; ev=v.radial_velocity_error_kms.values
N=300000; Ms=.1765; d=6.505; out=[]
a=10**rng.uniform(np.log10(.5),2,N); m=10**rng.uniform(-1,np.log10(150),N); e=rng.beta(.867,3.03,N); ci=rng.uniform(-1,1,N); w,O,ph=rng.uniform(0,2*np.pi,(3,N)); P=np.sqrt(a**3/(Ms+m/1047.57)); q=m/1047.57/(Ms+m/1047.57)
def kep(tt,sl):
    M=2*np.pi*tt[None]/P[sl,None]+ph[sl,None]; E=M+e[sl,None]*np.sin(M)
    for _ in range(25): E=E-(E-e[sl,None]*np.sin(E)-M)/(1-e[sl,None]*np.cos(E))
    X=np.cos(E)-e[sl,None]; Y=np.sqrt(1-e[sl,None]**2)*np.sin(E); dE=2*np.pi/P[sl,None]/(1-e[sl,None]*np.cos(E)); return X,Y,-np.sin(E)*dE,np.sqrt(1-e[sl,None]**2)*np.cos(E)*dE
w2=np.zeros(N); lla=np.full(N,-1e99); llr=np.zeros(N); B=base(o); jit=[.03,.05,.07]
L=np.full((3,N),-1e99)
for k in range(0,N,10000):
    sl=slice(k,k+10000); X,Y,_,_=kep(t,sl); cw,sw,cO,sO=[g[sl,None] for g in(np.cos(w),np.sin(w),np.cos(O),np.sin(O))]; c=ci[sl,None]; A=(a*q/d*1000)[sl,None]
    u=X*cw-Y*sw; z=X*sw+Y*cw; sig=A*((u*cO-z*sO*c)*C+(u*sO+z*cO*c)*S)
    for i,j in enumerate(jit):
        iv=1/np.sqrt(o[:,4]**2+j*j); Q,_=np.linalg.qr(B*iv[:,None]); r=(o[:,3]-sig)*iv; r=r-(r@Q)@Q.T; L[i,sl]=-.5*(r**2).sum(1)+np.log(iv).sum()
    _,_,VX,VY=kep(tv,sl); k1=(a*q)[sl,None]*np.sqrt(1-c**2)*4.74047*(VX*sw+VY*cw); g=rv-k1; iw=1/ev**2; mu=(g*iw).sum(1)/iw.sum(); llr[sl]=-.5*((g-mu[:,None])**2*iw).sum(1)
lla=np.logaddexp.reduce(L,0); rho=a*1.0/d
def rep(n,l,pr=1,mk=True):
    W=np.exp(l-l.max())*pr*mk; W/=W.sum(); i=np.argsort(m); c=np.cumsum(W[i]); ia=np.argsort(a); ca=np.cumsum(W[ia]); qq=lambda z,c_,i_:[float(z[i_][np.searchsorted(c_,x)].round(2)) for x in(.025,.16,.5,.84,.975)]
    print('%-46s neff %5.0f  m %s a %s  P(<13)=%.3f P(13-75)=%.3f P(>75)=%.3f'%(n,1/(W**2).sum(),qq(m,c,i),qq(a,ca,ia),W[m<13].sum(),W[(m>=13)&(m<75)].sum(),W[m>=75].sum()))

sep=a*np.sqrt(1-(1-ci**2)*.5)/d   # typical projected separation, arcsec; mass limits below are rough conversions for an old star
def lim(far):
    x=np.full(N,1e9); x[sep>=.4]=75; x[sep>=1]=50; x[sep>=2]=40; x[sep>=3]=far; x[sep>=9]=75; return m<x
for far in (15,20,30):
    rep('+RVS + NICMOS, limit %d MJup beyond 3"'%far,lla+llr,1,lim(far)); rep('   same, mass m^-1.3',lla+llr,m**-.3,lim(far)); rep('   same, flat in mass',lla+llr,m,lim(far))
