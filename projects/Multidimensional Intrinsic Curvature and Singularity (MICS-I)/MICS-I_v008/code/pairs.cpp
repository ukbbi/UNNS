// MICS-I v008: enumeration of label pairs (x<y<=N) whose displacement vectors w(y)-w(x) have content divisible by a prime l.
// w(n)_p = 2 v_p(n+1) - v_p(n).  content divisible by l  <=>  w(x) == w(y) (mod l) coordinatewise.
// mode "all": l=2 (equal squarefree part) and odd l<=B;  mode "odd": odd l<=B only.  Output lines: "x y l".
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64; typedef uint32_t u32;
static inline u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
static vector<u32> spf;
// residue vector of w(n) mod l as sorted vector of (p,res)
static void resvec(u32 n,int l,vector<pair<u32,int>>&out){
  out.clear();
  u32 m=n; while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} int e=((l-a%l)%l); if(e) out.push_back({p,e});}
  m=n+1; while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} int e=(2*a)%l; if(e) out.push_back({p,e});}
  sort(out.begin(),out.end());
}
static inline u64 hashres(u32 n,int l,u64 salt){
  u64 h=0; u32 m=n; while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} int e=((l-a%l)%l); if(e) h+=mix(p^salt)*(u64)e;}
  m=n+1; while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} int e=(2*a)%l; if(e) h+=mix(p^salt)*(u64)e;}
  return h;
}
int main(int argc,char**argv){
  u32 N=atol(argv[1]); string mode=argv[2]; FILE*fo=fopen(argv[3],"w");
  spf.assign(N+2,0);
  for(u32 i=2;i<=N+1;i++) if(!spf[i]){ for(u64 j=i;j<=N+1;j+=i) if(!spf[j]) spf[j]=i; }
  int B=3*(31-__builtin_clz(N+1));
  vector<int> primes; for(int l=2;l<=B;l++){bool ok=true;for(int d=2;d*d<=l;d++) if(l%d==0){ok=false;break;} if(ok) primes.push_back(l);}
  fprintf(stderr,"N=%u B=%d primes up to B: %zu\n",N,B,primes.size());
  vector<pair<u64,u32>> v(N);
  vector<pair<u32,int>> ra,rb;
  for(int l:primes){
    if(l==2 && mode=="odd") continue;
    u64 cnt=0; u64 salt=mix(l*1000003ULL+7);
    if(l==2){
      // equal squarefree part
      for(u32 n=1;n<=N;n++){ u32 m=n; u64 sf=1; while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} if(a&1) sf*=p;} v[n-1]={sf,n}; }
    } else {
      for(u32 n=1;n<=N;n++) v[n-1]={hashres(n,l,salt),n};
    }
    sort(v.begin(),v.end());
    for(size_t i=0;i<v.size();){
      size_t j=i; while(j<v.size()&&v[j].first==v[i].first) j++;
      if(j-i>1){
        if(l==2){ for(size_t a=i;a<j;a++) for(size_t b=a+1;b<j;b++){ fprintf(fo,"%u %u 2\n",v[a].second,v[b].second); cnt++; } }
        else for(size_t a=i;a<j;a++) for(size_t b=a+1;b<j;b++){
          resvec(v[a].second,l,ra); resvec(v[b].second,l,rb);
          if(ra==rb){ fprintf(fo,"%u %u %d\n",v[a].second,v[b].second,l); cnt++; }
        }
      }
      i=j;
    }
    fprintf(stderr,"l=%d pairs=%llu\n",l,(unsigned long long)cnt);
  }
  fclose(fo);
}
