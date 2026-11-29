from shapeprobe86 import *
fn='foot 1';print('feet',contacts({fn:m[fn]},{n:q for n,q in m.items() if n!=fn}))
for k in ['sleeve 0615/06-1','eject 0615/06-1','selector 0615/06-1']:
 for n in ['clamshell 0','clamshell 1']:
  q=m[k]^m[n]
  if q.volume()>1e-9:print(k,n,q.volume(),bb(q))
