from common99 import *
use98()
from train98 import load,torque,assembly,audit
from math import *
import numpy as np
from scipy.optimize import brentq
def main():
    b=assembly();base=load(MASS);rows=torque(b,base);sample=json.loads((PEER/'forward-key98/train98.json').read_text())
    # Signed reactions and gearhead torque (less independent .30) scale
    # linearly with F in this fixed dry-loss model; check by native evaluation.
    f0=sample['screw_thrust_N'];r0=sample['signed_upper_bounds']
    assert max(abs((re['gearhead_Nmm']-.30)*base/f0-(r['gearhead_Nmm']-.30)) for r,re in zip(rows,r0))<1e-8
    torque_slope=max((r['gearhead_Nmm']-.30)/base for r in rows);fmax=(23.96-.30)/torque_slope
    mu=.23;k=rows[0]['thread_Nmm']/base
    av=hypot(.87,2.23)+.044;d=sqrt(3)*5.82;span=d*cos(radians(31))-.331
    ecc=hypot(4.95,2.23)+6.32;arm=d+.331;p=(20+mu*hypot(25,40)*W)/(1-mu**2);g=mu*p
    def eff(H,M,Q,pre,kap):
        D=1+kap+2*kap*(mu*arm+.36)/14
        fb=2*kap*mu*(av+.477)/14+D*(k*mu+.044)/span
        n=(kap*(2*(p*ecc+g*10.14+H*24.66+M)/14+g+H)
           +D*(k*p+(6.32+5.82+.044)*g+H*av+Q)/span+pre*(1+2*kap*mu*arm/14))/(1-fb)
        F=p+mu*n;hull=max((abs(x-a)+abs(x-z))/(z-a) for x in [-26.24,-16.36] for a in [-36.95,-36.69] for z in [-27.56,-26.33])
        return F+(Q+mu*1.5*(H*hull+2*M/(36.69-27.56)))/(k+mu*3.125)
    assert abs(eff(0,0,0,0,1)-base)<1e-9
    cases=[]
    for H,M,Q,pre,kap in [(0,0,0,0,1),(.75,1,1.175,.2,1.04)]:
        f=eff(H,M,Q,pre,kap);cases.append(dict(nut_side_force=H,nut_couple=M,extra_thread_torque=Q,preload=pre,kappa=kap,equivalent_thrust_N=f,gearhead_Nmm=[.30+(r['gearhead_Nmm']-.30)*f/base for r in rows]))
    bearings=[[n*base/f0 for n in r['shaft']['relay']['independent_max_each_N']] for r in r0]
    teeth=[]
    for i,((n,z),w) in enumerate(zip(sample['mesh_pair_teeth'],[.60,.60,1.45,1.45])):
        Ft=max(r['common_mesh_tangentials_N'][i] for r in rows);Fn=Ft/cos(radians(20))
        r1=.08*n*sin(radians(20));r2=.08*z*sin(radians(20))
        teeth.append(dict(pair=[n,z],width_mm=w,normal_envelope_N=Fn,
             Lewis_nominal_MPa=[Ft/(w*.16*pi*(.154-.912/h)) for h in (n,z)],
             pitch_Hertz_MPa=sqrt(Fn*200000/(2*(1-.30**2))*(1/r1+1/r2)/(pi*w))))
    emit('eject99',mass_g=MASS,ratio=sample['ratio'],teeth=sample['mesh_pair_teeth'],mesh_efficiency=.84,
         provisional_single_tooth_steel_pair=teeth,
         axial_push_branch_N=p,screw_thrust_N=base,rows=cases,F_at_limit=fmax,
         H_at_limit_if_only_Q_eq_0p9H_N=brentq(lambda h:eff(h,0,.9*h,0,1)-fmax,0,2),
         independent_relay_N=bearings,static_margin=98/max(map(max,bearings)),limit_Nmm=23.96,
         note='All four external meshes, both senses, signed finite bearing/mesh station intervals and dry collar included. The 14 mm guide bounds the crosshead; guide-only eject torque does not supply a missing wrench on the guest. Hyperstatic nut and preload unresolved.')
if __name__=='__main__':main()
