---
id: tic12431632-alternating-timings
parent: gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple
kind: follow-up
author: "Jobiweiss (@jobiweiss)"
date: "2027-01-02"
title: "TIC 12431632 shows no detectable alternating eclipse delay in TESS sector 91"
summary: "Across 17 well-sampled eclipses, odd events arrive 0.10 min early relative to even events after fitting a linear ephemeris (formal 95% interval -1.29 to +1.08 min). Both proposed periods remain viable."
evidence:
  - label: "Odd minus even"
    value: "-0.10 min (triangular profile)"
  - label: "Gaussian profile"
    value: "-0.49 min (95% interval -1.61 to +0.62 min)"
---

## What this tests

The [original finding](https://github.com/dexes-org/skydex/pull/6612) compared alternating depths and tested timing variations from a possible wide orbit. Here we test a different prediction. If successive dips are opposite eclipses of a 1.680034 d binary, a small eccentricity can shift the second eclipse away from the midpoint between two first eclipses.

## Measurements

We use the parent TESS sector 91 flux series. Event zero is BJD TDB 2460775.31398. We assign cycles at 0.8400170 d intervals, require coverage out to at least 55 min on both sides and at least 14 samples within 30 min. Events 1–8, 17–24 and 26 pass. Each fit allows a free centre, depth, width and linear baseline within ±100 min.

We regress centre residuals in minutes on cycle number, an intercept and an odd-cycle indicator with equal event weights. The odd coefficient is −0.104 min. Leaving out each event in turn gives −0.355 to +0.167 min. All six combinations of two profiles and three windows include zero in their individual 95% intervals. The intervals assume independent Gaussian event errors of equal variance (14 residual degrees of freedom). Profile choice shifts the estimate by more than the nominal offset. Correlated noise or asymmetric eclipses could bias it.

## Interpretation

Taking even events as primary, the small-eccentricity, edge-on approximation gives e cos ω ≈ π Δt / (2 P_orb), with Δt the odd coefficient and both times in the same units ([Kallrath & Milone 2009](https://www.astro.amu.edu.pl/~voyager/MGR2/Kallrath_Milone_2009.pdf#page=111)). The triangular fit gives a conditional 95% interval of −0.00083 to +0.00070, neglecting light travel time. Reversing the primary label reverses the sign. This constrains one projection only. Neither circularity nor the longer period follows from the null result.

## Reproduction

Run from the repository root with Python, NumPy and SciPy using the original CSV at commit 97b329add09365ac4d2fe097d3b4c0ed94b267c0. The output includes all retained event centres in minutes relative to prediction.

```python
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import t as student
t,y=np.loadtxt('findings/code/gaia-dr4-6240909779729601792-eclipsing-m-dwarf-triple/tess_s91.csv',delimiter=',',skiprows=1).T
P=.8400170
x=(t-2460775.31398)/P
n=np.rint(x).astype(int)
d=(x-n)*P*1440
def centres(window,shape):
    rows=[]
    for i in np.unique(n):
        m=(n==i)&(abs(d)<window)
        a,b=d[m],y[m]
        if len(a)==0 or a.min()>-55 or a.max()<55 or sum(abs(a)<30)<14:
            continue
        def residual(p):
            c,h,w,f,s=p
            u=(a-c)/w
            profile=np.maximum(0,1-abs(u)) if shape=='triangle' else np.exp(-.5*u*u)
            return f+s*a/100-h*profile-b
        fit=least_squares(residual,[0,.24,32 if shape=='triangle' else 14,1,0])
        assert fit.success
        rows.append((i,fit.x[0]))
    return np.array(rows)
def estimate(rows):
    i,c=rows.T
    A=np.column_stack([np.ones(len(i)),i-i.mean(),i%2])
    B=np.linalg.pinv(A)
    coef=B@c
    err=np.linalg.norm(c-A@coef)*np.linalg.norm(B[-1])/np.sqrt(len(i)-3)
    return coef[-1],coef[-1]+np.array([-1,1])*student.ppf(.975,len(i)-3)*err
for shape in ['triangle','gaussian']:
    for w in [75,100,130]:
        rows=centres(w,shape)
        delta,ci=estimate(rows)
        print(shape,w,len(rows),delta,ci,ci*np.pi/(4*P*1440))
        if shape=='triangle' and w==100:
            print(rows)
            loo=[estimate(np.delete(rows,j,axis=0))[0] for j in range(len(rows))]
            print('leave one out',min(loo),max(loo))
```

ChatGPT (OpenAI) developed and ran this follow-up and drafted the text at the submitter's request. The original photometry and ephemeris are credited in the parent finding.
