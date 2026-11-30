"""Finite indexed tooth geometry for the reprofiled pair; signed dry-load screen."""
from assembly98 import *
from gear98 import torque,geometry,X,audit
def profile(z,c,ph):
 m=.16;R=m*z/2;r0=R-1.4*m;rb=R*cos(radians(20));ro=R+m
 radii=np.r_[r0,np.linspace(rb,ro,17)]
 def half(r):
  a=acos(min(1,rb/r));return pi/(2*z)+tan(radians(20))-radians(20)-tan(a)+a-.005/R
 pts=[]
 for i in range(z):
  a=2*pi*i/z+ph
  for r,t in [(r,-half(r)) for r in radii]+[(r,half(r)) for r in reversed(radii)]:
   pts.append([-r*sin(a+t),r*cos(a+t)])
 q=CrossSection([np.array(pts)]).extrude(X[1]-X[0]).rotate([0,90,0]).translate([X[0],*c])
 return q
def load(mass):
 j=json.load(open('drives94.json'));k=j['rows'][0]['thread_Nmm']/j['rows'][0]['screw_thrust_N']
 mu=.23;W=mass*9.80665/1000;p=(20+mu*hypot(25,40)*W)/(1-mu*mu);g=mu*p;d=sqrt(3)*5.82;b=d*cos(radians(31))-.331;arm=d+.331;ae=hypot(.87,2.23)+.044;ecc=hypot(4.95,2.23)+6.32
 D=2+2*(mu*arm+.36)/14;feedback=2*mu*(ae+.477)/14+D*(k*mu+.044)/b
 force=p+mu*((2*(p*ecc+g*(8.2+1.94))/14+g+D*(k*p+(6.32+5.82+.044)*g)/b)/(1-feedback))
 return force
def main():
 raw=book();b=assembly();g=Book(raw);c=geometry(g,23);v=audit.C[2];a=atan2((v-c)[1],(v-c)[0])
 w=profile(55,v,a+pi+pi/55);p=profile(23,c,a)
 def rotate(q,c,rad):return q.translate([0,*(-c)]).rotate([degrees(rad),0,0]).translate([0,*c])
 meshes=[]
 for i in range(65):
  t=2*pi*i/(64*23);x=rotate(p,c,t);y=rotate(w,v,-t*23/55);meshes.append([i,x.min_gap(y,.1),overlap(x,y)])
 r=b['eject train teeth 0'][0];N='eject F3-8M 0 seat'
 def n_gap(n):return r.min_gap(b[n][0],.50)
 V=raw[N][0].volume()-b[N][0].volume()
 mass=json.loads((ROOT/'package98.json').read_text())['ledger_subtotal_g']
 rows=torque(b,load(mass));ax=np.array(rows[0]['axes_YZ'])
 for row in rows:
  F=row['common_mesh_tangentials_N'];s=row['sign'];u=np.diff(ax,axis=0);u/=np.linalg.norm(u,axis=1)[:,None];vec=u*tan(audit.PA)+s*np.array([1,-1,1,-1])[:,None]*u[:,::-1]*[-1,1]
  for i in [0,2]:
   fs=np.array(([F[i-1]*vec[i-1]] if i else [])+[-F[i]*vec[i]])
   row['shaft'][audit.names[i]]['independent_max_each_N']=[max(np.linalg.norm(co[j]@fs) for co in audit.coeffs(i,True,0)) for j in range(2)]
 ratio=(27/18)*(55/23)*(24/18)*(50/24)
 oldm=json.load(open('package94.json'))['ledger_subtotal_g'];r94=torque(b,load(oldm))
 # Swept tooth annulus is checked against every other modeled part,
 # not just the force model. Split idler is rigid on its unchanged axis.
 h=hits(r,pose98(b,'PARK',0,0))
 emit('train98',dict(label='exploratory',ratio=ratio,mesh_pair_teeth=[[18,27],[23,55],[18,24],[24,50]],module_mm=.16,center_distance_reprofiled_pair_mm=np.linalg.norm(c-v),bearing_stations_mm=audit.B,gear_stations_mm=audit.G,largest_center_error_mm=max(map(abs,rows[0]['mesh_center_errors_mm'])),reprofiled_pair_mesh_samples=meshes,sample_scope='20 degree fixed-center spur involutes from base circle to addendum, radial connection to the 1.4m root, .005 mm flank thinning per flank; 65 indexed 3D samples over one pitch. No hob/trochoid, lead error, bending or contact-strength rating. Ledger still uses gross tooth envelopes.',seat=dict(pre_relief_overlap_mm3=overlap(r,raw[N][0]),relief_mm3=V,remaining_volume_fraction=b[N][0].volume()/raw[N][0].volume(),components=len(b[N][0].decompose()),relieved_seat_gap_mm=n_gap(N),F3_bearing_gap_mm=n_gap('eject F3-8M 0'),cell_tray_gap_mm=n_gap('cell cassette'),rim_hits=h,original_692_shoulder_dimensions_unchanged=True),signed_upper_bounds=rows,Take94_mass_crosscheck_Nmm=[r['gearhead_Nmm'] for r in r94],mass_g=mass,screw_thrust_N=load(mass),conditional_limit_Nmm=23.96,minimum_margin_Nmm=23.96-max(r['gearhead_Nmm'] for r in rows),limits='Signed hard-contact model, .84 efficiency per mesh, .23 dry sliding; old eccentricity and conservative overhang retained for the shortened face. Not measured stall torque, service duty, tooth strength, bearing life, seat stiffness, loaded alignment or an as-built tolerance stack.'))
if __name__=='__main__':main()
