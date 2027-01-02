"""Find the Swift pointings covering J0821 in the HEASARC public bucket by reading the first bytes of each cleaned PC event file."""
import requests,re,zlib,sys,numpy as np,concurrent.futures as cf
S='https://nasa-heasarc.s3.amazonaws.com/';s=requests.Session();s.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=48,max_retries=3))
def ls(p,d='/'):
    o=[];t=None
    while 1:
        q={'list-type':2,'prefix':p,'delimiter':d}
        if t:q['continuation-token']=t
        x=s.get(S,params=q,timeout=30).text;o+=re.findall('<Prefix>([^<]+)</Prefix>',x)[1:]+re.findall('<Key>([^<]+)</Key>',x);m=re.search('<NextContinuationToken>([^<]+)',x)
        if not m:return o
        t=m[1]
def one(p):
    try:
        k=[x for x in ls(p+'xrt/event/') if re.search(r'xpc.*po_cl\.evt',x)]
        if not k:return
        b=s.get(S+k[0],headers={'Range':'bytes=0-9000'},timeout=30).content;h=zlib.decompressobj(31).decompress(b).decode('latin1') if k[0].endswith('gz') else b.decode('latin1')
        g=lambda n:float(re.search(n+r"\s*=\s*([-\d.E+]+)",h)[1]);ra,de=g('RA_PNT'),g('DEC_PNT');d=np.hypot((ra-125.3516)*.915,de-23.8002)*60
        return d,k[0],re.search("OBJECT  = '([^']+)",h)[1]
    except Exception as e:return 999,p,repr(e)[:60]
if __name__=='__main__':
    P=ls(f'swift/data/obs/{sys.argv[1]}/');print(len(P),P[:2])
    with cf.ThreadPoolExecutor(40) as ex:R=[r for r in ex.map(one,P) if r]
    print(len(R),'with PC;errors',sum(r[0]==999 for r in R));[print(r) for r in sorted(R)[:3]]
