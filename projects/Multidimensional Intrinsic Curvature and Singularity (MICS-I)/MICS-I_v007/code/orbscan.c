// scan all reduced ratios a/b (a<=A, 1<=b<a) for integer orbits of r_y/r_x=a/b ; divisor method
#include <stdio.h>
#include <stdlib.h>
typedef long long ll; typedef __int128 LL;
static int *spf;
ll gcdl(ll a,ll b){while(b){ll t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  int A=atoi(argv[1]);
  spf=calloc(A+2,sizeof(int));
  for(int i=2;i<=A;i++) if(!spf[i]) for(int j=i;j<=A;j+=i) if(!spf[j]) spf[j]=i;
  ll hist[64]={0}; ll nratios=0;
  for(int a=2;a<=A;a++){
    int pa[16],ea[16],na=0; {int t=a; while(t>1){int p=spf[t],e=0; while(t%p==0){t/=p;e++;} pa[na]=p;ea[na]=e;na++;}}
    for(int b=1;b<a;b++){
      if(gcdl(a,b)!=1) continue;
      nratios++;
      int pp[24],ee[24],np=0;
      for(int i=0;i<na;i++){pp[np]=pa[i];ee[np]=ea[i];np++;}
      {int t=b; while(t>1){int p=spf[t],e=0; while(t%p==0){t/=p;e++;} pp[np]=p;ee[np]=e;np++;}}
      // divisors of ab
      static ll ds[200000]; int nd=1; ds[0]=1;
      for(int i=0;i<np;i++){int cur=nd; ll pw=1; for(int j=1;j<=ee[i];j++){pw*=pp[i]; for(int t=0;t<cur;t++) ds[nd++]=ds[t]*pw;}}
      ll ab=(ll)a*b, c=a-b; int cnt=0; ll X[64],Y[64];
      for(int di=0;di<nd;di++){
        ll e=ds[di], f=ab/e, m=f-e, k=m-c; if(k<1) continue;
        for(int sg=0;sg<2;sg++){
          ll num= sg==0 ? (ll)a*c+m*e : (ll)a*c-m*f;
          if(num<=0 || num%((ll)a*k)) continue;
          ll x=num/((ll)a*k); ll t=(ll)a*x+2*c+k; if(t%b) continue; ll y=t/b;
          if(x<1||y<=x) continue;
          if((LL)b*(y+1)*(y+1)*x != (LL)a*(x+1)*(x+1)*y) continue;
          int dup=0; for(int i=0;i<cnt;i++) if(X[i]==x&&Y[i]==y) dup=1;
          if(!dup){ if(cnt<64){X[cnt]=x;Y[cnt]=y;} cnt++; }
        }
      }
      if(cnt>63) cnt=63; hist[cnt]++;
      if(cnt>=2){ printf("ORB %d/%d size %d:",a,b,cnt); for(int i=0;i<cnt;i++) printf(" (%lld,%lld)",X[i],Y[i]); printf("\n"); }
    }
  }
  printf("ratios %lld\n",nratios);
  for(int i=0;i<64;i++) if(hist[i]) printf("size %d : %lld\n",i,hist[i]);
}
