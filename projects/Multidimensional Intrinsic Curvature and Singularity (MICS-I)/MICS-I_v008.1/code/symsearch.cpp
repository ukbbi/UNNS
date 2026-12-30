// MICS-I v008: centrally symmetric hexagons.  All three diagonals have even content (diagonal = 2 x parallel edge),
// i.e. their end labels have equal squarefree part.  Pairs (x<y<=N) with equal squarefree part are grouped by the
// additive hash H(x)+H(y), H(n)=sum_p mix(p) w_p(n) (mod 2^64); equal vector sum => equal hash.  Output groups of >=3 pairs.
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64; typedef uint32_t u32;
static inline u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
int main(int argc,char**argv){
  u32 N=strtoul(argv[1],0,10); FILE*fo=fopen(argv[2],"w");
  vector<u32> spf(N+2,0);
  for(u32 i=2;i<=N+1;i++) if(!spf[i]){ spf[i]=i; if((u64)i*i<=N+1) for(u64 j=(u64)i*i;j<=N+1;j+=i) if(!spf[j]) spf[j]=i; }
  vector<u64> H(N+1,0); vector<u64> sf(N+1,1);
  for(u32 n=1;n<=N;n++){
    u64 h=0,s=1; u32 m=n;
    while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} h-=mix(p)*(u64)a; if(a&1) s*=p;}
    m=n+1; while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} h+=mix(p)*(u64)(2*a);}
    H[n]=h; sf[n]=s;
  }
  // group labels by squarefree part
  vector<u32> idx(N); iota(idx.begin(),idx.end(),1u);
  sort(idx.begin(),idx.end(),[&](u32 a,u32 b){return sf[a]<sf[b]||(sf[a]==sf[b]&&a<b);});
  struct E{u64 h;u32 x,y;}; vector<E> v;
  for(size_t i=0;i<idx.size();){
    size_t j=i; while(j<idx.size()&&sf[idx[j]]==sf[idx[i]]) j++;
    for(size_t a=i;a<j;a++) for(size_t b=a+1;b<j;b++) v.push_back({H[idx[a]]+H[idx[b]],idx[a],idx[b]});
    i=j;
  }
  fprintf(stderr,"even-content pairs: %zu\n",v.size());
  sort(v.begin(),v.end(),[](const E&a,const E&b){return a.h<b.h;});
  size_t groups2=0,groups3=0;
  for(size_t i=0;i<v.size();){
    size_t j=i; while(j<v.size()&&v[j].h==v[i].h) j++;
    if(j-i>=2) groups2++;
    if(j-i>=3){ groups3++; for(size_t a=i;a<j;a++) fprintf(fo,"%llu %u %u\n",(unsigned long long)v[a].h,v[a].x,v[a].y); }
    i=j;
  }
  fprintf(stderr,"hash classes with >=2 pairs: %zu, with >=3 pairs: %zu\n",groups2,groups3);
  fclose(fo);
}
