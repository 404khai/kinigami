#include <cstdio>
#include <cmath>
#include <vector>
#include <queue>
#include <algorithm>
int main(int argc,char**argv){int nx,ny,nz,ns,ng;float h,thr;FILE*f=fopen(argv[1],"rb");fread(&nx,4,1,f);fread(&ny,4,1,f);fread(&nz,4,1,f);fread(&ns,4,1,f);fread(&ng,4,1,f);fread(&h,4,1,f);fread(&thr,4,1,f);int N=nx*ny*nz;std::vector<float>a(N),D(N,1e20);std::vector<int>s(ns),g(ng),prev(N,-1);fread(a.data(),4,N,f);fread(s.data(),4,ns,f);fread(g.data(),4,ng,f);std::priority_queue<std::pair<float,int>>q;for(int i:s)if(a[i]>thr){q.push({0,i});D[i]=0;}while(!q.empty()){auto [dd,i]=q.top();q.pop();float d=-dd;if(d>D[i])continue;if(std::find(g.begin(),g.end(),i)!=g.end()){while(i>=0){printf("%d ",i);i=prev[i];}return 0;}int x=i/(nz*ny),y=i/nz%ny,z=i%nz;for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++)for(int dz=-1;dz<=1;dz++){if(x+dx<1||y+dy<1||z+dz<1||x+dx>=nx-1||y+dy>=ny-1||z+dz>=nz-1)continue;int j=i+(dx*ny+dy)*nz+dz;if(a[j]<thr)continue;float e=d+sqrtf(dx*dx+dy*dy+dz*dz)*(1+.16f/std::max(.06f,a[j]-.23f));if(e<D[j]){D[j]=e;prev[j]=i;q.push({-e,j});}}}}
