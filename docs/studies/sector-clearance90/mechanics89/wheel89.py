"""Supplemental Take 90 50T screw wheel vs requested frozen 48T screw wheel."""
from math import *
from scipy.optimize import brentq
import json
from split89 import bearing,guide,config,t,e
from front89 import boxpilot
def main():
 top=boxpilot()['F_upper']
 with config(straddle='split90',wheel=50):
  out=[bearing(f,50) for f in [35.,41.69203998,42.,42.692,top]]
  factors=max(out[2]['per_support_outer']['relay'])/42.
  trial=lambda h:guide(H=h,M=1,Q=.5+.9*h,kap=1.04,pre=.20)
  rows=[trial(h) for h in [0,.75,1,2]]
  for r in rows:r['relay_R_upper']=factors*r['equiv_F_for_train']
  return dict(label='exploratory',teeth=[18,27,51,18,24,50],ratio=51/18*50/18,axes=e.layout(True)[0].tolist(),rows=out,
    F_at_C0=38/factors,F_at_23p96=brentq(lambda f:t(f)-23.96,45,65),guide_rows=rows,
    max_H_for_relay_C0=brentq(lambda h:trial(h)['equiv_F_for_train']*factors-38.,0.,5),
    scope='50T trial, 0.16 module, relocated second idler; wider wheel needs its own all-stock sweep and assembly tolerance. No unchanged-geometry rating.')
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
