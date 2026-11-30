from gear98 import *
from key98 import change
def fit(b):
 c=audit.C[2];geometry(b,23)
 n='eject F3-8M 0 seat';q=b[n][0]
 cut=cyl((X[0]-.08,X[1]+.08),.08*55+.16+.060,*c)
 change(b,n,q-cut);return q.volume()-b[n][0].volume()
