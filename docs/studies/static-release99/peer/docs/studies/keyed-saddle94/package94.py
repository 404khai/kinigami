"""Installed part ledger, support polygon, one-planet reaction and ejector sensitivities."""
from survey94 import *
def run():
 b=book();m=pose(b,'DRAW',1,0);parts=[];groups={};props={}
 density={'H1025':.00780,'steel':.00785,'bronze':.0088,'spring':.00785,'7075':.00281,'PA12':.00102,'wire':.00896,'electronics':.00896,'bearing':.00785}
 for n,q in m.items():
  _,g,mt,k=b[n];me=q.to_mesh64();v=mesh(q);ref=v.mean(axis=0);t=v[me.tri_verts]-ref;w=np.einsum('ij,ij->i',t[:,0],np.cross(t[:,1],t[:,2]));V=w.sum()/6;cent=ref+w@(t.mean(axis=1)*.75)/w.sum()
  mass=0 if k=='air' else 14.8 if n=='cross roller CRBT205A' else .84 if ' F3-8M ' in n and not n.endswith('seat') else 6.0 if mt=='catalog' else 2.9 if mt=='cell' else V*density[mt]
  parts.append(dict(part=n,group=g,mat=mt,stock=k,box_mm=bb(q).tolist(),mesh_volume_mm3=V,ledger_mass_g=mass,centroid_mm=cent.tolist()))
  props[n]=(mass,cent);groups[mt]=groups.get(mt,0)+mass
 feet=[]
 for n,q in m.items():
  if n.startswith('foot '):
   v=mesh(q);feet.extend(v[v[:,2]<v[:,2].min()+.0001,:2])
 net=sum(x[0] for x in props.values());cent=sum(w*v for w,v in props.values())/net;h=ConvexHull(feet);planes=h.equations
 # Simultaneous displacement debit from DRAW datum, independent per part. Includes
 # total coil mass change via missing-mass caveat; physical spring mass held constant.
 deb=0.
 for n,(w,z) in props.items():
  g=b[n][1]
  if g=='yaw':d=2*np.linalg.norm((z-PIV)[:2])*sin(radians(7.5))
  elif g in ['nut','drot']:d=2*np.linalg.norm(z[1:]-(yz(17.70,DANG) if g=='drot' else 0))
  elif g=='cam':
   a=radians(SCLOCK);d=2*np.hypot(z[0]-SCENTER[0],z[1]*cos(a)+z[2]*sin(a)-SCENTER[1])
  elif g=='guardrot':d=2*np.linalg.norm((z-ik.pivot) [1:])
  elif ik.motions(g):d=max(np.linalg.norm(v) for v in ik.motions(g))
  elif g.startswith('r') and g[1:].isdigit():d=np.hypot(.22,G1-G0)
  else:d={'spin':2.62,'stop':2.62,'dpin':2.62,'sleeve':4.60,'eject':8.10,'draw':1.29,'cage':.245,'coil':1.29}.get(g,0.)
  deb+=w*d/net
 margin=min(-planes[:,:2]@cent[:2]-planes[:,2])
 dump('package94.json',dict(label='exploratory',parts=parts,ledger_subtotal_g=net,material_subtotals_g=groups,com_DRAW_end=cent.tolist(),sole_hull_mm=np.array(feet)[h.vertices].tolist(),min_COM_to_support_edge_mm=margin,all_motion_gross_COM_displacement_debit_mm=deb,remaining_projected_margin_mm=margin-deb,mass_note='Trial density/gross stock and partial catalog masses, no as-built mass upper. Assumes 4 coplanar rigid feet on level ground with gravity only; not dynamics, payload or actual stability.'))
if __name__=='__main__':run()
