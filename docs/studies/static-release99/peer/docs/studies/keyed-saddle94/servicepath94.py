"""All-stock geometry of tool access, keeper rotation, and one forward receiver pull."""
from survey94 import *
def sweep(q,d):
 v=q.to_mesh64();t=v.vert_properties[:,:3][v.tri_verts];d=np.array(d,dtype=float)
 t=t[np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])@d>1e-11]
 return union([q,q.translate(d)]+[hull(np.r_[a,a+d]) for a in t])
def main():
 b=book();m=pose(b,'LOCK',0,0,selector=0);rows=[]
 front=[n for n in m if (n in ['barrel mortise insert','barrel','V plate','pilot','slotted sleeve and skirt','rail-free cage','cage return bell','return shoulder','draw driver','annular ejector','rotating hollow nut','sleeve service pickup lip'] or n.startswith(('insert draw screw ','cage ground station ','spline ','sleeve band ','eject bush','cage reset abutment','bush spine','bush bridge','pilot web','roller ','series spring','front barrel ear','skirt pickup screw')))]
 def audit(key,q,skip=(),working=()):
  aa=bb(q);near={n:z for n,z in m.items() if n not in skip and np.all(np.minimum(aa[3:],bb(z)[3:])-np.maximum(aa[:3],bb(z)[:3])>-.30)}
  hh=sorted([[v,'swept',n] for n,z in near.items() if cand(aa,bb(z)) and (v:=max(0.,(q^z).volume()))>1.e-10],reverse=True)
  vals=sorted((q.min_gap(z,.30),k) for k,z in near.items())
  g,k=min(vals,default=(.30,None))
  free,fn=min(((v,k) for v,k in vals if k not in working),default=(.30,None))
  return dict(designated_seating_faces=list(working),other_stock_gap_mm=free,limiting_nonworking=fn,step=key,lower_or_capped_gap_mm=g,closest=k,overlap_mm3=hh,zero_or_tangent_parts=[n for dd,n in vals if dd<1e-8],other_parts=len(m)-len(set(skip)&m.keys()))
 def bit(p,x,rad,high=30,hexagon=True):
  return (M.cylinder(high-x,rad,rad,6).rotate([0,90,0]).translate([x,*p]) if hexagon else cyl((x,high),rad,*p))
 # Undocked/powered-down, q=0 service fixture. Check actual engagement of
 # narrow hex tool against target as well as a bounding cylinder through other stock.
 fast=[('eject rod tie '+str(a),yz(5.82,a),-.08,.16) for a in EP]+[('draw receiver tie bolt',np.zeros(2),-11.20+1.29,.36)]+[('front receiver screw '+str(i),yz(11.97,az),-3.73,.30) for i,az in enumerate([80,187,320])]
 for n,p,x,r in fast:
  rows.append(audit('bit working engagement: '+n,bit(p,x,r),[]))
  rows.append(audit('entire rotating bit to '+n,bit(p,x,r,hexagon=False),[n]))
  row=audit('withdraw '+n,sweep(m[n],[40,0,0]),[n],['front barrel ear '+n.split()[-1]] if n.startswith('front receiver screw') else []);rows.append(row)
  if row['lower_or_capped_gap_mm']<1e-8:
   row['other_than_designated_head_seat']=audit(n,sweep(m[n],[40,0,0]),[n,row['closest']])
   row['released_after_0p065_mm']=audit(n,sweep(m[n].translate([.065,0,0]),[39.935,0,0]),[n])
  del m[n]
 for i,az in enumerate([100,220,340]):
  cp=yz(11.50,az);pv=np.r_[0,cp];n='nut service clip '+str(i)
  rows.append(audit('bit working engagement: '+n,bit(cp,-18.27,.31),[]));rows.append(audit('entire rotating bit to '+n,bit(cp,-18.27,.31,hexagon=False),[n]))
  base=m[n];verts=mesh(base);rho=max(np.linalg.norm(verts[:,1:]-cp,axis=1));minimum=1.;cells=0;bad=[]
  # Contact with its own axial captive shoulder is a designated bearing
  # interface. Every OTHER installed component, including hub, remains.
  def cell(l,u,depth):
   nonlocal cells,minimum
   a=(l+u)/2;d=2*rho*sin(radians((u-l)/4));q=base.translate(-pv).rotate([a,0,0]).translate(pv);aa=bb(q)
   for k,z in m.items():
    if k in (n,'nut clip rear boss '+str(i)):continue
    bz=bb(z);g=np.linalg.norm(np.maximum(0,np.maximum(aa[:3]-bz[3:],bz[:3]-aa[3:])))
    if g<d+.1:g=q.min_gap(z,d+.10)
    if g<=d+1e-8:
     if depth<12:cell(l,a,depth+1);cell(a,u,depth+1)
     else:bad.append([a,k,(q^z).volume(),g,d])
     return
    lo=g-d
    # An early minimum is conservative even when this cell is split later.
    minimum=min(minimum,lo)
   cells+=1
  cell(0,90,0);m[n]=base.translate(-pv).rotate([90,0,0]).translate(pv)
  rows.append(dict(step='turn '+n,certified_cells=cells,unresolved=bad[:12],unresolved_count=len(bad),lower_gap_mm=minimum if not bad else None))
 # Hold the three quarter-turn clip drivers at their released angle for the
 # entire pull. Long handles stay ahead of the carriage, not inside the Kin.
 hold=[]
 for i,az in enumerate([100,220,340]):
  cp=yz(11.50,az);pv=np.r_[0,cp];kn='clip holding tool '+str(i)
  rod=bit(cp,-18.27,.31,46.).translate(-pv).rotate([90,0,0]).translate(pv)
  hold.append(audit(kn,rod,[]));m[kn]=rod
 # Removable plate positively holds each independent slide using separate
 # shoulder spacers and pull studs, rather than assuming co-motion of loose parts.
 # Thread contacts are cylindrical reserves; they do not establish pull strength.
 plate=cyl((2.7,3.6),11.03);holes=[(n,fc+phase('LOCK',0)[b[n][1]][0],p,d,.23,.255) for n,fc,p,d in fixture_holes()]
 # Replace the removed central draw tie with an enlarged service stud in
 # the existing recessed driver socket (-11.48..-10.96, plus draw reset).
 holes.append(('draw driver',-10.96+1.29,np.zeros(2),.47,.70,.735))
 studs={};sockets={};fixture_rows=[]
 for i,(n,face,p,d,r,rb) in enumerate(holes):
  if n=='rail-free cage':d=.345 # avoid the larger rods behind the tapped plate
  rad=r+.14;head=r+.16
  plate-=cyl((2.68,3.63),rb,*p)
  # The solid spacer annulus contacts only its designated face (positive axial
  # load path, no artificial gap interpreted as a usable clamping seat).
  collar=ring((face,2.71),rb,rad,*p)
  plate+=collar
  stud=cyl((face-d+.035,3.605),r,*p)+cyl((3.60,4.02),head,*p)
  stud-=M.cylinder(.27,r*.67,r*.67,6).rotate([0,90,0]).translate([3.79,*p])
  studs['fixture stud '+str(i)]=stud
  sockets['fixture socket '+str(i)]=bit(p,3.84,r*.60)
  seat=ring((face-.012,face-.002),rb+.012,rad-.008,*p)
  thread=ring((face-d+.05,face-.025),rb+.012,rb+.025,*p)
  fixture_rows.append(dict(target=n,face_x=face,axis_yz=p.tolist(),thread_envelope_depth_mm=d-.035,seat_backing_fraction=(seat^m[n]).volume()/seat.volume(),tapped_wall_fraction=(thread^m[n]).volume()/thread.volume()))
 # A plate with projecting blind standoffs approaches from the front;
 # then each screw and driver approach independently.
 other=dict(m);fixture=[]
 fixture.append(audit('install empty puller and spacers',sweep(plate,[40,0,0]),[],sorted({t[0] for t in holes})))
 m['extractor plate']=plate;front.append('extractor plate')
 for i,(kn,q) in enumerate(studs.items()):
  fixture.append(audit('insert '+kn,sweep(q,[40,0,0]),[],['extractor plate']));m[kn]=q;front.append(kn)
  fixture.append(audit('drive '+kn,sockets['fixture socket '+str(i)],[]))
 # Exterior attachment cylinder is a handling boss, not a modeled robot joint.
 neg=audit('negative control, pull nut only with other receiver stock in place',sweep(m['rotating hollow nut'],[36,0,0]),['rotating hollow nut'])
 # Start with geometric mounting seats tangent. Show entire lift and released stroke separately.
 group=[]
 for n in front:
  q=m[n];sw=sweep(q,[36,0,0]);row=audit(n,sw,front,['front receiver boss '+n.split()[-1]] if n.startswith('front barrel ear') else []);group.append(row)
  if row['lower_or_capped_gap_mm']<1e-7:
   row['other_than_designated_seat']=audit(n,sw,front+[row['closest']]);q=q.translate([.065,0,0]);row['after_0p065_lift']=audit(n,sweep(q,[35.935,0,0]),front)
 beyond={n:bb(m[n])[0]+36 for n in front};fixedmax=max(bb(q)[3] for n,q in m.items() if n not in front and not n.startswith('clip holding tool'))
 retained_kin_stock=sum(n not in front and not n.startswith('clip holding tool') for n in m)
 # After all receiver stock has cleared x=+12, a transverse bench transfer
 # cannot intersect any remaining Kin stock by x-separation. Withdraw the held
 # release tools along +x first; explicitly include the now extracted stock.
 for n in front:m[n]=m[n].translate([36,0,0])
 tail=[]
 for i in range(3):
  n='clip holding tool '+str(i);tail.append(audit('withdraw '+n,sweep(m[n],[85,0,0]),[n]));del m[n]
 # On the bench keep the working fixture. Unbolt rear pickup fingers. Cone
 # swept stock for helical unscrewing: full angular envelope over a 6 mm
 # rearward (12-turn) M18×.5 withdrawal. Below the designed female thread
 # use an inscribed BELOW-material inner radius; never fill the nut bore.
 m={n:m[n].translate([-36,0,0]) for n in front}
 for i,az in enumerate([60,210,295]):
  n='skirt pickup screw '+str(i);p=yz(8.10,az)
  drv=M.cylinder(9,.15,.15,6).rotate([0,90,0]).translate([-32.18,*p])
  tail.append(audit('bench rear bit '+n,drv,[]))
  tail.append(audit('bench withdraw '+n,sweep(m[n],[-5,0,0]),[n],['sleeve service pickup lip']));del m[n]
 n='sleeve service pickup lip';tail.append(audit('bench withdraw three pickup fingers',sweep(m[n],[-6,0,0]),[n],['slotted sleeve and skirt']));del m[n]
 n='rotating hollow nut';v=mesh(m[n]);rc=max(np.linalg.norm(v[:,1:],axis=1))
 helix=ring((v[:,0].min()-6.,v[:,0].max()),8.74*cos(pi/N)-.001,rc/cos(pi/N)+.001)
 # Three-lug tube spanner captured by the projecting nut keys. From
 # behind on the bench: engage axially, then turn counter to the male helix.
 span=(-23.42,-20.87);keytool=ring(span,9.399,10.18)
 for az in [45,165,285]:
  keytool-=loc(box((-23.45,-20.84),(9.32,9.856),(-.421,.421)),az)
 tail.append(audit('bench engage three-key tube spanner',sweep(keytool,[-6,0,0]),[]))
 env=ring((span[0]-6.,span[1]),9.399*cos(pi/N)-.001,10.18/cos(pi/N)+.001)
 tail.append(audit('bench spanner helical motion; keyed nut co-turns',env,[n]))
 tail.append(audit('bench remove helical nut; only mating male thread excluded',helix,[n,'slotted sleeve and skirt']))
 thread_exit_gap=bb(m['slotted sleeve and skirt'])[0]-(bb(m[n])[3]-6)
 dump('servicepath94.json',dict(label='exploratory',initial='Undocked, yaw zero, LOCK/reset q=0; primary dog seated, cam 0. Ideal datum, external support required against gravity and residual torque.',steps=rows,clip_tool_holds=hold,bench_and_final_release=tail,nut_to_skirt_after_12_turns_mm=thread_exit_gap,puller_stations=fixture_rows,puller_install=fixture,front_member_sweeps=group,negative_control=neg,remaining_parts=retained_kin_stock,minimum_x_of_extracted_set=min(beyond.values()),max_x_of_remaining_kin=fixedmax,nut_exit_axial_gap_mm=beyond['rotating hollow nut']-fixedmax,travel_mm=36,scope='All listed installed stock, including shells, outer race, rotating indexed journal/gear and drive machinery left in place. Strict gaps are nominal polygon distances capped at .30 mm. Fastener threads/engagement and seating represented by envelopes; use angular sweep for the clip, straight withdrawal for relieved screw bodies. No proof of carried elastic preload, fixture grip, retention, disassembly force or field service life.'))
if __name__=='__main__':main()
