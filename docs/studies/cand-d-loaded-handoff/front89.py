"""Actual relieved-cheek section and pilot/guide support screens for fixed interface geometry."""
from math import *
import json,numpy as np
from scipy.integrate import quad
from eject89 import MU,EC,A,P,k,h
from split89 import config,t
def boxpilot():
 # All level states in table rectangular force box with exactly one cylindrical
 # pilot normal, pure +x slip, no cheek/ball contact and coplanar ring pressure.
 # P <=20+mu*Npilot, Npilot<=||Wside||+mu*P. Independent of pressure/torque splits.
 # The moment box can remove states, not invalidate this upper envelope.
 side=hypot(25,40)*.6867;p=(20+MU*side)/(1-MU*MU);h=MU*p
 ae=np.linalg.norm(EC-A)+.044;L=14;d=sqrt(3)*5.82;b=d*cos(radians(31))-.071-.26
 # Ring tangential tractions induce absolute torsion <=mu*(Rring+RA)*P about A,
 # and transverse moment <= (x_ring - front plane)*mu*P.
 # Ignore favorable pressure point correlation; maximize all demands separately.
 rho=6.32+5.82+.044;ecc=np.linalg.norm(EC)+6.32
 D=2+2*(MU*(d+.071+.26)+.36)/L
 fb=2*MU*(ae+.477)/L+D*(k*MU+.044)/b
 N=(2*(p*ecc+h*(8.20+1.94))/L+h+D*(k*p+rho*h)/b)/(1-fb);F=p+MU*N
 with config(straddle='split90'):T=t(F)
 return dict(P_upper=p,pilot_N_upper=side+MU*p,ring_shear_upper=h,Nguide_upper=N,F_upper=F,T_upper=T,
   needs_H_M_Q_and_redundant_preload_zero=True,not_a_witness_at_upper=True)
def section():
 # positive half-arm in radial y and tangential t; opposed mate is mirrored.
 c=cos(radians(40));s=sin(radians(40));hi=3.28
 def raw(i,j):
  return quad(lambda y:y**i*max(0.,hi**(j+1)-max(2.90,(5.25-c*y)/s)**(j+1))/(j+1),4.25,4.48,
      points=[(5.25-s*2.90)/c],epsabs=1e-13)[0]
 a=raw(0,0);y=raw(1,0)/a;tt=raw(0,1)/a;I=raw(2,0)-y*y*a
 w=json.load(open('base/load85.json'))['cases']['0.0']['cage45_table'];f=w['normals']['wall0']
 yc=4.93066017178+4.5*(1-cos(radians(3)))+w['center'][1];M=(yc-y)*f
 # Hypothetical axial-only wall resultant at loaded center: mean+bending
 # at the most distant fiber in both arms taken AS A PAIR (no equal load
 # on either wall assumed for section resultant). Real +/- friction changes M.
 # At two clean cuts, only the paired relieved arms connect this particular
 # roller's side walls to the aft cage. In the Take 85 table LP every wall
 # force of this roller has the same x and y; distribution in z cannot
 # alter M_z. Even optimally chosen total radial wall friction cancels one
 # cut, NOT both. From moment equilibrium for both cuts, at least one has
 # |M_z| >= e*P*(d2-d1)/(d1+d2), independent of sign/traction allocation.
 xc=-4.22+.0015+.50;cuts=[-8.40,-5.20];d1=xc-cuts[1];d2=xc-cuts[0]
 Mo=M*(d2-d1)/(d2+d1);Fy=2*M/(d2+d1)
 Qa=2*quad(lambda u:abs(u-y)*max(0.,hi-max(2.90,(5.25-c*u)/s)),4.25,4.48,points=[y,(5.25-s*2.90)/c])[0]
 # Reconstruct the radial wall reaction from the exact reported roller
 # normals, not an invented independent lateral load: the tail tangent
 # has zero projection onto (X+Y)/sqrt(2). Thus (T_x+T_y)/sqrt(2)=N_tail.
 a3=radians(3);Sx=w['F']*(sin(a3)-MU*cos(a3));Sy=w['F']*(-cos(a3)-MU*sin(a3))
 tx=f-Sx;ty=sqrt(2)*w['normals']['tail0']-tx;wy=-Sy-ty
 assert abs(1.5*(tx-ty)/sqrt(2)+1.5*MU*w['F']+.5*wy)<1e-8
 # Roller-on-cheek opposite wall-on-roller. On the cage Fx=+f, Fy=-wy.
 ymoms=[-(xc-u)*wy-M for u in cuts]
 b=h.Book();h.local(b);cage=b['rail-free cage'][0];cutarea=[]
 for u in cuts:
  face=(cage ^ h.box((u-.04,u+.04),(4,5),(-3.5,3.5))).rotate([0,-90,0]).slice(u)
  assert len(face.to_polygons())==2 and abs(face.area()-2*a)<1e-8
  cutarea.append(face.area())
 return dict(actual_solid_section_area_mm2=cutarea,witness_contact_on_cheek_xy=[f,-wy],witness_Mz_cuts=ymoms,
    mitigation_trial=dict(radial_cg=5.45,radial_thickness=.90,t_width_each=.38,two_arm_area=2*.90*.38,
       axial_plus_bending_nom_MPa=[f/(2*.90*.38)+abs(-(xc-x)*wy-(yc-5.45)*f)/(2*.38*.90**2/6) for x in cuts],
       require='Rebuild at R5.45 and/or triangulate, rerun independent roller/ball/tail/sleeve and service sweeps; values for same one force, no Kt or live rating.'),
    necessary_peak_for_actual_85_witness_MPa=[abs(mm)/Qa for mm in ymoms],cuts=cuts,wall_x=xc,wall_radial_y=yc,section_minimax_required_M_Nmm=Mo,optimal_cancel_Fy=Fy,
    abs_first_moment_both_mm3=Qa,necessary_peak_abs_axial_stress_any_distribution_MPa=Mo/Qa,
    proof='For each unsupported cut, |int (y-yc)*sigma_x dA| <= max|sigma_x|*int |y-yc|dA. Two cuts bound even most favorable wall shear. Specific 85 table equilibrium, not proof every equilibrium attains it.',
    one_arm_area=a,both_area=2*a,radial_cg=y,tangential_cg=tt,I_about_radial_bend_axis_one=I,
    roller0_wall_normal=f,aggregate_pure_axial_mean_MPa=f/(2*a),
    centered_axial_force_only_moment_Nmm=M,extreme_sigma_MPa_axial_only=f/(2*a)+M*max(4.48-y,y-4.25)/(2*I),
    correction_abs_M_from_unmeasured_wall_traction_at_x_minus7=MU*f*(7-3.65),
    Euler_one_arm_pinned_3p3_N=pi*pi*200000*I/3.3**2,
    warning='Screen only: no composite section modulus without common crossbar, no wall traction split/slot edge distribution or end-fixity; full L-bracket bending and notch required.')
