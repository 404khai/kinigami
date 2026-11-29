"""Physically distinguish the final working/endpoint contacts from a prescribed flange overlap."""
from survey92 import *
def main():
 b=book();Q=lambda n:b[n][0];rows=[]
 for a in EP:
  n='series spring '+str(a)
  for k,xx in [('slotted sleeve and skirt',(-16.16,-11.53+1.29+4.60)),('cage return bell',(-16.16,-11.53+1.045)),('draw driver',(-16.16-1.045,-11.53))]:
   q=ring(xx,.870,1.270,*at(2.27,a));f=Q(k);rows.append(dict(spring=n,other=k,relative_x=xx,raw_signed_envelope_overlap_mm3=(q^f).volume(),envelope_gap_mm=q.min_gap(f,1.)))
 # Keep the intentional transfer trial and its actual finite-solid conflict.
 # Locate its first contact by bracketing the target q using both gap and volume,
 # without relying on a Boolean volume threshold to supply a physical endstop.
 m=pose(b,'LOCK',0,0,selector=0);fl=m['indexed journal hub'];dog=m['sleeve index pin']
 def atq(q):
  f=fl.rotate([degrees(asin(q/13.5)),0,0]);return dog.min_gap(f,.5),(dog^f).volume()
 samples=[(q,*atq(q)) for q in [-.350,-.355,-.359,-.3595,-.3599,-.360]]
 # On the circular end cap, finite radial displacement consumes tangential room
 # even with analytic cylindrical profiles. Ligament/tip deformation is not modeled.
 q=.360;rad=13.5*(1-cos(asin(q/13.5)));overshoot=hypot(q-.218,rad)-(1.-.80)
 # Per-step minimum nominal follower clearance between samples less full
 # relative displacement: <= 1.5*2.62/38 mm/deg from smoothstep plus yaw chord.
 cams=[]
 for name,g in [('sleeve','spin'),('draw','dpin'),('stop','stop')]:
  f=loc(Q(name+' closed cam'),-SCLOCK).translate(-SCENTER);v=mesh(f);rho=max(np.linalg.norm(v[:,:2],axis=1));pin=loc(Q(g+' follower'),-SCLOCK).translate(-SCENTER);lo=1e9;bad=[];num=0
  def visit(l,h,dep):
   nonlocal lo,num
   if bad:return
   t=(l+h)/2;u=pin.translate([camstroke(t,g),0,0]);z=f.rotate([0,0,t]);debit=2*rho*sin(radians((h-l)/4))+(1.5*2.62/55)*(h-l)/2+1e-9;d=u.min_gap(z,debit+.060)
   if d>debit+1e-8:lo=min(lo,d-debit);num+=1;return
   if dep>=16:bad.append([l,h,d,debit,(u^z).volume()]);return
   visit(l,t,dep+1);visit(t,h,dep+1)
  visit(-73,176,0);cams.append(dict(cam=name,lower_mm=lo if not bad else None,first_unclosed=bad,cells=num))
 dump('residual92.json',dict(label='exploratory',spring_coupled_enclosures=rows,return_shoulder_to_bell_min_x_gap_at_reset=bb(Q('cage return bell'))[0]-(bb(Q('return shoulder'))[3]+(1.29-.245)),negative_primary_q_scan=samples,ideal_capsule_minus_clearance_at_q_minus0p36_mm=overshoot,selector_followers=cams,scope='q is actual flange shift, not drive phase. The assigned negative seating q is not an achievable nonpenetrating rigid pose if common volume is positive. A tiny error is not an installed pin rating or a proof of jam. Spring end faces meet their designated seat; complete coil here is an axial annular reserve, not a resolved helix.'))
if __name__=='__main__':main()
