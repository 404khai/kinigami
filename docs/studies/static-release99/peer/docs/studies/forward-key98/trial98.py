from assembly98 import *
def trial(b):
 p=ik.pivot[1:];rod=np.array(at(5.82,60));end=p+[-1.46,0];nose=p+[-.47,0]
 arm=blade((-17.38,-17.10),rod,end,.32)
 sh=box((-17.38,-15.97),(end[0]-.10,end[0]+.1),(p[1]-.095,p[1]+.095))
 tooth=box((-16.89,-15.97),(end[0]-.10,nose[0]+.1),(p[1]-.095,p[1]+.095))
 slot=box((-16.98,-15.85),(end[0]-.13,nose[0]+.12),(p[1]-.110,p[1]+.110))
 # Keep the original guide and pivot shoulders. Wheel is in front of the
 # original support; keyed contact band overlaps the actual catch's head.
 w=(cyl((-15.98,-15.942),.66,*p)^box((-16,-15.90),(p[0]-.70,p[0]+.12),(p[1]-.19,p[1]+.19)))-slot
 k=M((arm+sh+tooth).to_mesh64());return p,arm,sh,tooth,w,k
if __name__=='__main__':
 b=Book(book());p,arm,sh,tooth,w,k=trial(b);m=pose(b,'PARK',0,0,True);m1=pose(b,'LOCK',0,0,True,selector=117)
 for n,q in [('w',w),('arm',arm),('sh',sh),('tooth',tooth),('k',k)]:
  print(n,'dat',hits(q,m),'travel',hits(linear_sweep(q,8.1),m),flush=True)
 print('wheel sweep path at117',hits(ik.guardcap(w),m1),flush=True)
 for e in [0,.5,.9,.96,1,1.1]:
  print(e,'home stroke overlap',overlap(w,sx(k,e)),sx(k,e).min_gap(w,.50))
 for a in [0,-2,-6,-90]:print(a,'angle',overlap(ik.turn(w,a),k))
