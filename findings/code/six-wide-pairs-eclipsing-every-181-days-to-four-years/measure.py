# Usage: put the raw ZTF DR24 rows within 600 arcsec of a star (columns filterid, fieldid, rcid, objectid, nepochs,
# sep in arcsec and lightcurve with hmjd, mag, magerr, catflags) into work/z24/NAME.pkl, then run: python3 measure.py NAME
# Unflagged points only; nightly medians; the median shift of steady neighbor stars on the same part of the camera is taken out.
import pandas as pd,numpy as np,pickle,sys
def nights(l,k):
    h=np.asarray(l['hmjd']);m=np.asarray(l['mag']);e=np.asarray(l['magerr'])
    h,m,e=h[k],m[k],e[k]; d=np.floor(h).astype(int); o=np.argsort(h); h,m,e,d=h[o],m[o],e[o],d[o]; u=np.unique(d)
    return pd.DataFrame([(x,h[d==x].mean(),np.median(m[d==x]),np.sqrt(1/np.sum(1/e[d==x]**2)),(d==x).sum()) for x in u],columns=['d','t','m','e','n'])
def load(code,rad=300,dm=1.0,maxn=40):
    d=pd.read_pickle(f'work/z24/{code}.pkl'); out=[]
    for (f,fl,rc),g in d.groupby(['filterid','fieldid','rcid']):
        w=g[g.sep<1.6]
        if not len(w): continue
        i=w.nepochs.idxmax(); r=g.loc[i]; l=r.lightcurve; flags=np.asarray(l['catflags']); k=flags==0
        if k.sum()<5: continue
        s=nights(l,k); base=np.median(s.m)
        nb=[]; raw=[]
        c=g[(g.index!=i)&(g.sep>6)&(g.sep<rad)&(g.nepochs>.5*r.nepochs)].sort_values('sep')
        for _,q in c.iterrows():
            kk=np.asarray(q.lightcurve['catflags'])==0
            if kk.sum()<.4*k.sum(): continue
            mm=np.median(np.asarray(q.lightcurve['mag'])[kk])
            if not(-dm-1.0<mm-base<dm): continue
            x=nights(q.lightcurve,kk).set_index('d').m; x=x-x.median(); raw.append((q.objectid,q.sep,mm,x))
            if len(raw)>=maxn: break
        if raw:
            M=pd.concat([x for *_,x in raw],axis=1); sd=1.48*(M.sub(M.median(axis=1),axis=0)).abs().median(); good=(sd<max(.02,2*sd.median())).values; M=M.loc[:,good]
            sh=M.median(axis=1); nn=M.notna().sum(axis=1); sc=1.48*M.sub(sh,axis=0).abs().median(axis=1)/np.sqrt(nn.clip(lower=1))
            s['sh']=s.d.map(sh); s['nn']=s.d.map(nn).fillna(0); s['she']=s.d.map(sc)
        else: s['sh']=np.nan; s['nn']=0; s['she']=np.nan; M=None
        s['c']=s.m-s['sh'].fillna(0); s['fid']=f; s['field']=fl; s['rc']=rc; out.append(dict(fid=int(f),field=int(fl),rc=int(rc),sep=float(r.sep),n=int(r.nepochs),flagged=int((~k).sum()),s=s,nbM=M,h=np.asarray(l['hmjd']),m=np.asarray(l['mag']),fl=flags))
    return out
if __name__=='__main__':
    import glob,os,multiprocessing as mp
    os.makedirs('work/lc',exist_ok=True)
    def go(c): pickle.dump(load(c),open(f'work/lc/{c}.pkl','wb')); return c
    C=sys.argv[1:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob('work/z24/*.pkl'))]
    with mp.Pool(4) as p:
        for c in p.imap_unordered(go,C): print(c,end=' ',flush=True)
