from survey94 import *
from itertools import combinations
def main():
 b=book();Q=lambda n:b[n][0]
 cam=['sleeve index pin','stop pilot'];parts=['transfer '+s for s in ['primary pill','pilot pill','spacer','keeper','guide block']]
 vectors={s:ik.motions(b[s][1]) or [np.zeros(3)] for s in parts}
 # Interval first-moment (displacement) debit for rigid translations on a
 # monotone piece of the command path. No angular approximations for the pills.
 path=[(-73,0,0),(0,0,0),(58,0,0),(61,0,1),(117,0,1),(117,1,1),(117,2,1),(117,3,1),(117.5,3,1),(121,3,1),(176,3,1)]
 def dis(n,st):
  a,auth,tr=st;g=b[n][1]
  if n in cam:return camstroke(float(a),g)*ik.X
  if g=='fixed':return np.zeros(3)
  return ik.position(g,a,auth,tr)
 legal=[]
 for n,k in combinations(parts+cam,2):
  q,v=Q(n),Q(k);low=.5;bad=[];cells=0
  for la,lb in zip(path,path[1:]):
   # Relative displacement of two parts can be nonmonotone even if each
   # part is monotone. Bound travel of EACH before summing distances.
   def cell(a,h,dep):
    nonlocal low,cells
    if bad:return
    m=(a+h)/2;dm=dis(n,m)-dis(k,m)
    debit=sum(np.linalg.norm(np.maximum(abs(dis(s,a)-dis(s,m)),abs(dis(s,h)-dis(s,m)))) for s in [n,k])+1e-10
    v1=q.translate(dm);gap=v1.min_gap(v,min(4.,debit+.5))
    if gap>debit+1e-8:low=min(low,gap-debit);cells+=1;return
    if dep==16 or debit<1e-8 or (v1^v).volume()>1e-8:bad.append([m.tolist(),gap,debit,(v1^v).volume()]);return
    cell(a,m,dep+1);cell(m,h,dep+1)
   cell(np.array(la,dtype=float),np.array(lb,dtype=float),0)
  legal.append(dict(parts=[n,k],lower_gap_mm=low if not bad else None,first_unclosed=bad,cells=cells))
 # Positive guide contacts are separate from proof of forbidden geometric
 # states: centerline overfill is necessary even when the two pills float.
 lengths=[ik.mid-.123-.600,.24,ik.L-.766-(ik.mid+.123)]
 land_capacity=ik.L-(.80+.75)*cos(pi/N)
 controls=[]
 for s,n,t in [('keeper retained',parts[2],.12*ik.X),('B jammed out',parts[1],.214*ik.U)]:
  target=Q(parts[3]) if n==parts[2] else Q(cam[1]).translate([2.62,0,0])
  controls.append([s,(Q(n).translate(t)^target).volume()])
 def flank(q,old):
  p=Q(cam[0]);f=Q('indexed journal hub')
  if old:
   orig=Book();sleeve_drive(orig,slot_end=.160);f=orig['indexed journal hub'][0]
  h=f.rotate([degrees(asin(q/13.5)),0,0])
  return [p.min_gap(h,.50),(p^h).volume()]
 tips={}
 for n,ax,phi,pin in [('primary',ik.A,PRIMARY,cam[0]),('pilot',ik.B,75.,cam[1])]:
  ray=M.cylinder(1.03,.025,.025,48).rotate([-90,0,0]).rotate([phi,0,0]).translate([-20.225,*ax])
  obs={k:(ray^q).volume() for k,(q,g,*_) in b.items() if k!=pin and cand(bb(ray),bb(q)) and (ray^q).volume()>1e-10}
  tips[n]=dict(near_solid_mm3=(ray^Q(pin)).volume(),withdrawn_solid_mm3=(ray^Q(pin).translate([2.62,0,0])).volume(),other_static_obstructions=obs)
 # Inhibit/clear the keeper by independent rotation. Include additive
 # tip angular-displacement debit and positive forbidden-pose controls.
 dog=Q('transfer rotary catch');V=ik.V;R=max(np.linalg.norm((mesh(dog)-ik.pivot)[:,1:],axis=1))
 guard=[];targets=parts+cam
 for n in targets:
  q=Q(n);lo=1.;bad=[];cells=0
  def cell(a,h,dep):
   nonlocal lo,cells
   if bad:return
   m=(a+h)/2;d=2*R*sin(radians(h-a)/4);v=ik.turn(dog,-m)
   z=q.translate(dis(n,[117,0,1]));gap=v.min_gap(z,d+.5)
   if gap>d+1e-8:lo=min(lo,gap-d);cells+=1;return
   if dep>14 or (v^z).volume()>1e-9:bad.append([m,gap,d,(v^z).volume()]);return
   cell(a,m,dep+1);cell(m,h,dep+1)
  cell(0,90,0)
  rot=ik.turn(dog,-90);sweep=hull(np.vstack([mesh(q)+d for d in vectors.get(n,[]) or [dis(n,[117,0,1]),dis(n,[176,3,1])]]))
  if n=='transfer guide block':sweep=q
  guard.append(dict(part=n,turning_lower_mm=lo if not bad else None,first_unclosed=bad,cells=cells,unlatched_vs_conservative_sweep_gap=rot.min_gap(sweep,.50)))
 controls.append(['positive dog rotation into ground stop',(ik.turn(dog,15)^Q('transfer guide block')).volume()])
 controls.append(['unauthorized keeper lift', (Q('transfer keeper').translate(.11*V)^dog).volume()])
 # For all authorized retained cams, one nose reaches through the rear
 # flange face with >=.42 embed; in the interlock straight-channel bound
 # at least one withdrawal is <=.157+.036 before both lands become full.
 dump('gages94.json',dict(label='exploratory',motion_path_theta_authorization_bar=path,legal=legal,rotary_guard=guard,negative_controls=controls,straight_guide_land_excess_mm=sum(lengths)-land_capacity,withdrawn_spacer_clearance_mm=land_capacity-(sum(lengths)-.24),full_land_if_each_axial_withdrawal_at_least_mm=.157+.036,minimum_remaining_axial_projection_past_flange_rear_at_that_threshold=.42-.157-.036,primary_at_prescribed_q_minus_0360={'old_control':flank(-.360,True),'new_gap_and_overlap':flank(-.360,False)},distal_optical_ray=tips,limits='Keyed kinematic model in straight guides. No measured finite guide tilt, wear, jam strength, spacer/keeper power-fail holding, actuator, optical or force calibration. Square dog is not an independently actuated or held power-loss brake. Pin depth measures axial engagement, not a loaded circumferential flank. Once the spacer leaves, both clear is physically possible. Reverse clearance and loaded escape are not solved.'))
if __name__=='__main__':main()
