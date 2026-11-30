from survey92 import *
def main():
 b=book();raw={n:q for n,(q,*_) in b.items() if b[n][1]!='guest'};ns=['rail-free cage','eject relay NSK692 front','eject relay NSK692 aft','eject relay NSK692 front seat','eject relay NSK692 aft seat','eject relay axle','eject train mount web 1','slotted sleeve and skirt']
 for n in ns:
  q=raw[n];print(n,contacts({n:q},raw),flush=True)
 for ph,t in [('LOCK',0),('DRAW',1),('UNLOCK',.5),('PARK',0),('EJECT',1)]:
  z=pose(b,ph,t,0,guest=True);print(ph,t,contacts({'rail-free cage':z['rail-free cage']},z),'sleeve gap',z['rail-free cage'].min_gap(z['slotted sleeve and skirt'],.55),flush=True)
if __name__=='__main__':main()
