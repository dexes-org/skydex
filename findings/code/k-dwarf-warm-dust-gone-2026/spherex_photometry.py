# SPHEREx differential aperture photometry against like stars at the same wavelength in the same image (own code, no PSF model).
# usage sxa.py star [aperture radius px] ; needs exp_<star>.parquet (key list made at home)
import sys,warnings; warnings.simplefilter('ignore')
from hdr import *; from astropy.wcs import WCS; from scipy.interpolate import RegularGridInterpolator as RG; from scipy.spatial import cKDTree; import io
n=sys.argv[1]; RAD=float(sys.argv[2]) if len(sys.argv)>2 else 2.0; BAND=25; N=2040
g=pd.read_parquet('gsrc.parquet'); g=g[g.same].set_index('star').loc[n]; aw=pd.read_parquet(f'aw_{n}.parquet'); c0=np.cos(np.radians(g.dec))
aw['x']=(aw.ra-g.ra)*c0*3600; aw['y']=(aw.dec-g.dec)*3600; aw=aw[aw.w2mpro.notna()&aw.w1mpro.notna()].reset_index(drop=True)
T_=cKDTree(aw[['x','y']].values); me=int(T_.query([0,0])[1]); m2=aw.w2mpro[me]
if n=='1': cen=(aw[['x','y']].iloc[[me,int(aw[(np.hypot(aw.x,aw.y)>5)&(np.hypot(aw.x,aw.y)<14)].index[0])]])
else: cen=aw[['x','y']].iloc[[me]]
mem=list(cen.index); f_=lambda d:(309.54e3*10**(-.4*d.w1mpro),171.787e3*10**(-.4*d.w2mpro))
LO=float(sys.argv[3]) if len(sys.argv)>3 else 1.3; LIM=float(sys.argv[4]) if len(sys.argv)>4 else .06
b=aw[(aw.w2mpro>m2-LO)&(aw.w2mpro<m2+.8)&(aw.cc_flags.astype(str)=='0000')&(aw.ext_flg==0)&(aw.nb==1)&(aw.w1mpro-aw.w2mpro).between(-.12,.12)&(aw.var_flg.astype(str).str[0].isin(list('n0123')))]
ok=[]
for i,r in b.iterrows():
    j=[k for k in T_.query_ball_point([r.x,r.y],45) if k!=i]
    if sum(10**(-.4*(aw.w2mpro[k]-r.w2mpro)) for k in j)<LIM and np.hypot(r.x,r.y)>90: ok.append(i)
b=aw.loc[ok]; print(n,'W2 %.2f'%m2,'pool of comparison stars',len(b),'aperture',RAD)
Z0=[1594,1024,666.7,309.54,171.787]; CC=['j_m_2mass','h_m_2mass','k_m_2mass','w1mpro','w2mpro']; LW=np.log([1.235,1.662,2.159,3.3526,4.6028]); CT=aw.j_m_2mass[me]-aw.k_m_2mass[me]; b=b[b[CC].notna().all(axis=1)&(abs(b.j_m_2mass-b.k_m_2mass-CT)<.3)]; print('same colour',len(b))
WV={}
def wave(D,k):
    if D not in WV:
        q=fits.open(io.BytesIO(S().get(B+k,timeout=90).content))['WCS-WAVE'].data[0]; WV[D]=RG((q['Y'],q['X']),q['VALUES'][...,0],bounds_error=False,fill_value=None)
    return WV[D]
s5=(np.arange(5)-2)/5.
def ap(z,x,y0,y):   # z strip, y0 first row
    X,Y=int(round(x)),int(round(y))-y0; R=10
    if X<R or X>=N-R or Y<R or Y>=z.shape[0]-R: return np.nan,np.nan,np.nan
    q=z[Y-R:Y+R+1,X-R:X+R+1]; yy,xx=np.mgrid[-R:R+1,-R:R+1]; dx,dy=x-X,y-y0-Y
    w=sum((np.hypot(xx+a-dx,yy+b_-dy)<RAD) for a in s5 for b_ in s5)/25.; rr=np.hypot(xx-dx,yy-dy); bg=q[(rr>5)&(rr<9.5)]; bg=bg[np.isfinite(bg)]
    if (~np.isfinite(q[w>0])).any() or len(bg)<60: return np.nan,np.nan,np.nan
    m=np.median(bg); m=np.median(bg[abs(bg-m)<3*1.48*np.median(abs(bg-m))]); p=np.nan_to_num(q-m); F=(p*w).sum(); k=rr<1.9; t=np.clip(p,0,None)*k
    return F,(t*(xx-dx)).sum()/t.sum(),(t*(yy-dy)).sum()/t.sum()
