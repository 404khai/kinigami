"""Reapply the frozen auditors without writing into the Take 94 input directory."""
from assembly98 import *
import importlib
def run(n,func='main'):
 src=(BASE/(n+'94.py')).read_text()
 env=dict(vars(importlib.import_module(n+'94')))
 def output(name,obj):emit(name.removesuffix('94.json')+'98',obj)
 # Redirect only direct inputs which this overlay recomputes; other Take 94
 # sources/inputs remain hash-verified and frozen. No old 94 result as an output.
 for dep in ['phase-pairs','frontier','allstock','resolve','yaw']:
  src=src.replace("open('"+dep+"94.json')","open("+repr(str(ROOT/(dep+'98.json')))+")")
 if n=='resolve':src=src.replace("open(n+'94.json')","open(OUT/(n+'98.json'))")
 if n in ['frontier','register']:
  start=src.index("intervals=[('DRAW'")
  src=src[:start]+'intervals=INTERVALS'+src[src.index('\n',start):]
 if n=='bridge':
  # Moving return forks have many coplanar faces; their inherited triangle
  # union occasionally changed interval subdivisions on cold replay. For
  # sector tests use the larger convex swept volume instead.
  src=src.replace("else sweep(f,[2.62,0,0])","else hull(np.vstack((mesh(f),mesh(f)+[2.62,0,0])))")
  src=src.replace("Exact Minkowski translation of triangular solid boundary for draw and follower strokes","Convex sweep enclosure for translating follower/sector checks; triangular boundary sweeps for the separate draw and stop-bridge checks")
 if n=='check':
  src=src.replace('cache={};worst','cache={};worst').replace('(n,k,tags[g],tags[h])','(n,k,ph,t,yaw)')
 if n=='servicepath':
  src=src.replace("yz(5.82,a),-.08,.16","yz(5.82,a),-.08-SHIFT,.16")
 if n=='allstock':
  # The annulus now has aft sockets and the rod a radial key: convex swept
  # hull encloses both regardless of actual selector/catch timing.
  pass
 exec(compile(src,n+'94.py','exec'),env)
 env.update(book=assembly,pose=pose98,phase=phase98,fixture_holes=fixture98,SHIFT=SHIFT,INTERVALS=INTERVALS,dump=output,OUT=ROOT)
 if n=='clear':emit('clear98',env[func]())
 else:env[func]()
if __name__=='__main__':run(*sys.argv[1:])
