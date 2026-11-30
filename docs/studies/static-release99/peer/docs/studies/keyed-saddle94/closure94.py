"""Close the finite new moving envelopes on the explicitly authorized path."""
from survey94 import *
def main():
 b=book();bookj=lambda n:json.load(open(n+'94.json'))
 G=bookj('gages');p=G['motion_path_theta_authorization_bar'];h=bookj('allstock')
 allowed={'guardrot','fixed','pillA','pillB','spacer','keeper','dpin','spin','stop'}
 def trans(g,st):
  a,k,t=st
  if g in ('guardrot','fixed'):return np.zeros(3)
  if g in ('spin','dpin','stop'):return camstroke(a,g)*ik.X
  return ik.position(g,a,k,t)
 def ang(g,st):return -90*np.clip(st[1],0,1) if g=='guardrot' else 0.
 rows=[]
 for row in h['contact_or_unresolved']:
  n,k=row['parts']
  if not any(s.startswith('transfer ') for s in [n,k]) or row['same_rigid_motion']:continue
  gs=row['motion']
  if not set(gs)<=allowed:rows.append(dict(parts=[n,k],unresolved='motion outside guard path'));continue
  qs=[b[n][0],b[k][0]];R=[max(np.linalg.norm((mesh(q)-ik.pivot)[:,1:],axis=1)) if g=='guardrot' else 0. for q,g in zip(qs,gs)]
  best=.1;bad=[];cells=0
  def step(a,z,dep):
   nonlocal best,bad,cells
   if bad:return
   m=(a+z)/2;stock=[];D=1e-10
   for g,q,r in zip(gs,qs,R):
    v=trans(g,m);ra=ang(g,m);stock.append((ik.turn(q,ra) if g=='guardrot' else q).translate(v))
    D+=np.linalg.norm(np.maximum(abs(trans(g,a)-v),abs(trans(g,z)-v)))+2*r*sin(radians(max(abs(ang(g,a)-ra),abs(ang(g,z)-ra)))/2)
   u,w=stock;gap=u.min_gap(w,D+.1)
   if gap>D+1e-8:best=min(best,gap-D);cells+=1;return
   vol=(u^w).volume()
   if dep>=17 or vol>1e-9:bad.append([m.tolist(),gap,D,vol]);return
   step(a,m,dep+1);step(m,z,dep+1)
  for a,z in zip(p,p[1:]):step(np.asarray(a),np.asarray(z),0)
  rows.append(dict(parts=[n,k],lower_mm=best if not bad else None,first_unclosed=bad,cells=cells))
 dog=b['transfer rotary catch'][0];frame=b['transfer guide block'][0];key=b['transfer keeper'][0]
 def bracket(q,f,mo,a,z):
  def val(k):
   v=mo(q,k);return [k,v.min_gap(f,.25),max(0.,(v^f).volume())]
  a,z=val(a),val(z);assert a[1]>1e-7 and z[2]>1e-9
  for _ in range(30):
   m=val((a[0]+z[0])/2)
   if m[1]>1e-8:a=m
   elif m[2]>1e-10:z=m
   else:break
  return [a,z]
 stop=bracket(dog,frame,ik.turn,0.,15.);d=ik.turn(dog,stop[0][0]);keybounds=bracket(key,d,lambda q,v:q.translate(v*ik.V),0.,.17)
 axial=[bracket(dog,frame,lambda q,v:q.translate(sg*v*ik.X),0.,.06) for sg in [-1,1]]
 Q=lambda n:b[n][0];joints=[[n,Q(n).min_gap(Q('barrel mortise insert'),.1),max(0.,(Q(n)^Q('barrel mortise insert')).volume())] for n in b if n.startswith('cage ground station')]
 blank=union(Q(n) for n in ['eject relay axle','eject train root 0','eject thrust mesh root 1'])
 dump('closure94.json',dict(label='exploratory',path_residuals=rows,ground_block_positive_volume_components=[z.volume() for z in frame.decompose() if z.volume()>1e-10],dog_axial_stake_stop_negative_positive_mm=axial,positive_stop_contact_angle_deg=stop,initial_keeper_lift_to_stopped_toe_mm=keybounds,initial_frictionless_lift_arm_mm=[.087-.005,.145-.005],first_intentional_release='Independent negative rotation of captured dog, then .45 keeper lift; spacer loses pill engagement after .100 axial retreat; at full .49 retreat both pins can leave.',sensitivity=dict(max_cumulative_centerline_slack_before_both_lands_fit_mm=G['straight_guide_land_excess_mm'],comparison_pill_end_area_mm2=.072*.24,uniform_compression_MPa_per_N=1/(.072*.24),max_free_master_rod_chord_tilt_deg=degrees(atan(.064/4.54))),cage_mortises_gap_and_overlap_mm3=joints,relay_blank_volume_components_mm3=[q.volume() for q in blank.decompose()],limits='Capture and frictionless force direction only; no installed spring, authorization drive, shock, or force witness. Journal heads are geometric stops only, not strength or captivation under wear. No tooth rating or continuous loaded release. Gross rod chord clearance is not loaded roller skew.'))
if __name__=='__main__':main()
