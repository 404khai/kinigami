"""Continuous level, straight guest-head corridor; no imposed pose in force balance."""
from common99 import *
use98()
from assembly98 import assembly,pose98
import numpy as np
from math import inf
def proof(b,pose,length,backoff=False):
    count=0;leaves=0;lower=inf;lim=None
    for n,s in pose.items():
        if b[n][1]!='guest':continue
        v=np.array(s.bounding_box())
        for k,q in pose.items():
            if b[k][1]=='guest' or (n,k)==('guest eject boss','annular ejector'):continue
            # Relative motion: guest +s against static frame on push; on
            # backoff the guest stays put and only eject solids move -s.
            mobile=b[k][1]=='eject';L=length if mobile==backoff else 0.
            w=np.array(q.bounding_box());maxv=v[3:].copy();maxv[0]+=L
            g=np.linalg.norm(np.maximum(0,np.maximum(w[:3]-maxv,v[:3]-w[3:])))
            if g>.02:continue
            count+=1;stack=[(0.,L)]
            while stack:
                a,z=stack.pop();m=(a+z)/2;r=(z-a)/2
                # Capped distance is itself a lower bound; translation moves
                # every surface point by at most r between midpoint and endpoints.
                g=s.translate([m,0,0]).min_gap(q,r+.02)-r
                if g>1e-4:
                    leaves+=1
                    if g<lower:lower=g;lim=[n,k,a,z]
                else:assert r>1e-7,(n,k,a,z,g);stack.extend([(a,m),(m,z)])
    return dict(travel_mm=length,nonboss_minimum_gap_lower_mm=min(.02,lower),critical_cell=lim,pairs_in_broadphase=count,certified_cells=leaves)
def main():
    b=assembly();p0=pose98(b,'EJECT',.15/7.10,0,True);p1=pose98(b,'EJECT',1,0,True)
    push=proof(b,p0,6.95);withdraw=proof(b,p1,.20,True)
    # The one excluded pair shares opposite extreme planes and cannot
    # penetrate; its planes separate by exactly the commanded backoff.
    for p in (p0,p1):assert abs(p['guest eject boss'].bounding_box()[0]-p['annular ejector'].bounding_box()[3])<1e-9
    q=p1['guest tri-flat pin'];r=p1['annular ejector']
    emit('corridor99',centered_push=push,unloaded_held_guest_first_backoff=withdraw,
         final_ring_to_boss_gap_on_backoff_mm=.20,full_stroke_ring_to_pin_gap_mm=q.min_gap(r,1.),
         full_stroke_pin_tip_x_mm=q.bounding_box()[0],fixed_pilot_end_x_mm=p1['pilot'].bounding_box()[3],
         note='All frozen local guest solids versus all modeled host solids. Continuous distance certificate at fixed orientation and level center; ideal body support required to keep the guest still through backoff. No passive capture, ground load path, packaging of other poses, velocity or elastic-margin credit.')
if __name__=='__main__':main()
