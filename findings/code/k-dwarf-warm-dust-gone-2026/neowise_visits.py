# visit table, comparison stars, position of the changing light. Own code.
import sys,numpy as np,pandas as pd
g=pd.read_parquet('gsrc.parquet'); g=g[g.same].set_index('star')
def run(n,pr=True):
    s=g.loc[n]; x=pd.read_parquet(f'neo_{n}.parquet'); x=x[(x.qual_frame>0)&x.w2mpro.notna()&x.w1mpro.notna()].copy(); c=np.cos(np.radians(s.dec))
    yr=2000+(x.mjd-51544.5)/365.25; x['yr']=yr
    dx=((x.ra-s.ra)*c*3600-s.pmra*(yr-2017.5)/1e3); dy=((x.dec-s.dec)*3600-s.pmdec*(yr-2017.5)/1e3); x['dx']=dx; x['dy']=dy
    m=x[np.hypot(dx,dy)<2.0].sort_values('mjd').copy(); v=(m.mjd.diff()>40).cumsum(); m['v']=v
    # comparison: other stars grouped by allwise_cntr, same brightness +-0.7 in W2
    from scipy.spatial import cKDTree
    aw=pd.read_parquet(f'aw_{n}.parquet'); aw=aw[(aw.w2mpro-x[np.hypot(dx,dy)<2.0].w2mpro.median()).abs()<1.0]; aw=aw[(aw.cc_flags.astype(str)=='0000')&(aw.ext_flg<2)&(aw.nb==1)&(abs(aw.ra-s.ra)*c<.11)&(abs(aw.dec-s.dec)<.11)]
    P=lambda q:np.c_[(q.ra-s.ra)*c*3600,(q.dec-s.dec)*3600]; dd,ii=cKDTree(P(aw)).query(P(x),distance_upper_bound=1.5); x['allwise_cntr']=np.where(np.isfinite(dd),np.append(aw.cntr.astype(str).values,'-')[ii],'-')
    o=x[(np.hypot(dx,dy)>20)&(x.allwise_cntr!='-')]; med=o.groupby('allwise_cntr').agg(w1=('w1mpro','median'),w2=('w2mpro','median'),n=('mjd','size')); M1,M2=m.w1mpro.median(),m.w2mpro.median()
    k=med[(med.n>.6*len(m))&(abs(med.w2-M2)<.8)&((med.w1-med.w2)<.25)].index; o=o[o.allwise_cntr.isin(k)].copy(); edges=m.groupby('v').mjd.agg(['min','max'])
    o['v']=-1
    for i,e in edges.iterrows(): o.loc[(o.mjd>e['min']-8)&(o.mjd<e['max']+8),'v']=i
    o=o[o.v>=0]; q=o.groupby(['allwise_cntr','v'])[['w1mpro','w2mpro']].median(); q=q-q.groupby('allwise_cntr').transform('median')
    R=[]
    for i,t in m.groupby('v'):
        z=q.xs(i,level='v') if i in q.index.get_level_values('v') else q.iloc[:0]; sc=lambda a:1.48*np.nanmedian(abs(a-np.nanmedian(a)))
        R.append(dict(yr=t.yr.mean(),n=len(t),W1=t.w1mpro.median(),e1=sc(t.w1mpro)/len(t)**.5,W2=t.w2mpro.median(),e2=sc(t.w2mpro)/len(t)**.5,lo=t.w2mpro.max(),hi=t.w2mpro.min(),dx=t.dx.median(),dy=t.dy.median(),cc=''.join(sorted(set(t.cc_flags.astype(str))))[:12],nc=len(z),c1=z.w1mpro.median(),s1=sc(z.w1mpro),c2=z.w2mpro.median(),s2=sc(z.w2mpro)))
    R=pd.DataFrame(R)
    f=10**(-.4*R.W2); A=np.c_[np.ones(len(R)),1/f*f.median()]; 
    # extra light at offset D from star: centroid = P + D(1-c/f)
    out=[]
    for z in(R.dx,R.dy):
        p,res,_,_=np.linalg.lstsq(A,z,rcond=None); rs=np.std(z-A@p,ddof=2); C=np.linalg.inv(A.T@A)*rs**2; c0=f.min()/f.median(); out.append((-p[1]/c0,C[1,1]**.5/c0))
    if pr: print('STAR',n,'comparison',len(k)); print(R.round(3).to_string()); print('extra light offset E %.2f+-%.2f  N %.2f+-%.2f arcsec'%(*out[0],*out[1]))
    return R
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
