"""Recover the complete positive patch allocation of the archived Take 85 LP."""
from math import *
import sys,json,numpy as np
sys.path.insert(0,'base')
from pull83 import X,Y,Z,rays,wrench,boxes,contacts,linprog
def main():
 data=json.load(open('base/load85.json'))['cases']['0.0']['cage45_table'];a=radians(3);dg=4.5*(1-cos(a));r0=3.85+1.5/sqrt(2)+.020
 # Recover exact direction from the archived 72-angle discretisation.
 i=int(round(atan2(data['center'][2],data['center'][1])/(pi/36)))%72
 ang=i*pi/36;off=.05*np.array([0,np.cos(ang),np.sin(ang)]);d=off+(.0015+dg)*X
 A=[];tags=[];actual=[];pc=[];cc=[]
 def add(tag,j=None,q=None,f=None,tail=None,sl=None,p=0,c=0,pos=None):
  v=np.zeros(30)
  if j is not None:v[6+6*j:12+6*j]=wrench(q,f)
  if tail is not None:v[:6]=tail
  if sl is not None:v[-6:]=sl
  A.append(v);tags.append(tag);pc.append(p);cc.append(c);actual.append((j,pos,f))
 pts,ns,_=contacts()
 for j in range(6):
  if ns[j]@d<=.025:
   for f in rays(ns[j]):add('V'+str(j),tail=wrench(pts[j],f))
 qt=1.5*(-sin(a)*X+cos(a)*Y);sforce=-qt/1.5-.23*(cos(a)*X+sin(a)*Y)
 for j,az in enumerate(np.radians([0,120,240])):
  B=np.array([X,[0,cos(az),sin(az)],[0,-sin(az),cos(az)]]).T
  cen=B@np.array([-4.22+d[0]-dg,r0+dg+off@B[:,1],off@B[:,2]])
  for k,m,qs in [('tail',(X+Y)/sqrt(2),[-1.50*(X+Y)/sqrt(2)]),('sleeve',-qt/1.5,[qt]),('wall',-X,[.50*X+t*Z for t in [-3.20,-2.99,2.99,3.20]])]:
   for q in qs:
    for f in ([sforce] if k=='sleeve' else rays(m)):
     F=B@f;pos=cen+B@q
     add(k+str(j),j,q,f,tail=wrench(pos-d,-F) if k=='tail' else None,sl=wrench(pos,-F) if k=='sleeve' else None,p=F[0] if k=='tail' else 0,c=-F[0] if k=='wall' else 0,pos=B.T@pos)
 for x in [-14.30,-6.85]:add('guide'+str(x),sl=wrench(x*X+9.65*off/.05,-off/.05+.23*X))
 add('drive',sl=wrench(off,-X))
 A=np.array(A).T;tags=np.array(tags)
 # Freeze the complete reported wrench AND every positive group normal. The
 # original JSON did not specify a unique bearing-end split; return one realization.
 G=sorted(set(tags));E=np.vstack([A,*[tags==g for g in G]]);rhs=np.r_[-np.array(data['w']),np.zeros(24),[data['normals'].get(g,0) for g in G]]
 def solve(obj):
  s=linprog(obj,A_eq=E,b_eq=rhs,bounds=(0,None),method='highs')
  assert s.success and max(abs(E@s.x-rhs))<1e-8
  return s.x
 z=solve(np.zeros(len(tags)));pats=[]
 for k,(j,pos,f) in enumerate(actual):
  if tags[k].startswith('wall') and z[k]>1e-8:pats.append(dict(j=j,p=pos.tolist(),F=(-f*z[k]).tolist()))
 sides=[];sections=[]
 for j in range(3):
  for sign in [-1,1]:
   ix=[k for k,(jj,pos,f) in enumerate(actual) if tags[k]=='wall'+str(j) and sign*pos[2]>0]
   A3=np.zeros((3,len(tags)));norm=np.zeros(len(tags));norm[ix]=1.
   for k in ix:A3[:,k]=-actual[k][2]
   mm=[]
   for a3 in A3:mm.append([a3@solve(a3),a3@solve(-a3)])
   sides.append(dict(j=j,side=sign,n_max=norm@solve(-norm),force_components=mm))
   # Rectangular section while the two longitudinal arms are separate.
   # Exact LP envelopes over ALL feasible ray splits that preserve the witness.
   dy=5.96-4.38;dt=4.975-3.905;ar=dy*dt
   for xcut in [-8.45,-5.25]:
    ctr=np.array([xcut,(5.96+4.38)/2,sign*(4.975+3.905)/2]);M=np.zeros_like(A3)
    for k in ix:M[:,k]=np.cross(actual[k][1]-ctr,A3[:,k])
    def ab(c):return max(-c@solve(c),c@solve(-c))
    sig=max(ab(A3[0]/ar+u*6*M[1]/(dy*dt**2)+v*6*M[2]/(dt*dy**2)) for u in [-1,1] for v in [-1,1])
    shear=1.5*hypot(ab(A3[1]),ab(A3[2]))/ar+ab(M[0])/(.208*dy*dt**2)
    sections.append(dict(j=j,side=sign,x=xcut,area=ar,normal=sig,shear=shear,nominal_VM=hypot(sig,sqrt(3)*shear)))
 return dict(label='exploratory',patches=pats,nonunique_split_outer=sides,all_feasible_nominal_sections=sections,max_residual=float(max(abs(E@z-rhs))),scope='Local axes per roller. Fx positive = loads on cage; p includes Take 85 lateral offset in its world-frame witness. Freeze external wrench and positive group sums, not an equal-load assumption. Nominal linear beam stress only; end gradients, shear deformation, contact and local fillets excluded.')
if __name__=='__main__':print(json.dumps(main(),indent=2))
