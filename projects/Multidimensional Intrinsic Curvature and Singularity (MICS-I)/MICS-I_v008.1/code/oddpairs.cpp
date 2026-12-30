// MICS-I v008: all pairs x<y<=N with r_y/r_x an l-th power in Q (l odd prime), i.e. w(x)==w(y) mod l.
// usage: oddpairs N out.txt l1 l2 ...   (packs 35 high hash bits + 29 bits of n; verifies exactly)
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64; typedef uint32_t u32;
static inline u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
static vector<u32> spf;
static void wres(u32 n,int l,vector<pair<u32,int>>&out){
  out.clear(); u32 m=n;
  while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} int e=(l-a%l)%l; if(e) out.push_back({p,e});}
  m=n+1;
  while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} int e=(2*a)%l; if(e) out.push_back({p,e});}
  sort(out.begin(),out.end());
}
static u64 hres(u32 n,int l,u64 salt){
  u64 h=0; u32 m=n;
  while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} int e=(l-a%l)%l; if(e) h+=mix(p^salt)*(u64)e;}
  m=n+1;
  while(m>1){u32 p=spf[m];int a=0;while(m%p==0){m/=p;a++;} int e=(2*a)%l; if(e) h+=mix(p^salt)*(u64)e;}
  return h;
}
int main(int argc,char**argv){
  u32 N=strtoul(argv[1],0,10); FILE*fo=fopen(argv[2],"w");
  if(N>=(1u<<29)){fprintf(stderr,"N must be below 2^29 (labels are packed into 29 bits)\n");return 2;}
  spf.assign((size_t)N+2,0);
  for(u32 i=2;i<=N+1;i++) if(!spf[i]){ spf[i]=i; if((u64)i*i<=N+1) for(u64 j=(u64)i*i;j<=N+1;j+=i) if(!spf[j]) spf[j]=i; }
  fprintf(stderr,"sieve done\n");
  vector<u64> v(N);
  vector<pair<u32,int>> ra,rb;
  for(int ai=3;ai<argc;ai++){
    int l=atoi(argv[ai]); u64 salt=mix(l*1000003ULL+7); u64 cnt=0,fp=0;
    #pragma omp parallel for schedule(static)
    for(u32 n=1;n<=N;n++){ u64 h=hres(n,l,salt); v[n-1]=((h>>29)<<29)|(u64)n; }
    sort(v.begin(),v.end());
    for(size_t i=0;i<v.size();){
      size_t j=i; u64 top=v[i]>>29; while(j<v.size()&&(v[j]>>29)==top) j++;
      for(size_t a=i;a<j;a++) for(size_t b=a+1;b<j;b++){
        u32 x=v[a]&((1u<<29)-1), y=v[b]&((1u<<29)-1); if(x>y) swap(x,y);
        wres(x,l,ra); wres(y,l,rb);
        if(ra==rb){ fprintf(fo,"%u %u %d\n",x,y,l); cnt++; } else fp++;
      }
      i=j;
    }
    fprintf(stderr,"l=%d pairs=%llu falsepos=%llu\n",l,(unsigned long long)cnt,(unsigned long long)fp); fflush(fo);
  }
  fclose(fo);
}
