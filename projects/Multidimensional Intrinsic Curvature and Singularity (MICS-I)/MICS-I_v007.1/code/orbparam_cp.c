// Fast scan of fixed-ratio integer orbits through the (alpha,u,p,k) parametrization.
// a=alpha*u^2 (alpha squarefree), p<u, D=alpha p^2, k | alpha(u^2-p^2), (u+p) | p k,
// b = alpha p u + p k/(u+p), x=(a-D)/k, y=b x/D.  Reduced ratio a/b.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll; typedef unsigned __int128 U;
static int *spf;
static ll gcdl(ll a,ll b){while(b){ll t=a%b;a=b;b=t;}return a;}
typedef struct {ll b,x,y;} R;
static int cmpR(const void*p,const void*q){const R*a=p,*b=q; return a->b<b->b?-1:a->b>b->b;}
int main(int argc,char**argv){
  ll A=atoll(argv[1]); spf=calloc(A+2,sizeof(int));
  for(ll i=2;i<=A;i++) if(!spf[i]) for(ll j=i;j<=A;j+=i) if(!spf[j]) spf[j]=i;
  ll hist[16]={0}, nonempty=0, totalpairs=0; static R buf[1<<20];
  ll nextcp=1000;
  for(ll a=4;a<=A;a++){
    if(a>=nextcp){ printf("CP %lld %lld %lld\n",a,nonempty,hist[2]); fflush(stdout); nextcp=nextcp*13/10+1; }
    // squarefree split of a
    ll t=a,al=1,u=1; while(t>1){ll p=spf[t];int e=0;while(t%p==0){t/=p;e++;} if(e&1) al*=p; for(int i=0;i<e/2;i++) u*=p;}
    if(u==1) continue;
    int nb=0;
    for(ll p=1;p<u;p++){
      ll m=a-al*p*p, D=al*p*p, h=gcdl(u,p), kmin=(u+p)/h;
      if(m%kmin) continue;
      // factor m
      ll pf[24];int ef[24],np=0; {ll s=m; while(s>1){ll q=spf[s];int e=0;while(s%q==0){s/=q;e++;} pf[np]=q;ef[np]=e;np++;}}
      // enumerate divisors of m
      static ll ds[100000]; int nd=1; ds[0]=1;
      for(int i=0;i<np;i++){int cur=nd; ll pw=1; for(int j=1;j<=ef[i];j++){pw*=pf[i]; for(int s=0;s<cur;s++) ds[nd++]=ds[s]*pw;}}
      for(int di=0;di<nd;di++){
        ll k=ds[di]; if(k%kmin) continue;
        ll b=al*p*u + p*(k/(u+p)*1) ; // careful: p*k/(u+p)
        b=al*p*u + (p*k)/(u+p);
        if(b>=a||b<1) continue;
        if(gcdl(a,b)!=1) continue;
        ll x=m/k; if((b*x)%D) continue; ll y=b*x/D; if(y<=x) continue;
        if((U)b*(U)(y+1)*(y+1)*x != (U)a*(U)(x+1)*(x+1)*y) continue;
        if(nb<(1<<20)){buf[nb].b=b;buf[nb].x=x;buf[nb].y=y;nb++;}
      }
    }
    if(nb){ qsort(buf,nb,sizeof(R),cmpR);
      for(int i=0;i<nb;){int j=i; while(j<nb&&buf[j].b==buf[i].b) j++; int c=j-i; if(c>15)c=15; hist[c]++; nonempty++; totalpairs+=j-i;
        if(j-i>=2){printf("ORB %lld/%lld size %d:",a,buf[i].b,j-i); for(int s=i;s<j;s++) printf(" (%lld,%lld)",buf[s].x,buf[s].y); printf("\n");}
        i=j; } }
  }
  printf("A=%lld nonempty_ratios=%lld pairs=%lld\n",A,nonempty,totalpairs);
  for(int i=1;i<16;i++) if(hist[i]) printf("size %d : %lld\n",i,hist[i]);
}
