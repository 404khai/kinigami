// Continuous straight pull to infinity on the actual closed triangle solid.
// Transverse coordinates x,y; +z pull. Moving back faces vs stationary front
// faces. Positive signed depth over positive projected area is a blocker.
#include <algorithm>
#include <array>
#include <cmath>
#include <vector>
using P=std::array<double,3>;
using T=std::array<P,3>;
double side(P a,P b,P c){return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);}
struct Box {
 double lo[3]={1e100,1e100,1e100},hi[3]={-1e100,-1e100,-1e100};
 void p(P a){for(int k=0;k<3;k++){lo[k]=std::min(lo[k],a[k]);hi[k]=std::max(hi[k],a[k]);}}
 bool possible(const Box& b)const{return hi[0]>b.lo[0]+1e-10&&b.hi[0]>lo[0]+1e-10&&hi[1]>b.lo[1]+1e-10&&b.hi[1]>lo[1]+1e-10&&b.hi[2]>lo[2]+1e-8;}
};
struct Node{Box box;int l=-1,r=-1,b,e;};
struct Tree {
 std::vector<T> f;std::vector<Node> nodes;
 int build(int b,int e){int i=nodes.size();nodes.emplace_back();nodes[i].b=b;nodes[i].e=e;
 for(int j=b;j<e;j++)for(auto v:f[j])nodes[i].box.p(v);
 if(e-b>8){auto h=nodes[i].box;int a=(h.hi[1]-h.lo[1]>h.hi[0]-h.lo[0]);int m=b+(e-b)/2;
 std::nth_element(f.begin()+b,f.begin()+m,f.begin()+e,[a](const T&u,const T&v){return u[0][a]+u[1][a]+u[2][a]<v[0][a]+v[1][a]+v[2][a];});
 int l=build(b,m),r=build(m,e);nodes[i].l=l;nodes[i].r=r;}return i;}
};
extern "C" void* tree(const double *p,int n,int sign){Tree*t=new Tree;
 for(int i=0;i<n;i++){T q;for(auto&v:q)for(auto&u:v)u=*p++;double a=side(q[0],q[1],q[2]);
 if(a*sign>1e-12){if(a<0)std::swap(q[1],q[2]);t->f.push_back(q);}}
 t->build(0,t->f.size());return t;}
extern "C" void release(Tree*t){delete t;}
double horizon=-1;
bool test(T a,T b){
 std::array<P,10> poly,tmp;int n=3;std::copy(a.begin(),a.end(),poly.begin());
 for(int j=0;j<3;j++){int m=0;
 for(int k=0;k<n;k++){P u=poly[k],v=poly[(k+1)%n];double s=side(b[j],b[(j+1)%3],u),t=side(b[j],b[(j+1)%3],v);
 if(s>=0)tmp[m++]=u;if((s<0&&t>0)||(s>0&&t<0)){double w=s/(s-t);P p;for(int h=0;h<3;h++)p[h]=u[h]+w*(v[h]-u[h]);tmp[m++]=p;}}
 n=m;if(n<3)return false;poly=tmp;}
 double ar=0;for(int k=1;k+1<n;k++)ar+=side(poly[0],poly[k],poly[k+1]);if(ar<1e-11)return false;
 double area=side(b[0],b[1],b[2]),low=1e100,high=-1e100;for(int k=0;k<n;k++){P p=poly[k];double z=b[0][2]+(side(b[2],b[0],p)*(b[1][2]-b[0][2])+side(b[0],b[1],p)*(b[2][2]-b[0][2]))/area;low=std::min(low,z-p[2]);high=std::max(high,z-p[2]);}return horizon<0?high>1e-7:high>=-1e-9 && low<horizon-1e-8;
}
bool traverse(Tree&a,Tree&b,int i,int j){auto&A=a.nodes[i];auto&B=b.nodes[j];if(horizon<0){if(!A.box.possible(B.box))return false;}else {
 for(int k=0;k<2;k++)if(A.box.hi[k]<=B.box.lo[k]+1e-10||B.box.hi[k]<=A.box.lo[k]+1e-10)return false;
 if(B.box.hi[2]<A.box.lo[2]-1e-9||B.box.lo[2]>=A.box.hi[2]+horizon-1e-8)return false;}
 if(A.l<0&&B.l<0){for(int k=A.b;k<A.e;k++)for(int h=B.b;h<B.e;h++)if(test(a.f[k],b.f[h]))return true;return false;}
 if(B.l<0||(A.l>=0&&A.e-A.b>B.e-B.b))return traverse(a,b,A.l,j)||traverse(a,b,A.r,j);
 return traverse(a,b,i,B.l)||traverse(a,b,i,B.r);}
extern "C" int blocks(Tree*a,Tree*b){return traverse(*a,*b,0,0);}

extern "C" int finite_hit(Tree*a,Tree*b,double L){horizon=L;int ans=traverse(*a,*b,0,0);horizon=-1;return ans;}
