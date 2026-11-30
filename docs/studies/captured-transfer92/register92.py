"""Registered interface nominal interval audit; intentional zero-gap pairs kept separate."""
from survey92 import *
def main():
 b=book();js=json.load(open('frontier92.json'));rows=[]
 for h,g in js['registered_interface']:
  z=b[g][0].translate([PITCH,0,0]);q=b[h][0]
  contact='V seat' if h=='V plate' and 'ball and stem' in g else 'working shoulder' if h.startswith('roller ') and g=='own tri-flat pin' else 'ejection face' if (h=='annular ejector' and g=='own eject boss') else None
  intervals=[('DRAW',0,1),('UNLOCK',0,1/3),('UNLOCK',1/3,1),('EJECT',0,.60/8.10),('EJECT',.60/8.10,1)]
  def vec(p,t):
   d=phase(p,t);return np.asarray(d[b[h][1]])-d['guest']
  maxvol=0.;nc=0;gap=99.;un=[]
  for ph,lo,hi in intervals:
   def at(l,r,dep=0):
    nonlocal nc,gap,maxvol
    mid=(l+r)/2;u=vec(ph,mid);dd=np.linalg.norm(np.maximum(abs(vec(ph,l)-u),abs(vec(ph,r)-u)))+1e-10;f=q.translate(u)
    ds=f.min_gap(z,dd+.15)
    if ds>dd+1e-9:nc+=1;gap=min(gap,ds-dd);return
    vol=max(0.,(f^z).volume());maxvol=max(vol,maxvol)
    if contact or dep>=14 or dd<1e-8:
     un.append([ph,l,r,vol]);return
    at(l,mid,dep+1);at(mid,r,dep+1)
   at(lo,hi)
  enclosures=[]
  if contact:
   # Each registered contact trajectory is straight on each split interval: roller
   # slides only axially on the DRAW flat, radially on UNLOCK, then axial guest travel.
   for ph,lo,hi in intervals:
    u,v=vec(ph,lo),vec(ph,hi)
    if h.startswith('roller '):
     a=int(h.split()[1]);parts=[loc(zpin(-4.22,G0,(-3.84,3.84),.5),a),loc(crownroller().translate([-4.22,G0,0]),a)]
     sw=union((p.translate(u)+p.translate(v)).hull() for p in parts);vol=(sw^z).volume()
    elif h=='V plate':
     a=int(g.split()[-1]);sph=M.sphere(1.5,N).translate(xyz(0,8.2,a));post=cyl((1.14,1.73),.87,*yz(8.2,a))
     sw=union((p.translate(-u)+p.translate(-v)).hull() for p in [sph,post]);vol=(sw^q).volume()
    else:
     sw=(z.translate(-u)+z.translate(-v)).hull();vol=(q^sw).volume()
    enclosures.append([ph,lo,hi,max(0.,vol)])
  samples=[]
  if un:
   for ph,lo,hi in intervals:
    for t in np.linspace(lo,hi,33):
     v=(q.translate(vec(ph,t))^z).volume()
     if v>1e-9:samples.append([ph,t,v])
  rows.append(dict(host=h,guest=g,designated_contact=contact,whole_branch_contact_swept_overlap_mm3=enclosures,separated_cells=nc,separated_lower_gap=gap if not un else None,unclosed_count=len(un),first_unclosed=un[:1],largest_checked_volume=max([maxvol]+[s[2] for s in samples]),sample_hits=samples[:2]))
 dump('register92.json',dict(label='exploratory',rows=rows,scope='Tail fixed under registration. Only designated V seat, roller shoulder and eject ring/boss may contact. No contact acceptance from mesh residual magnitude; interval bounds certify only strictly separated pairs. Curve coordinates monotone within each listed subinterval.'))
if __name__=='__main__':main()