def one(k):
    try:
        h0=S().get(B+k,headers={'Range':'bytes=2880-48959'},timeout=30).content; i=[m.start() for m in re.finditer(b'END {77}',h0)][0]; n0=2880+((i+80+2879)//2880)*2880; h=fits.Header.fromstring(h0[:i+80].decode('latin1')); w=WCS(h,key=' ')
        yr=2000+(h['MJD-AVG']-51544.5)/365.25; t=(yr-2010.5)/3600e3
        sk=lambda d:w.all_world2pix(g.ra+d.x.values/3600/c0,g.dec+d.y.values/3600,0,quiet=True)
        X,Y=sk(cen); pmx,pmy=g.pmra*t,g.pmdec*t; X,Y=w.all_world2pix(g.ra+cen.x.values/3600/c0+pmx/c0,g.dec+cen.y.values/3600+pmy,0,quiet=True); x,y=X.mean(),Y.mean()
        if not(14<x<N-14 and 14<y<N-14): return None
        ya=max(0,int(y)-BAND-11); yb=min(N,int(y)+BAND+12); r=S().get(B+k,headers={'Range':f'bytes={n0+ya*N*4}-{n0+yb*N*4-1}'},timeout=60); z=np.frombuffer(r.content,'>f4').reshape(-1,N).astype(float)
        D=int(re.search(r'_\dD(\d)_',k)[1]); W=WV[D]; pr=lambda d,l:float(np.exp(np.interp(np.log(l),LW,[np.log(z_*1e3)-.4*np.log(10)*d[c_] for z_,c_ in zip(Z0,CC)])))
        F,dx,dy=ap(z,x,ya,y); l=float(W((y+1,x+1))); pred=sum(pr(aw.loc[j],l) for j in mem)
        bx,by=sk(b); q=(bx>12)&(bx<N-12)&(abs(by-y)<BAND)&(by>12)&(by<N-12); bb=b[q]; C=[]
        for (j,d),xx,yy in zip(bb.iterrows(),bx[q],by[q]):
            f,_,_=ap(z,xx,ya,yy); ll=float(W((yy+1,xx+1)))
            if np.isfinite(f) and abs(ll/l-1)<.02: C.append(f/pr(d,ll))
        C=np.array(C)
        if len(C)<(4 if LIM<.1 else 3) or not np.isfinite(F): return None
        md=np.median(C); sd=1.48*np.median(abs(C-md))/md; return dict(k=k.split('/')[-1],D=D,mjd=h['MJD-AVG'],lam=l,r=F/pred/md,nc=len(C),sc=sd,dx=dx,dy=dy)
    except Exception as e: return dict(k=k,err=repr(e)[:100])
if __name__=='__main__':
    e=pd.read_parquet(f'exp_{n}.parquet'); K=list(e.key); K+=[k.replace(f'/{D}/level2',f'/{D-3}/level2').replace(f'D{D}_',f'D{D-3}_') for k in K for D in(5,6) if f'D{D}_' in k]
    for D in(2,3,4,5,6):
        q=[k for k in K if f'D{D}_' in k]; q and wave(D,q[0])
    with ThreadPoolExecutor(24) as ex: R=[r for r in ex.map(one,K) if r]
    d=pd.DataFrame(R); 
    if 'err' in d: print('errors',d.err.notna().sum(),d.err.dropna().unique()[:3]); d=d[d.err.isna()]
    d.to_parquet(f'sxb_{n}_{RAD:g}.parquet'); print(len(K),'images',len(d),'used; comparison stars per image',d.nc.median())
    d['t']=2000+(d.mjd-51544.5)/365.25; d['ep']=(d.sort_values('t').t.diff()>.12).cumsum()
    for ep,q in d.groupby('ep'):
        o=[]
        for a,b_ in((1.1,1.5),(1.5,1.9),(1.9,2.4),(2.4,2.8),(2.8,3.2),(3.2,3.6),(3.6,4.),(4.,4.4),(4.4,4.8),(4.8,5.05)):
            v=q[q.lam.between(a,b_)].r; o.append('%.1f:%.2f+-%.2f(%d)'%(a,v.median(),1.25*max(1.48*(v-v.median()).abs().median(),.02)/len(v)**.5,len(v)) if len(v)>1 else '%.1f: -'%a)
        print('%.2f-%.2f'%(q.t.min(),q.t.max()),' '.join(o))
