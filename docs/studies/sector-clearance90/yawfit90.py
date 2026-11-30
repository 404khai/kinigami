from survey90 import *
def main():
 b=book();tar=['cross roller front seat','cross roller CRBT205A','controller board incl LDO SWD','bus connector','yaw H-bridge','clamshell 0','clamshell 1','cell bulk','selector ring case','pcb cassette','pcb lid','stop cam follower guide 1','draw 0615/06-1','sleeve 0615/06-1','eject 0615/06-1','lower yaw motor rail','upper yaw motor rail','indexed journal hub','PCB reserve']
 for ang in range(-12,15):
  out={}
  for n,g,turn in [('yaw motor body','fixed',0),('yaw pinion','fixed',0)]+[(n,'yaw',a) for n in b if 'yaw 114T sector' in n for a in range(-15,16,5)]:
   q=b[n][0].translate(-PIV).rotate([0,0,ang+turn]).translate(PIV)
   for k in tar:
    if k not in b or 'yaw motor rail' in k:continue
    z=b[k][0]
    if cand(bb(q),bb(z)) and (v:=(q^z).volume())>1e-7:out[k]=max(out.get(k,0),v)
  print(ang,[(k,round(v,2)) for k,v in out.items()],flush=True)
if __name__=='__main__':main()
