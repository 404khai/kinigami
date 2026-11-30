from common101 import *
def main():
    g=t.build_guest_stud();b=t.build_host_barrel();d=t.build_dogs(45);dogs=sum(d[1:],d[0])
    seat=t.frustum_x(-16,-14.5,8.95,7.45);rest=g-seat
    rows=[]
    for s,y in product([.25,1.,1.9,2.5,3.4,3.7,4.9,5.45],[0.,.25]):
        def tilt(q,a):return t.rot_z(q,a,(-11.85,0,0)).translate([-s,y,0])
        def v(a):return max(0.,(tilt(g,a)^(b+dogs)).volume())
        hi=next((float(a) for a in range(46) if v(a)>1e-9),None)
        if hi is not None:
            lo=max(0.,hi-1)
            for _ in range(28):
                mid=(lo+hi)/2
                if v(mid)>1e-9:hi=mid
                else:lo=mid
        deg=10.;q=tilt(g,deg);disk=t.cyl_x(-10.8-s,-9.8-s,5.)
        # Find pusher's first bearing position as it closes from the backed-off side.
        l,r=0.,3.
        for _ in range(32):
            h=(l+r)/2
            if (q^disk.translate([h,0,0])).volume()>1e-10:l=h
            else:r=h
        rows.append(dict(s_mm=s,y_mm=y,first_detected_stock_overlap_deg=hi,
            seat_vs_barrel_at_10deg_mm3=max(0.,(tilt(seat,deg)^b).volume()),
            neck_head_tip_vs_barrel_at_10deg_mm3=max(0.,(tilt(rest,deg)^b).volume()),
            guest_vs_open_dogs_at_10deg_mm3=max(0.,(q^dogs).volume()),disk_backoff_for_10deg_mm=r))
    emit('cock101',limited_to='one plane, positive angle, 1deg grid to 45 then local bisection; 1e-9 mm3 threshold, not installed jam force',rows=rows)
if __name__=='__main__':main()
