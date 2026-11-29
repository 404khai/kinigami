"""Interval-separated finite parts; a feasible skewed free corridor, not a loaded solution."""
from front85 import *
from math import *
from scipy.optimize import brentq
from functools import lru_cache
import json

def midheight(u):
    # Center set interior at 0.026 mm below the exact working center curve.
    q=brentq(lambda q:q+.026*sin(at(q)[1])-u,u-.04,u+.04)
    r,a=at(q);return r-.026*cos(a)
def shifts(ph,t):
    c=.245*(1-t) if ph=='DRAW' else .245*t if ph=='RESET' else .245
    s=-4.60*t if ph=='UNLOCK' else -4.60 if ph=='PARK' else 0.
    x=-4.245+c;z=midheight(x-s)
    return {'sleeve':np.array([s,0,0]),'cage':np.array([c,0,0]),'fixed':np.zeros(3),
            'guest':np.zeros(3),'roll':np.array([c,z-G0,0])}
def run():
    b=book();A='slotted sleeve and skirt';C='rail-free cage';J='journal endplay hull';P='guest tri-flat pin';F='V plate'
    plate_trim=h.ring((-9.101,-8.449),6.24,12.)
    b.put('reduced cage',b[C][0]-plate_trim,'cage');D='reduced cage'
    # Minkowski with ±.045 of axial endplay; both tips and inner ends included.
    b.put(J,h.union(h.zpin(-4.245,G0,t,.50) for t in [(-3.885,-1.455),(1.455,3.885)]),'roll')
    B='fixed bridge & bush';b.put(B,h.union(v[0] for n,v in b.items() if n.startswith(('eject bush','bush spine','bush bridge','pilot web','cage reset abutment'))))
    # Errors are pairwise, wrt the *nominal relative path*, not independent
    # arbitrary absolute poses. Last term is max as-built outward deviation from mesh.
    # Angles are principal 3D rotation magnitudes. e=2 R sin(beta/2).
    def budget(pos,ang,rad,surf):return pos+2*rad*sin(radians(ang)/2)+surf
    rules=[(A,C,(.001,.010,11,.004)),(A,D,(.012,.10,11,.010)),
           (A,J,(.005,.08,4.05,.004)),(A,B,(.018,.08,17,.010)),(A,F,(.018,.08,17,.010)),
           (D,F,(.02,.10,11,.010)),(J,F,(.02,.10,4.05,.008)),
           (A,P,(.030,.15,12,.012)),(D,P,(.030,.15,12,.012)),(J,P,(.030,.15,12,.010))]
    rows=[]
    for n,k,args in rules:
        z=b[k][0];q=b[n][0];m=b[n][1];v=b[k][1];err=budget(*args)
        for ph in ['LOCK','DRAW','RESET','UNLOCK','PARK']:
            low=float('inf');cells=0;bad=[]
            @lru_cache(None)
            def vec(t):
                vv=shifts(ph,t);return vv[m]-vv[v]
            def visit(l,r,dep):
                nonlocal low,cells
                t=(l+r)/2;center=vec(t)
                # Each relative component monotone within each listed phase.
                excursion=np.linalg.norm(np.maximum(abs(vec(l)-center),abs(vec(r)-center)))+1e-10
                if excursion<.38:
                    g=q.translate(center).min_gap(z,.5)-1e-8-excursion
                    if g>err:
                        cells+=1;low=min(low,g);return
                    if dep>=13 or excursion<=1.e-9:
                        bad.append([l,r,g]);return
                visit(l,t,dep+1);visit(t,r,dep+1)
            visit(0,1,0)
            rows.append(dict(parts=[n,k],phase=ph,position_angle_radius_form=args,budget_mm=err,
                             minimum_lower_gap_mm=low if not bad else None,remaining_mm=low-err if not bad else None,
                             certified_cells=cells,failed_cells=len(bad),first_failure=bad[:1]))
    # Actual aperture checks: exact nominal offset inequalities and crossing at
    # cheek slot ends. Upper and lower normals are NOT vertical on the ramp.
    rot=2*4.05*sin(radians(.08)/2);raderr=.005+rot+.004
    # x error at the two cheek bands; ends depend on radial position too.
    xerr=.007+2*3.4*sin(radians(.10)/2)
    yerr=.007+2*3.4*sin(radians(.10)/2)
    low=max(0,4.89-(G0-.026-yerr));high=max(0,G1-.026+yerr-7.10)
    slot=.025-.004-hypot(xerr,max(low,high))
    return dict(label='exploratory',center_curve_knots=K,straight_mm=L,rows=rows,
        analytic=dict(normal_error=raderr,upper_free=.026-raderr,lower_free=.060-.026-raderr,
            slot_radius_reserve=slot,slot_axial_error=xerr,endcap_reserve=.060-.045-.004-.004,
            working_face_edge_lane=1.78-1.50-.045-raderr,edge_roof=8.65-(G1+1.5)-raderr,
            bridge_nose=1.255-(-4.+4.60+.50)-raderr,roller_body_cheek=2.90-1.50-.045-raderr,
            q0_cyl_failed_if_retained_wall_x_offset=.025+3.28*sin(radians(.10))-.025,
            untrimmed_cage_radial_air=.01,untrimmed_cross_axis_overlap_at_0p025=.025-.010),
        scope='Rigid, bounded relative transforms over the full strokes; freely positioned corridor not a forced/elastic equilibrium. Certified mesh rows require as-inspected profile envelopes including polygon-to-real deviation.')
if __name__=='__main__':print(json.dumps(run(),indent=2,allow_nan=False))
