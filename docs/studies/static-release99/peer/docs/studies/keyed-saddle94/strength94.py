"""Nominal tooth and shaft comparisons. No actual flank, fillet, heat treatment or life."""
from math import *
import json,itertools,numpy as np
from head82 import dump
def main():
 j=json.load(open('drives94.json'));widths=[v-u for u,v in j['mesh_faces']]
 gears=[(18,27),(27,51),(18,24),(24,50)];m=.16;alpha=radians(20)
 records=[]
 for thrust in [35.,53.482]:
  cases=[r for r in j['rows'] if r['screw_thrust_N']==thrust];teeth=[]
  for i,(a,b) in enumerate(gears):
   F=max(r['common_mesh_tangentials_N'][i] for r in cases);W=widths[i];R=(m*a/2)*(m*b/2)/(m*(a+b)/2)*sin(alpha)
   teeth.append(dict(teeth=[a,b],face_mm=W,tangent_N=F,lewis_nominal_MPa=F/(W*m*pi*(.154-.912/min(a,b))),pitch_line_Hertz_MPa=sqrt((F/cos(alpha))*200000/(2*(1-.30**2))/(pi*R*W))))
  # Statically determinate journal reactions at catalog face extremes; same
  # mesh force directions as the torque audit, not a total-force scalar.
  best=[0];pin={}
  for r in cases:
   C=np.array(r['axes_YZ']);e=np.diff(C,axis=0);e/=np.linalg.norm(e,axis=1)[:,None];d=e*tan(alpha)+r['sign']*np.array([1,-1,1,-1])[:,None]*e[:,::-1]*[-1,1]
   f=np.array(r['common_mesh_tangentials_N']);G=j['mesh_faces'];A,B=j['bearing_station_intervals'][2];T=max(f[1]*.08*51,r['shaft']['relay']['incoming_balance_Nmm']);D=1.998
   F=np.array([f[1]*d[1],-f[2]*d[2]])
   for a,b,u,v in itertools.product(A,B,G[1],G[2]):
    x=np.array([u,v]);left=-((b-x)/(b-a))@F;right=-F.sum(axis=0)-left
    for h in [a,b,u,v]:
     M=np.linalg.norm(max(0,h-a)*left+max(0,h-b)*right+np.maximum(0,h-x)@F)
     sv=hypot(32*M/(pi*D**3),sqrt(3)*16*T/(pi*D**3))
     if sv>best[0]:best=[sv,M,T,a,b,u,v,h]
   for name,i,pads,bands in [('split 27T',1,[[-37.74,-37.49],[-34.51,-34.26]],[[-37.42,-37.36],[-34.64,-34.58]]),('24T',3,[[-33.06,-32.87],[-31.28,-31.03]],[[-32.80,-32.655],[-31.495,-31.35]])]:
    z=pin.get(name,[0]);force=np.array([f[i-1]*d[i-1],-f[i]*d[i]])
    for s,t,g,h in itertools.product(*bands,G[i-1],G[i]):
     x=np.array([g,h]);l=((t-x)/(t-s))@force;v=force.sum(axis=0)-l
     for a,b in itertools.product(*pads):
      L=-((b-s)*l+(b-t)*v)/(b-a);R=-l-v-L
      for y in [a,b,s,t]:
       M=np.linalg.norm(max(0,y-a)*L+max(0,y-b)*R+max(0,y-s)*l+max(0,y-t)*v)
       sv=32*M/(pi*.75**3)
       if sv>z[0]:z=[sv,M,g,h,s,t,a,b,y]
    pin[name]=z
  records.append(dict(thrust_N=thrust,teeth=teeth,relay_gross_VM_M_T_and_stations=best,station_edge_idler_pin_gross_bending_MPa_M_and_stations=pin))
 dump('strength94.json',dict(label='exploratory',rows=records,assumptions='Module .16 spur 20 deg; trial E200 GPa nu=.30, 20deg full-depth empirical y=.154-.912/z for comparison only. Relieved roots, unequal tooth sharing and actual profile not captured. Pitch Hertz ideal single normal line contact. Shaft screen gross solid cylinders, two transverse force components, static simply supported; enumerates finite band extremes, not stress concentrations, local web strength, fatigue or a solver-native acceptance result. Pin bending isolates the two bearing lines and ground-pad reactions; no allowance for local edge or jetting pressure.'))
if __name__=='__main__':main()
