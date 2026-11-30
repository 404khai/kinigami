from core import *
from retention102 import first
def main():
    assert SRC.name=='base101b'
    v=book();rows=[]
    cam=v['blind track plate'][0]
    for a in (0,120,240):
        d=rx(v['dog and axial pin '+str(a)][0],-a);c=rx(cam,-a)
        for ph in [0,7.25,14.5,15]:
            side=rx(c,ph)^B(-12.55,-11.14,-1.2,1.2,7.5,10)
            rows.append(dict(clock=a,theta_deg=ph,wall_out_mm=first(lambda s:(d.translate([0,0,s])^side).volume(),.20),wall_in_mm=first(lambda s:(d.translate([0,0,-s])^side).volume(),.20)))
    emit('base_track101b',rows=rows,mass_g=stock_mass(v),material=v['blind track plate'][1],shoulder_angle_deg=0,
         unchanged_root='7b08990',baseline_pin_diameter_mm=1.2)
if __name__=='__main__':main()
