"""Frictionless normal contact of a finite log-crowned roller and convex toe."""
import json,sys
from pathlib import Path
from math import pi,sin,radians
import numpy as np
from scipy.fft import rfft2,irfft2,next_fast_len

E=210000/(2*(1-.30**2))
def crown(t):
    return -.00014*np.log1p(-(t/1.501)**2)+np.maximum(abs(t)-1.36,0)**2/12

def bem(F,tilt,n,shift=0.,R=3.,form=0.):
    nx=n;nt=3*n;low=max(-1.50,-1.48-shift);high=min(1.50,1.48-shift)
    dx=.18/nx;dt=(high-low)/nt
    x=((np.arange(nx)+.5)*dx-.09)[:,None];t=(np.arange(nt)+.5)*dt+low
    # Opposed convex osculating arcs; indentation from simultaneous surface tangency.
    rr=1.50-crown(t)-form*(t/1.48)**2
    H=(R-np.sqrt(R**2-x*x))+(1.50-np.sqrt(rr**2-x*x))+sin(radians(tilt))*t
    m,k=next_fast_len(2*nx),next_fast_len(2*nt)
    xx=np.minimum(np.arange(m),m-np.arange(m))[:,None]*dx
    tt=np.minimum(np.arange(k),k-np.arange(k))[None,:]*dt
    def P(a,b):return a*np.arcsinh(b/abs(a))+b*np.arcsinh(a/abs(b))
    K=rfft2((P(xx+dx/2,tt+dt/2)-P(xx-dx/2,tt+dt/2)-P(xx+dx/2,tt-dt/2)+P(xx-dx/2,tt-dt/2))/(pi*E))
    def defl(p):return irfft2(K*rfft2(p,s=(m,k)),s=(m,k))[:nx,:nt]
    target=F/(dx*dt);L=K.real.max()
    p=np.zeros_like(H);y=p.copy()
    for i in range(5001):
        v=y-(defl(y)+H)/L;a=np.sort(v.ravel())[::-1];avg=(np.cumsum(a)-target)/np.arange(1,len(a)+1)
        q=np.maximum(v-avg[np.where(a>avg)[0][-1]],0);y=q+(i/(i+3))*(q-p);p=q
        if i%25==0:
            g=defl(p)+H;res=(g*p).sum()/target-g.min()
            if res<3e-10:break
    mask=p>.01*p.max()
    return dict(F=F,tilt_deg=tilt,n=[nx,nt],endplay=shift,sleeve_toe_R=R,form=form,peak_MPa=p.max(),
        x_halfwidth_mm=x[mask.any(axis=1)].max()+dx/2,t_footprint=[min(t[mask.any(axis=0)])-dt/2,max(t[mask.any(axis=0)])+dt/2],
        outer_row_peak_MPa=max(p[:,0].max(),p[:,-1].max()),force_error_N=abs(p.sum()*dx*dt-F),
        complementarity_mm=res,iterations=i+1)
if __name__=='__main__':
    f=json.loads(Path('load85.json').read_text())['cases']['0.0']['cage45_table']['F']
    tests=[(f,0,0,3),(f,.10,0,3),(f,.25,0,3),(f,1.,0,3),(f,.25,.06,3),
           (f,0,.06,3),(60.,0,0,3),(65.941,0,0,3),(f,0,0,2.5)]
    from scipy.optimize import brentq
    print(json.dumps(dict(label='exploratory',crown_at_1p5=crown(1.5),centered_tilt_1000MPa_deg={
        str(n):brentq(lambda a:bem(f,a,n)['peak_MPa']-1000.,0.,.10,xtol=1e-6) for n in (48,72)},
        form_sensitivity=[bem(f,0,72,form=delta) for delta in (-.0004,-.0002,.0002,.0004)],
        edge_sensitivity=[bem(f,.25,72,-.06)],rows=[
        bem(F,a,n,shift,R) for F,a,shift,R in tests for n in ([48,72,96] if a==0 and F==f and shift==0 and R==3 else [48,72])]),indent=2))
