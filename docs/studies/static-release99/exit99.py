"""Rigid, unilateral static contact-wrench cone on the actual planar loaded face."""
from common99 import *
use98()
from assembly98 import assembly,pose98
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from shapely.geometry import Polygon
from shapely.ops import unary_union
from itertools import product
from math import *

def face(q,side):
    m=q.to_mesh64();v=np.asarray(m.vert_properties)[:,:3];t=v[m.tri_verts]
    x=(max if side==1 else min)(v[:,0])
    t=t[np.max(abs(t[:,:,0]-x),axis=1)<1e-8]
    return x,unary_union([Polygon(tr[:,1:]) for tr in t if Polygon(tr[:,1:]).area>1e-14])

def coupled(poly,x,number,outer,mu=.23):
    # Every extreme of the affine contact wrench for a given friction ray lies
    # on a planar hull vertex. Convexification credits mixtures, not pressure in holes.
    yz=np.asarray(poly.convex_hull.exterior.coords)[:-1]
    directions=np.arange(number)*2*pi/number
    tr=mu/(cos(pi/number) if outer else 1)
    fu=np.c_[np.ones(number),tr*np.cos(directions),tr*np.sin(directions)]
    A=np.vstack([np.c_[fu,np.cross([x,y,z],fu)] for y,z in yz]).T
    cols=np.zeros(A.shape[1]+1);cols[-1]=-1
    out=[]
    for signs in product((-1,1),repeat=5):
        # 20 N net compressive axial load. Increase the rest of the 5D box
        # along each ray; its convex hull is the box at the minimum scale.
        wr=np.r_[0,np.array(boxes()['table'][2:])*signs]
        E=np.c_[A,wr];rhs=np.array([20,0,0,0,0,0])
        r=linprog(cols,A_eq=E,b_eq=rhs,method='highs')
        assert r.success and max(abs(E@r.x-rhs))<1e-6
        out.append((float(r.x[-1]),signs))
    return dict(facets=number,outer=outer,box_fraction=min(out)[0],worst_signs=min(out)[1],count=len(out))

def main():
    b=assembly();x0,r=face(b['annular ejector'][0],1);x1,h=face(b['guest eject boss'][0],-1)
    pp=r.intersection(h);start=x1-x0;pilot=b['pilot'][0].bounding_box()[3]
    tail=b['guest tri-flat pin'][0].bounding_box()[0];exit=pilot-tail
    emax=8.10;end=emax-start
    assert abs(start-1.15)<1e-8 and abs(exit-6.76)<1e-8 and end>exit
    # At terminal and midpoint, test every declared guest part against all other
    # modeled solids in the assembled pose. Only true pairs closer than .03 mm
    # need the native narrow phase; AABB distance is already a lower bound.
    rows=[]
    for g in [0.,3.5,exit-.01,exit,exit+.001,(exit+end)/2,end]:
        t=(g+start-1)/7.1;m=pose98(b,'EJECT',t,0,True)
        near=[];clear=inf
        for n,z in m.items():
            if b[n][1]!='guest':continue
            v=np.array(z.bounding_box())
            for k,q in m.items():
                if b[k][1]=='guest' or (n,k)==('guest eject boss','annular ejector'):continue
                w=np.array(q.bounding_box());lb=np.linalg.norm(np.maximum(0,np.maximum(w[:3]-v[3:],v[:3]-w[3:])))
                if lb>.03:clear=min(clear,lb);continue
                gap=z.min_gap(q,.03);clear=min(clear,gap)
                if gap<1e-7:near.append([n,k,max(0.,(z^q).volume())])
        rows.append(dict(advance_mm=g,nonboss_gap_lower_mm=clear,other_touches=near))
    assert not rows[-1]['other_touches'] and rows[-1]['nonboss_gap_lower_mm']>0
    radius=max(hypot(y,z) for y,z in pp.convex_hull.exterior.coords)
    N=hypot(25,40)*W;mu=.23
    mesh=b['guest tri-flat pin'][0].to_mesh64();t=np.array(mesh.vert_properties)[:,:3][mesh.tri_verts]
    normals=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);nz=np.linalg.norm(normals,axis=1)
    t,normals=t[nz>1e-9],normals[nz>1e-9]/nz[nz>1e-9,None]
    keep=(np.min(t[:,:,0],axis=1)<-6.70)&(np.max(t[:,:,0],axis=1)>-6.75)
    sl=-normals[keep,0]/np.maximum(1e-12,np.linalg.norm(normals[keep,1:],axis=1))
    inclined=np.isclose(sl,.15,atol=1e-6);straight=np.isclose(sl,0,atol=1e-6)
    assert np.any(inclined) and np.any(straight) and np.all(inclined|straight)
    taper=[dict(deg=a,axial_per_normal=sin(radians(a))-mu*cos(radians(a)),
        axial_per_radial=(tan(radians(a))-mu)/(1+mu*tan(radians(a)))) for a in [degrees(atan(float(np.mean(sl[inclined])))),20.,25.,30.]]
    cone=[coupled(pp,x1,32,o) for o in [False,True]]
    emit('exit99',mass_g=MASS,weight_N=W,net_table_box=boxes()['table'],service_box=boxes()['service'],
        boss_face_x_mm=x1,ring_front_x_home=x0,first_face_contact_mm=start,max_guest_travel_mm=end,
        last_axial_overlap_with_pilot_mm=exit,remaining_driven_travel_mm=end-exit,
        face_area_mm2=pp.area,hull_area_mm2=pp.convex_hull.area,max_radius_mm=radius,
        axial_only_service=dict(compression_range_N=[0,4*W],center_in_hull=pp.convex_hull.contains(__import__('shapely').geometry.Point(0,0)),axial_force_equals_net_compression=True),
        full_service_lateral_at_max_compression_N=dict(required=sqrt(2)*W,available=mu*4*W,deficit=sqrt(2)*W-mu*4*W),
        level_pose_checks=rows,torque_and_force_origins='guest ball-pattern origin; terminal face +0.70 mm',
        ring_at_max_compression=dict(compression_N=20,required_lateral_N=N,dry_capacity_N=mu*20,dry_deficit_N=N-mu*20,
              zero_mu_deficit_N=N,old_witness_deficit_N=31.5-mu*20,required_roll_Nmm=46*W,dry_roll_capacity_Nmm=mu*20*radius,
              normal_load_needed_for_force_only_N=N/mu,required_mu_for_force_only=N/20,
              pure_tip_bound_Nmm=20*radius,centered_zero_compression_wrench_support='zero'),
        tip_flank_mesh=dict(sample_axial_band_mm=[-6.75,-6.70],inclined_facets=int(sum(inclined)),straight_facets=int(sum(straight)),straight_axial_per_normal=-mu),
        taper_comparison=taper,box_scale_at_20N_compression_dry=cone,box_scale_including_zero_compression=0,
        counterexample=[-20,25*W,40*W,0,0,0],velocity_credit=0,adverse_release_proved=False,
        scope='Equilibrium is necessary; feasible pressure rays do not ensure an elastic path, friction sharing or stability. Only the centered axial case is statically admissible throughout a separated straight corridor with ideal alignment; no lateral reaction from a noncontacting taper. No assertion that another pose jams, that an unsupported external load persists after service ends, or that every 60 mm design fails.')
if __name__=='__main__':main()
