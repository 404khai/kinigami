"""Finite rocking tail; show the difference between meridional and oblique rock."""
from front85 import *
from math import *
from scipy.optimize import brentq
import json
def main():
    b=book();xb=-6.76;ell=.70-xb
    c=cos(radians(40));s=sin(radians(40));y=(4.30-2.90*s)/c
    onset=degrees(brentq(lambda a:ell*sin(a)+y*cos(a)-4.25,0,.3))
    phi=atan2(2.90,4.25);rb=4.30/cos(phi-radians(40));r=hypot(2.90,4.25)
    a=brentq(lambda a:ell*sin(a)+rb*cos(a)-r,0,.3)
    u=max(json.loads((Path('base')/'retention83.json').read_text())['extra_020']['station_disp'][6:])
    angles=[0,5,6,degrees(a),6.65,7.,8.];rows=[]
    # Rim tangent pivot. Exact drop along X is r*tan(a) for a fixed circular rim,
    # even when the tilt meridian isn't a face clock.
    for az,d in ((0,1.75),(degrees(phi),1.75),(degrees(phi),.90)):
        v=np.radians(az);Q=np.array([[1,0,0],[0,cos(v),-sin(v)],[0,sin(v),cos(v)]])
        for angle in angles:
            th=radians(angle);C=np.array([d+.7+6.32*tan(th),0,0])
            R=Q@np.array([[cos(th),sin(th),0],[-sin(th),cos(th),0],[0,0,1]])@Q.T
            TR=np.column_stack((R,C-R[:,0]*.7))
            tail=b['guest tri-flat pin'][0].transform(TR)
            other=['rail-free cage','pilot','slotted sleeve and skirt','V plate']+['roller '+str(i) for i in PH]
            rel=h.phase('PARK',0)
            solids={n:b[n][0].translate(rel[b[n][1]]) for n in other}
            hits={n:(tail^o).volume() for n,o in solids.items()}
            gaps={n:tail.min_gap(o,.8) for n,o in solids.items()}
            rows.append(dict(az=az,ring_after_takeup_mm=d,rock=angle,head_only_volumes=hits,head_only_gaps=gaps))
    # Analytic common-material ball, away from cut corners and slot. Material at
    # same x as rear section plus .015 mm and +.012 into BOTH lower cheek planes.
    d=.90;th=radians(7.);C=d+.7+6.32*tan(th)
    yy,zz=4.262,2.912;rr=yy*cos(phi)+zz*sin(phi);tt=-yy*sin(phi)+zz*cos(phi)
    xx=xb+.018;x=C+(xx-.7+rr*sin(th))/cos(th)
    br=(x-C)*sin(th)+rr*cos(th);by=br*cos(phi)-tt*sin(phi);bz=br*sin(phi)+tt*cos(phi)
    vals=[xx-xb,xb+.749-xx,4.60-hypot(by,bz),x+4.9,-3.10-x,yy-4.25,zz-2.90,
          3.28-zz,4.89-.525-yy]
    for ang in [p+i for p in PH for i in (-40,40)]:
        v=radians(ang);vals.append(4.30-by*cos(v)-bz*sin(v))
    return dict(label='exploratory',meridional_0clock_deg_lower_bound=onset,
        meridional_8deg_gap=4.25-ell*sin(radians(8))-y*cos(radians(8)),
        shoulder_box_margin=4.30-(c*(3.85+(u+.15)/sqrt(2))+s*(1.50+u+.15)),
        oblique_az_deg=degrees(phi),oblique_rear_rim_reaches_corner_deg=degrees(a),
        oblique_corner_x=d+.7+6.32*tan(a)-ell*cos(a)+rb*sin(a),
        common_ball_7deg=dict(center=[x,yy,zz],radius=min(vals)),rows=rows)
if __name__=='__main__':print(json.dumps(main(),indent=2))
