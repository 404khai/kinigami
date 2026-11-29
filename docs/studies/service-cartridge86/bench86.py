from survey86 import *
def main():
 b=book();m=pose(b,'LOCK',0,0,selector=176);rows={}
 # Exact 3D Minkowski sum with an axis-segment for polyhedral solids:
 # retain the initial shape and extrude every positive-normal triangle. This
 # preserves concavities/central holes and encloses the continuous trajectory.
 def swept(q,delta):
  v=q.to_mesh64();t=v.vert_properties[:,:3][v.tri_verts];d=np.array(delta)
  t=t[np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])@d>1.e-10]
  return union([q,q.translate(d)]+[hull(np.r_[a,a+d]) for a in t])
 def test(key,q,obs,d):
  sw=swept(q,d);hits=contacts({key:sw},{k:m[k] for k in obs});rows[key]=dict(travel=d,obstacles=list(obs),swept_intersections=hits,positive_swept_gap_to_obstacles_mm=min(sw.min_gap(m[k],.40) for k in obs) if not hits else None)
 for n in ['pcb','cell']:
  foot=[k for k in m if k.startswith('foot')];test(n+' lid versus supports',m[n+' lid'],foot,[0,*yz(12.,PCB if n=='pcb' else CELL)])
 q=m['pcb lid'];obs=[k for k in m if k!='pcb lid' and not k.startswith('pcb M2 screw')];test('whole PCB lid after screws removed',q,obs,[0,*yz(12.,PCB)])
 bearing=['cross roller CRBT205A','cross roller front seat','cross roller split shim','cross roller removable rear cap']
 nu='rotating hollow nut';part=m[nu]+m['102T teeth']+m['nut angular scale']
 test('negative control integral rear journal collar left on',part+m['removable nut journal keeper'],bearing,[29.,0,0])
 test('front extraction after removing rear journal keeper',part,bearing,[29.,0,0])
 obs=[n for n in m if n not in [nu,'102T teeth','nut angular scale','removable nut journal keeper']]
 test('same nut forward through whole installed Kin',part,obs,[29.,0,0])
 # Rear removal of outer-race cap and complete unfused nut-bearing cartridge.
 pack=[nu,'102T teeth','nut angular scale','removable nut journal keeper','cross roller CRBT205A','cross roller split shim']
 test('rear cap on installed assembly',m['cross roller removable rear cap'],[n for n in m if n!='cross roller removable rear cap'],[-19.,0,0])
 test('complete cartridge rear after removing cap',union(m[n] for n in pack),[n for n in m if n not in pack+['cross roller removable rear cap']],[-29.,0,0])
 dump('bench86.json',dict(label='exploratory',rows=rows,method='All front-facing triangles extruded along complete segment plus endpoints; exact polyhedral swept occupancy up to CSG tolerance. All listed solids remain installed. Rear keeper removal requires tool/release; no thread strength, wear, preload, press removal or access inferred. Geometric bench path is not an installed service sequence.'))
if __name__=='__main__':main()
