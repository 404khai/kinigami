from core import *
from scipy.optimize import linprog
from shapely.geometry import Polygon
from scipy.spatial import ConvexHull
def main():
    v=book();mass=stock_mass(v);dog=sum((tx(v['dog and axial pin '+str(a)][0],poses(45,0)['dog'+str(a)]) for a in [120,240]),tx(v['dog and axial pin 0'][0],poses(45,0)['dog0']))
    bar=v['funnel and three dog guides'][0];guest=tx(v['tail with three V keys'][0],reg(0,0));st=bar+dog;vlat=np.array([0.,cos(pi/64),sin(pi/64)]);et=np.cross([1,0,0],vlat)
    def facet(q,fr):
        p=xyz(q);p=p[abs(p[:,0]-fr)<1e-6,1:3];return Polygon(p[ConvexHull(p).vertices])
    disk=facet(v['ejector fork and pins'][0],-10.75);face=facet(guest,-10.80)
    rows=[];mu=.23;b=boxes(mass)
    for s in [.25,1.,1.9,2.5,3.38,3.4,3.55,3.699,3.7,4.,4.9,5.19,5.20,5.45]:
        g=guest.translate([-s,0,0]);lo=0;hi=4.;threshold=1e-12
        if (g.translate(vlat*hi)^st).volume()<threshold:
            rows.append(dict(s_mm=s,no_side_stop_within_mm=hi));continue
        for _ in range(32):
            mid=(lo+hi)/2
            if (g.translate(vlat*mid)^st).volume()>threshold:hi=mid
            else:lo=mid
        u=g.translate(vlat*(hi+1e-5));parts=[]
        for name,q in [('dog',dog),('female',bar)]:
            w=u^q
            if w.volume()<1e-17:continue
            pts=xyz(w)
            parts.append(dict(stock=name,x_mm=[pts[:,0].min(),pts[:,0].max()],r_span_mm=[min(pts@vlat),max(pts@vlat)]))
        from shapely.affinity import translate
        patch=disk.intersection(translate(face,hi*vlat[1],hi*vlat[2]));rr=dict(s_mm=s,first_side_offset_mm=hi,patches=parts,pusher_area_mm2=patch.area)
        # Exact straight bore branch where full OD remains in the tube. The head and bore are
        # 64-gons in the same clock; this is a full planar strip, not an arbitrary point reaction.
        xx=[max(-12.02-1.40*tan(radians(3))-s,-14.50),min(-11.10-s,-11.8)]
        if xx[1]-xx[0]>1e-8 and all(x['stock']=='female' for x in parts) and abs(hi-.50*cos(pi/64))<2e-4:
            dx=-10.80-s;cols=[];push=[]
            def add(p,f,d):
                cols.append(np.r_[f,np.cross(p-[dx,0,0],f)]);push.append(d)
            for yy,zz in list(patch.exterior.coords)[:-1]:
                for a in np.arange(16)*pi/8:add(np.array([dx,yy,zz]),[-1,mu*cos(a),mu*sin(a)],1.)
            for x,sg in product(xx,[-1,1]):
                p=np.array([x,0,0])+7.30*cos(pi/64)*vlat+sg*6.8*sin(pi/64)*et
                add(p,-vlat+[mu,0,0],0.)
            A=np.array(cols).T
            ok=0
            for pull in b[:2]:
                for sign in product([-1,1],repeat=5):
                    ext=np.r_[-pull,np.asarray(b[2:])*sign]
                    ok+=int(linprog(push,A_eq=A,b_eq=-ext,method='highs').success)
            load=b[2]/vlat[1];sel=linprog(push,A_eq=A,b_eq=-np.r_[20,vlat[1:]*load,0,0,0],method='highs')
            rr.update(bore_strip_x_mm=xx,aligned_side_LP_of_64=ok,selected_lateral_N=load,selected_push_N=sel.fun if sel.success else None)
        rows.append(rr)
    emit('handoff102',aligned_one_side_branch=rows,friction=mu,threshold_mm3=threshold)
if __name__=='__main__':main()
