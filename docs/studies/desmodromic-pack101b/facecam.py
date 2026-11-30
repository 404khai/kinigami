from solids import *
def law(a):
    b=np.mod(a,180.)
    return np.where(b<94,ej(b),np.where(b<171,5.5*(171-b)/77,0.))
def rings():
    # Developed conjugate axial end faces. Envelope of oversize radial pin across the
    # tangential width, including the 45-degree slope transition. The opposite flank
    # is a separate crown, not just an animation/command or open one-sided ramp.
    ans=[]
    for side in (0,1):
        rows=[]
        for b in np.arange(0,360,.5):
            ds=np.linspace(-degrees(asin(.50/7.95)),degrees(asin(.50/7.95)),101)
            x=-2.48-law(b+ds);h=np.sqrt(np.maximum(0,.50**2-(7.95*np.sin(np.radians(ds)))**2))
            lo,hi=((WX+.60,min(x-h)-.035) if side==0 else (max(x+h)+.035,-1.72))
            # b=-body angle about X
            rows.append([[v,r*sin(radians(b)),r*cos(radians(b))] for v,r in [(lo,8.),(hi,8.),(hi,9.15),(lo,9.15)]])
        f=[];vs=np.array(rows).reshape(-1,3);N=len(rows)
        for k in range(N):
            for j in range(4):
                a=4*k+j;b=4*k+(j+1)%4;c=4*((k+1)%N)+(j+1)%4;d=4*((k+1)%N)+j
                f.extend([[a,b,c],[a,c,d]])
        try:q=xyzmesh(vs,f)
        except AssertionError:q=xyzmesh(vs,np.array(f)[:,::-1])
        ans.append(q)
    return ans
def replace(v):
    low,hi=rings()
    del v['dual flank drum']
    v['eject driving face crown']=(hi,'bronze','cam')
    v['eject return face crown']=(low,'bronze','cam')
    # opposed external drive straps on the back of the crowns, clear of both active pins.
    for a in (40,220):
        strap=rx(B(-9.2,-1.77,-.66,.66,9.05,9.55),a)
        v['crown strap '+str(a)]=(diff(strap,low,hi),'bronze','cam')
    return v
