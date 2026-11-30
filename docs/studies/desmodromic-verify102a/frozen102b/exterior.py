"""Continuous internal certificates for the old cover and bevel interference pairs."""
from audit import *
def compare():
    rows={}
    def certify(a,b,l,h,var,v_per_deg):
        cells=[]
        def one(lo,hi):
            t=.5*(lo+hi);p=poses(t,0) if var=='cam' else poses(0,t)
            cost=v_per_deg*(hi-lo)/2
            g=posed(a,p).min_gap(posed(b,p),min(2.,cost+.03))
            if g-cost>1e-7 or hi-lo<.001:cells.append([lo,hi,g,g-cost])
            else:one(lo,t);one(t,hi)
        one(l,h)
        rows[a+' | '+b]=dict(axis=var,velocity_bound_mm_per_deg=v_per_deg,minimum_certified_gap_mm=min(c[3] for c in cells),cells=cells)
    for a in ['tail with three V keys','yoke','yaw output wheel']:
        q=np.asarray(v[a][0].to_mesh64().vert_properties[:,:2]);r=np.linalg.norm(q-[AX,0],axis=1).max()
        for b in ['upper cover','lower cover']:certify(a,b,-15.,15.,'yaw',r*pi/180)
    # Wheel is confined to R=13.75 or less about X; each miter vertex
    # sweeps its own circle about Y. Direct Y separation except near the
    # bevel's nose, where use the X-oriented infinite wheel cylinder.
    cap=cylinder('x',-9.41-.0001,-3.41+.0001,(13.75+.0001)/cos(pi/128),n=128)
    # Wheel circumscribed by cap. Bound full bevel spin by lathed solid
    # generated from the convex hull of axial station/radius samples.
    from scipy.spatial import ConvexHull
    mesh=np.asarray(v['worm bevel'][0].to_mesh64().vert_properties)[:,:3]
    r=np.hypot(mesh[:,0]+6.41,mesh[:,2]-15.)/cos(pi/128)+.0001
    pr=np.vstack([np.c_[r,mesh[:,1]],np.c_[np.zeros(len(r)),mesh[:,1]]])
    env=poly(pr[ConvexHull(pr).vertices]).revolve(128).rotate([-90,0,0]).translate([-6.41,0,15])
    dg=cap.min_gap(env,3.)
    save('exterior',yaw_cover_certificates=rows,wheel_bevel_lower_bound_mm=dg,wheel_bevel_envelope_positive_mm3=max(0,(cap^env).volume()),scope='Entire own-yaw interval, individual worst-vertex speed bound and midpoint surface distance; entire wheel/bevel spins via axisymmetric containing solids. Bounds apply to faceted nominal stock only.')
if __name__=='__main__':compare()
