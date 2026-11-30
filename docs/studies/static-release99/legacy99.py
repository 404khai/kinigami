"""Replay the previous proportional 70 g joint witness separately, on the actual 98 stock."""
from common99 import *
use98()
from assembly98 import assembly
import joint94 as j
import numpy as np
def main():
    b=assembly();t=j.inner(b);f=j.F.copy()*MASS/70.;j.F=f
    lo,_=j.pressure(t,3,False);hi,_=j.pressure(t,3,True);al,_=j.outer()
    tracks=[]
    for w in json.loads((ROOT/'load99.json').read_text())['front_station_components']:
        j.F=np.array(w['front_master_F'])
        l,_=j.pressure(t,1,False);h,_=j.pressure(t,1,True);s,_=j.outer()
        tracks.append(dict(direction_deg=w['direction_deg'],F=j.F.tolist(),bronze_steel_best_pressure_MPa=[l['MPa'],h['MPa']],tenon_feasible_MPa=s['peak_uniform_patch_MPa']))
    emit('legacy99',mass_g=MASS,old_witness_uniform_multiplier=MASS/70,proportional_joint_force_N=f.tolist(),
         benchmark_bronze_steel_best_pressure_MPa=[lo['MPa'],hi['MPa']],benchmark_tenon_feasible_MPa=al['peak_uniform_patch_MPa'],
         fixed_cap_actual_mass_support_witnesses=tracks,
         note='Legacy 70 g front joint force times 137.7/70 on Take 98 stock, for direct comparison, not an attainable/full-box load bound (it scales capped quantities). The 8 fixed-cap rows use the actual-mass LP witnesses instead. No friction, preload, or compatibility in these interface pressure allocations.')
if __name__=='__main__':main()
