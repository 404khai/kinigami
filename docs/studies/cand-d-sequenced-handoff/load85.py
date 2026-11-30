"""Take 83 finite contact equilibria, revised finite-curvature toe and 3° contact."""
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'base'))
import pull83 as p
p.toe=4.50
def main():
    cases={}
    for reset in (0.,.20):
        best={}
        for i in range(3):
            for k,v in p.inside(reset,3.,i).items():
                if k.startswith('cage45_') and k.split('_')[1] in p.boxes and (k not in best or v['F']>best[k]['F']):
                    best[k]=dict(v,roller=i)
        cases[str(reset)]=best
    print(json.dumps(dict(label='exploratory',center_lift=p.toe*(1-p.cos(p.rad(3))),cases=cases),indent=2,allow_nan=False))
if __name__=='__main__': main()
