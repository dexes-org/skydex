"""2000 CO114: best orbit + 24 clones, Sun + 4 giant planets (WHFast, dt 0.5 yr), barycentric a, e, i every 50,000 yr.   dyn.py IN OUT NPROC Myr [dt]"""
import sys,json,numpy as np,rebound;A=sys.argv;D=json.load(open(A[1]));TM=float(A[4])*1e6;DT=float(A[5] if len(A)>5 else .5);NT=int(TM/5e4)+1
def one(J):
    s=rebound.Simulation();s.G=4*np.pi**2*(0.01720209895*365.25/(2*np.pi))**2;s.integrator='whfast';s.dt=DT
    for m,r,v in D['P']:s.add(m=m,x=r[0],y=r[1],z=r[2],vx=v[0],vy=v[1],vz=v[2])
    s.N_active=5;s.move_to_com();r=np.radians
    for j in J:
        a,e,i,n,w,M=D['T'][j];s.add(m=0,primary=s.com(0,5),a=a,e=e,inc=r(i),Omega=r(n),omega=r(w),M=r(M))
    E0=s.energy();Z=np.full((len(J),NT,3),np.nan)
    for k,t in enumerate(np.linspace(0,TM,NT)):
        s.integrate(t,exact_finish_time=0);c=s.com(0,5)
        for j in range(len(J)):
            o=s.particles[5+j].orbit(primary=c);Z[j,k]=o.a,o.e,np.degrees(o.inc)
    return J,Z,abs(s.energy()/E0-1)
if __name__=='__main__':
    from multiprocessing import get_context;n=int(A[3]);N=len(D['T']);Z=np.zeros((N,NT,3))
    with get_context('fork').Pool(n) as p:
        for J,z,dE in p.imap_unordered(one,[list(range(k,N,n)) for k in range(n)]):Z[J]=z;print('dE %.1e'%dE,flush=True)
    np.savez_compressed(A[2],Z=Z.astype('f4'));a,e=Z[:,:,0],Z[:,:,1];q=a*(1-e)
    for j in range(N):print(j,'start %.2f'%a[j,0],'a %.1f-%.1f'%(a[j].min(),a[j].max()),'end %.1f'%a[j,-1],'q %.1f-%.1f'%(q[j].min(),q[j].max()),'first 10 Myr a %.1f-%.1f'%(a[j,:201].min(),a[j,:201].max()),'i %.1f-%.1f'%(Z[j,:,2].min(),Z[j,:,2].max()))
    c=(np.abs(a-a[:,:1])>1.5);print('a moves by more than 1.5 au within 10 Myr: %d of %d; within the run: %d'%(c[:,:201].any(1).sum(),N,c.any(1).sum()))
