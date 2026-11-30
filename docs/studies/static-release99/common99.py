from pathlib import Path
import json,sys
from math import hypot
ROOT=Path(__file__).resolve().parent
PEER=ROOT/'peer/docs/studies'
SOURCE=ROOT/'base'
MASS=137.7
W=MASS*.001*9.80665
def boxes():
    return {'service':(-4*W,4*W,W,W,46*W,50.8*W,52.2),
            'table':(-20,W,25*W,40*W,46*W,50.8*W,hypot(50.8,46)*W),
            'fault':(-4*W,4*W,4*W,4*W,46*W,50.8*W,52.2)}
def emit(name,**data):
    (ROOT/(name+'.json')).write_text(json.dumps(dict(label='exploratory',**data),indent=2,sort_keys=True,allow_nan=False)+'\n')
def use98():
    sys.path.insert(0,str(PEER/'forward-key98'))
