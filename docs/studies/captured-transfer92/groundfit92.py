from survey92 import *
def main():
 b=book();m=pose(b,'LOCK',0,0);c=yz(3.64,0.)
 for a in [0,120]:
  for x in [-15.,-14.5,-10.,-9.95]:
   q=ring((x-.18,x+.18),.78,1.0,*yz(3.64,a));print(a,x,contacts({'guide':q},m))
 print('body',[(n,bb(b[n][0]).round(1).tolist()) for n in ['barrel','pilot','V plate','bush spine 180','eject crosshead','draw driver','rail-free cage','slotted sleeve and skirt']])
if __name__=='__main__':main()
