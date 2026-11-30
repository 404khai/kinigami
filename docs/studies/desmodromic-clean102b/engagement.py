from access import *
def run():
    peaks={}
    for a,b,ax,o,tooth in [('worm thread','wheel 108','x',[0,0,0],360/108),('worm bevel','motor bevel','x',[0,10.1,WZ],360/16),('yaw pinion','yaw compound wheel','z',[*ID,0],360/36),('yaw compound pinion','yaw output wheel','z',[AX,0,0],360/48)]:
        rows=[]
        for sign in (-1,1):
            l=0;h=tooth*.5; q,r=v[a][0],v[b][0]
            def err(d):return ov(q,r.transform(R(ax,sign*d,o)[:3]))
            at=err(h)
            assert at>1e-6,(a,b,at)
            for _ in range(13):
                mid=(h+l)/2
                if err(mid)>1e-7:h=mid
                else:l=mid
            rows.append(dict(sign=sign,last_no_volume_deg=l,first_positive_deg=h,half_pitch_vol=at))
        peaks[a+' | '+b]=rows
    # Cross-check classification of components in the only rigid groups with >1 stock solid.
    within={}
    for n,(q,_,_) in v.items():
        pieces=[p for p in q.decompose() if p.volume()>1.e-8]
        if len(pieces)>1:within[n]=[p.min_gap(r,60.) for p,r in combinations(pieces,2)]
    save('engagement',held_driver_output_angular_error=peaks,within_rigid_group_min_distances=within,units='degree, mm, mm3',method='Held input, varying output phase at PARK. Bisected onset of >1e-7 mm3 overlap, not preload, working backlash measurement or load capacity.')
if __name__=='__main__':run()
