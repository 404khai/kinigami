"""Bind 87 equilibrium and force-station assumptions to the installed 88 solids."""
from survey88 import *
from eject87 import run,layout
def main():
 b=book();E=[]
 for r,s,ed in product([2.,3.125],[-1,1],[False,True]):
  E.append(run(R=r,sg=s,new=True,edges=ed,aftdelta=-.20))
 axes=layout(True)[0]
 ns=['eject train root 1','eject train root 2','eject train root 0','eject thrust mesh root 2','eject thrust mesh root 0'];dat=[]
 for n,ax in zip(ns,axes):
  v=bb(b[n][0]);actual=(v[1:3]+v[4:])/2
  assert np.linalg.norm(actual-ax)<1e-8
  dat.append(dict(part=n,axis_yz_mm=actual.tolist(),face_x=[v[0],v[3]]))
 xchecks={'eject pinion L415 0':[-38.81,-37.61],'eject pinion L415 1':[-37.16,-35.96],'eject idle L415 0':[-34.41,-33.21],'eject front idle L415':[-30.69,-29.49],'eject aft radial bush':[-36.95,-36.69],'eject nose bronze bush':[-27.56,-26.33]}
 for n,e in xchecks.items():assert np.allclose(bb(b[n][0])[[0,3]],e,atol=1e-10,rtol=0)
 assert all(abs(bb(b[n][0])[3]-x)<1e-8 for n,x in zip(ns,[-34.58]*3+[-31.35]*2))
 j=json.load(open('selector87.json'))
 dump('drives88.json',dict(label='exploratory',drive_comparison_Nmm=23.96,eject_axis_checks=dat,eject_supports=xchecks,eject_ratio=(51/18)*(48/18),eject_35N=E,selector_gearhead_Nmm={p:v['pessimistic_all_power_two_mesh_Nmm'] for p,v in j['frozen_adverse'].items()},selector_ratio=j['ideal_ratio'],selector_tip_R=3.850,selector_case_upper_R=5.08,selector_low_plane_ID_R=4.935,selector_guaranteed_min_pad_couple_mm=[4.06,1.90],selector_contact_depth_offset_mm=1.145-.90,conditional_only='Four external eject meshes at .84 each; M3×.35, dry screw, full-face load stations and two end bearing bands, two motor senses. Selector has unequal-planet, adverse pressure planes, dry guide/cam, high dormant load. Neither effective rolling mu .023 nor available gearhead efficiency, loaded guide/dwell state, tooth section, pin life or friction limits measured. 35 N is a comparison and not separation proof. Take87 conditional pilot/table-guide equilibrium at 3.5 mm withdrawal needs >=41.692 N with floating nut; >=35.122 N even allowing 8 N lateral reaction.'))
if __name__=='__main__':main()
