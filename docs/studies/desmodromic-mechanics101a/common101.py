"""All results exploratory. mm, N, N mm, MPa. x in the CAD points inward."""
from pathlib import Path
from math import *
from itertools import product
import json
import numpy as np
import take100 as t
ROOT=Path(__file__).resolve().parent
MASSES=(66.841,80.)
MU=.23
def box(m):
    w=m*.00980665
    # Reaction convention: negative along extraction = compression.
    return (-20.,w,25*w,40*w,46*w,50.8*w,hypot(50.8,46)*w)
def emit(name,**data):
    (ROOT/(name+'.json')).write_text(json.dumps(dict(label='exploratory',**data),indent=2,sort_keys=True,allow_nan=False)+'\n')
def drive(mu):
    la=atan(1/12);ph=atan(mu);tor=23.96*108*.90*tan(la)/tan(la+ph)
    k=tan(atan(1.90/(11.25*radians(30)))+ph)
    e=11*tan(atan(5.5/(11*radians(45)))+ph)
    return tor,k,e
