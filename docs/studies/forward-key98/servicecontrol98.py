"""Is simply pulling the pushrod with the receiver a viable service escape?"""
from assembly98 import *
def main():
 b=assembly();m=pose98(b,'LOCK',0,0,selector=0)
 base=json.load(open('servicepath94.json'));front={r['step'] for r in base['front_member_sweeps']}
 removed={n for n in m if n.startswith(('eject rod tie','front receiver screw','draw receiver tie bolt'))}
 key='pushrod 60';q=linear_sweep(m[key],36.);obs={n:z for n,z in m.items() if n not in front|removed|{key}}
 h=hits(q,obs);z=b['transfer rotary catch'][0];gr=m['transfer guide block'];sw=linear_sweep
 from servicepath94 import sweep
 kp=sweep(m['transfer keeper'],.45*ik.V)
 rows=[[e,overlap(sx(z,e),gr),overlap(sx(z,e),kp)] for e in [-.08,-.04,-.025,-.015,0,.012,.03,.06]]
 emit('servicecontrol98',dict(label='exploratory',alternative_pulling_rod_with_receiver=dict(swept_hits=h,note='Even a hypothetical detachable crosshead joint leaves shell/receiver-boss interference; the alternative was not installed.'),catch_axial_drift_samples_mm_guide_overlap_mm3_keeper_sweep_obstruction_mm3=rows,limit='Rigid diagnostic geometry only; do not infer permissible joint drift from samples.'))
if __name__=='__main__':main()