def main():
 # R3.20 inscribed head core present throughout, except any manufacturing relief or fastener.
 # Solid core-only elastic comparison (not a bound on local contact/fillet stress).
 R=3.20;side=31.5;advance=3.5;pilot=-.1;land=.70;xc=land+advance-pilot
 core=dict(r=R,axial_sigma=MU*side/(pi*R**2),bending_MPa=4*side*(xc+MU*5.1)/(pi*R**3),beam_shear_MPa=4*side/(3*pi*R**2),
    # At cylindrical sliding contact the effective axial length is not assured.
    # Screen actual pilot WEB and curved hoop only as pressure/cantilever strip.
    pilot_gross_diametral_pressure=side/(2*5.10*2.0),edge_patch_0p02_by_0p10=side/(.02*.10),
    hoop_section=.24*2.0,one_web_mean_shear_if_full_at_0p28by0p58=side/(.28*.58),
    head_contact_patch_and_pilot_ring_bending_unknown=True)
 # Screen slender isolated pushrod Euler and a lateral cantilever reaction.
 E=200000.;d=.90;I=pi*d**4/64;span=14.;stress=32*1.*span/2/(pi*d**3)
 return dict(label='exploratory',single_cylindrical_pilot_box=boxpilot(),cheek=section(),head=core,rods=dict(
   column_Pcr_N_at_14=pi*pi*E*I/span**2,column_Pcr_at_24p8_unbraced=pi*pi*E*I/24.8**2,
   lateral_1N_simply_supported_center_deflection=span**3/(48*E*I),max_bend_for_1N_center_MPa=32*(span/4)/(pi*d**3),
   rod_A_PV_and_flex='At minimum physical support overlap: rear rod end -25.53+8.10=-17.43 < -16.30; front rod end -.885 > -1.58. Presence is not stiffness; other original bush/spines must be relieved or independently bounded.'))
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
