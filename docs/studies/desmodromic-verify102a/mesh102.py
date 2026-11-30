from core import *
def main():
    v=book();wheel=v['wheel 108'][0];worm=v['worm thread'][0];wx=(worm.bounding_box()[0]+worm.bounding_box()[3])/2;wz=15.;rows=[]
    # Crop away remote teeth never near the worm, allow up to one pitch rotation.
    wheel=wheel ^ B(wx-3.1,wx+3.1,-5.5,5.5,12.65,14.);worm=worm ^ B(wx-2,wx+2,-3.81,3.81,13.20,16.8)
    for ph in np.unique(np.r_[np.arange(24)*(360/108/24),.23,.61,1.04,1.49,2.03,2.51,2.98]):
        # Crop worm AFTER rolling; rotating a pruned contact flank would erase its other phases.
        u=tx(v['worm thread'][0],poses(ph,0)['worm']) ^ B(wx-1.6,wx+1.6,-3.81,3.81,13.22,13.82)
        for sign in [-1,1]:
            lo,hi=0.,.4
            assert (u^rx(wheel,ph+sign*hi)).volume()>1e-8
            for _ in range(21):
                mid=(lo+hi)/2
                if (u^rx(wheel,ph+sign*mid)).volume()>1e-12:hi=mid
                else:lo=mid
            # Identify earliest contact islands, not all contacts under a large imposed overload.
            over=u^rx(wheel,ph+sign*(hi+.0007));patches=[]
            for bit in over.decompose():
                if bit.volume()<2e-13:continue
                p=xyz(bit).mean(axis=0);box=B(p[0]-.14,p[0]+.14,p[1]-.14,p[1]+.14,p[2]-.14,p[2]+.14)
                near=(rx(wheel,ph+sign*(lo-.002))^box);uw=u^box
                if near.is_empty() or uw.is_empty():continue
                ds=[]
                for h in [.00015,.0003]:
                    g=[near.min_gap(tx(uw,R('y',sg*h,[wx,0,wz])),.2) for sg in [-1,1]]
                    ds.append((g[1]-g[0])/(2*radians(h)))
                r=hypot(p[0]-wx,p[2]-wz)
                chi=abs(ds[0])/r
                # Gap gradient for three independent translations gives the reaction ON worm.
                g=np.array([(near.min_gap(uw.translate(e*1e-6),.2)-near.min_gap(uw.translate(-e*1e-6),.2))/2e-6 for e in np.eye(3)])
                ng=np.linalg.norm(g);assert ng>.99
                nh=g/ng;et=np.array([(p[2]-wz)/r,0.,-(p[0]-wx)/r])
                co=et@nh;fr=-co/(1-co*co)*(et-co*nh);muvec=np.linalg.norm(fr)
                wtau=np.cross(p,-(nh+fr))[0]
                assert wtau*sign<0 and abs(np.dot(nh+fr,et))<1e-12
                patches.append(dict(centroid=p.tolist(),worm_R_mm=r,dgap_dworm_mm_rad=ds,
                                    effective_mu_critical=chi/sqrt(1-chi**2),gap_before_mm=near.min_gap(uw,.2),normal_xyz=nh.tolist(),gradient_norm=ng,force_cone_mu=muvec,locked_wheel_Nmm_per_normal_N=wtau))
            assert patches,(ph,sign,lo)
            rows.append(dict(phase_deg=ph,sign=sign,nominal_gap_mm=u.min_gap(rx(wheel,ph),.2),contact_bracket_deg=[lo,hi],patches=patches))
    ww=v['wheel 108'][0];wmax=np.linalg.norm(xyz(ww)[:,1:],axis=1).max()
    ww_bound=2*sqrt(1.75**2-(15.-wmax)**2)
    emit('mesh102' if SRC.name=='frozen102b' else 'base_mesh101b',frozen_mass_g=stock_mass(v),phase_cases=rows,mucrit_worst_sample=max(max(q['effective_mu_critical'],q['force_cone_mu']) for r in rows for q in r['patches']),
         wheel_OD_R_mm=wmax,physical_wheel_face_mm=ww.bounding_box()[3]-ww.bounding_box()[0],worm_reachable_axial_band_upper_mm=min(ww_bound,ww.bounding_box()[3]-ww.bounding_box()[0]),
         ideal_nominal_mucrit=1/12,lead_deg=degrees(atan(1/12)))
if __name__=='__main__':main()
