"""Frozen 102b connected, two-screw chassis tie: isolated end-load transfer only."""
from core import *
from fe102 import body
def main():
    v=book();q=v['machined chassis tie'][0];end=lambda p:(np.hypot(p[:,0]-15.50,p[:,1]+13.05)<1.18)&(p[:,2]<-7.79)
    pad=lambda p,n:(np.hypot(p[:,0]+1.25,p[:,1]-13.97)<1.05)&(abs(p[:,2]+1)<1e-5)&(n[:,2]>.99)
    res=[]
    for st,cap in [(.20,2100),(.09,4200),(.04,6500)]:
        res.append(body(q,st,cap,'7075-T6',end,pad,[1.,0,0]))
    # Free body of the isolated front half at Y=0. No intermediate cover/board reactions.
    from shapely.geometry import Polygon,box
    cut=q.rotate([90,0,0]).slice(0).to_polygons();assert len(cut)==1
    section=Polygon(cut[0]);cx=section.centroid.x;left=section.intersection(box(-20,-40,cx,40));right=section.intersection(box(cx,-40,40,40))
    absmod=left.area*(cx-left.centroid.x)+right.area*(right.centroid.x-cx)
    sigma=[abs(20*r['applied_centroid_mm'][1])/absmod for r in res]
    emit('keel102',section_y0_area_mm2=section.area,absolute_first_moment_about_centroid_mm3=absmod,
         normal_traction_lower_bound_at_20N_MPa=sigma,unit_axial_load_N=1.,mat='7075-T6',cases=res,conditional_twenty_N_max_VM_MPa=20*max(r['vm_peak_MPa'] for r in res),
         maximum_single_path_axial_N_at_target=251.5/max(r['vm_peak_MPa'] for r in res),mass_g=stock_mass(v))
if __name__=='__main__':main()
