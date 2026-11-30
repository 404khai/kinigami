from survey90 import *
def main():
 b=book();exclude=lambda n:n.startswith(('nut scale pickup','scale ferrule seat'))
 for n in ['scale ferrule seat 0','scale ferrule seat 3','primary near pickup','pilot near pickup','primary far pickup','pilot far pickup']:
  q=b[n][0];print(n,sorted((round(q.min_gap(z,9.),2),k) for k,(z,g,*_) in b.items() if g=='fixed' and not exclude(k) and k!=n)[:12],flush=True)
if __name__=='__main__':main()
