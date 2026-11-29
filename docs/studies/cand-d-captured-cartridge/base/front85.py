"""Specified front-end changes to the frozen 84 local geometry. No body/dog CAD."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent/'base'))
import head84 as h
import head82 as old
from head84 import PH, Book, G0,G1, np, sin, cos, pi
U=-3.93;T=4.50;H=.90;A=pi/4
L=(G1-G0-(T+H)*(1-cos(A)))/sin(A)
K=[U,U+T*sin(A),U+T*sin(A)+L*cos(A),U+(T+H)*sin(A)+L*cos(A)]
def at(u):
    if u<=K[0]:return G0,0.
    if u<K[1]:
        a=np.arcsin((u-U)/T);return G0+T*(1-cos(a)),a
    if u<K[2]:return G0+T*(1-cos(A))+(u-K[1]),A
    if u<K[3]:
        a=np.arcsin((K[3]-u)/H);return G1-H*(1-cos(a)),a
    return G1,0.
def law(off=0.):
    xx=np.r_[[-32.],U+T*np.sin(np.linspace(0,A,129)),K[3]-H*np.sin(np.linspace(A,0,129)),[4.]]
    return np.array([(u-off*sin(a),y+off*cos(a)) for u in xx for y,a in [at(u)]])
def book():
    h.law=law
    b=Book();h.local(b)
    p,g,mat,typ=b['guest tri-flat pin']
    for a in PH:
        for side in (-40,40):
            v=np.radians(a+side)
            p=p.trim_by_plane((0.,-cos(v),-sin(v)),-4.30)
    b['guest tri-flat pin']=p,g,mat,typ
    return b
