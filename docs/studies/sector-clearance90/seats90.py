"""Finite-solid diagnostic: bracket contact and separate a non-seating comparison corridor."""
from survey90 import *
def main():
 b=book();f=b['indexed journal hub'][0];names=['sleeve index pin','stop pilot'];rho=max(np.linalg.norm(mesh(f)[:,1:],axis=1))
 def phi(q):return asin(q/13.5)
 def hub(q):return f.rotate([degrees(phi(q)),0,0])
 def sample(n,q):
  p=b[n][0];h=hub(q)
  return [q,p.min_gap(h,.60),(p^h).volume()]
 def bracket(n,free,inside):
  a=sample(n,free);z=sample(n,inside);assert a[1]>1e-8 and z[2]>1e-9,(a,z)
  # Retain a finite solid with positive volume at the infeasible end and
  # positive separation at the other. Stop above the Boolean tolerance.
  for i in range(16):
   m=sample(n,(a[0]+z[0])/2)
   if m[1]>1e-8:a=m
   elif m[2]>1e-10:z=m
   else:break
  return dict(separated=a,penetrating=z,bracket_width_mm=abs(z[0]-a[0]))
 brackets={names[0]:bracket(names[0],-.359,-.360),names[1]:bracket(names[1],-.002,.002)}
 # A geometric comparison that intentionally stops short of both contact
 # boundaries. Never promote this clearance path to a load-bearing handoff.
 qs,qp=-.358,-.002
 cases=[(0,qs),(59,qs),(59,qp),(117,qp),(117,-.20),(176,-.20)]
 traj=[]
 for (s,q),(t,r) in zip(cases,cases[1:]):
  for n,g in zip(names,['spin','stop']):
   p=b[n][0];lo=1.;cells=0;bad=[]
   if q==r:
    u,v=camstroke(s,g),camstroke(t,g)
    # Monotone/constant on these intervals; a solid cylindrical pin extrudes
    # along its own axis, so its exact sweep is its two-endpoint convex hull.
    z=(p.translate([u,0,0])+p.translate([v,0,0])).hull();h=hub(q);lo=z.min_gap(h,.60);cells=1
    if lo<=1e-8:bad.append([s,t,q,r,(z^h).volume()])
   else:
    assert s==t
    pp=p.translate([camstroke(s,g),0,0])
    def cell(l,h,dep):
     nonlocal lo,cells
     if bad:return
     a=(l+h)/2;m=hub(13.5*sin(a));debit=2*rho*sin(abs(h-l)/4)+1e-9;d=pp.min_gap(m,debit+.60)
     if d>debit+1e-8:lo=min(lo,d-debit);cells+=1;return
     if dep>=19:bad.append([l,h,d,debit,(pp^m).volume()]);return
     cell(l,a,dep+1);cell(a,h,dep+1)
    cell(phi(q),phi(r),0)
   traj.append(dict(selector=[s,t],actual_q=[q,r],pin=n,lower_mm=lo if not bad else None,unclosed=bad,cells=cells))
 dump('seats90.json',dict(label='exploratory',contact_brackets=brackets,standoff_corridor=traj,note='Finite, rigid polygonal solids, approach from the free side. Endpoints bracket a local contact transition, not its stress, repeatability, or the flange angle at arbitrary loading. The alternative holds the flange OFF both stops; it intentionally does not establish load transfer, sensing accuracy, or power-off retention. Original commanded seat remains in handoff90/residual90.'))
if __name__=='__main__':main()
