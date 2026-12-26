// Monte Carlo for q_* of four iid points: model 0 = uniform in triangle, 1 = standard Gaussian
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
typedef struct{uint64_t s[4];}rng;
static inline uint64_t nxt(rng*r){uint64_t*s=r->s;uint64_t res=rotl(s[0]+s[3],23)+s[0],t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static inline double u01(rng*r){return (nxt(r)>>11)*(1.0/9007199254740992.0);}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
int main(int argc,char**argv){
  int model=atoi(argv[1]); long long N=atoll(argv[2]); uint64_t seed=atoll(argv[3]);
  double eps[]={0.004,0.002,0.001}; double Qs[]={10,20,40};
  double et[3],eq[3];
  for(int i=0;i<3;i++){et[i]=2*eps[i]/(1+2*eps[i]);eq[i]=2*(Qs[i]-1)/(2*Qs[i]-1);}
  long long cs[3]={0,0,0},cq[3]={0,0,0};
  #pragma omp parallel
  {
    rng r; uint64_t x=seed*1000003ULL+omp_get_thread_num()*7919ULL+1; for(int i=0;i<4;i++)r.s[i]=sm(&x);
    long long ls[3]={0,0,0},lq[3]={0,0,0};
    long long n=N/omp_get_num_threads();
    for(long long it=0;it<n;it++){
      double X[4],Y[4];
      for(int i=0;i<4;i++){
        if(model==0){double a=u01(&r),b=u01(&r); if(a+b>1){a=1-a;b=1-b;} X[i]=a;Y[i]=b;}
        else{double u1=u01(&r),u2=u01(&r); if(u1<1e-300)u1=1e-300; double R=sqrt(-2*log(u1)); X[i]=R*cos(6.283185307179586*u2);
             double u3=u01(&r),u4=u01(&r); if(u3<1e-300)u3=1e-300; double R2=sqrt(-2*log(u3)); Y[i]=R2*cos(6.283185307179586*u4);}
      }
      double a[4];
      for(int i=0;i<4;i++){int j[3],k=0;for(int m=0;m<4;m++)if(m!=i)j[k++]=m;
        double d=(X[j[1]]-X[j[0]])*(Y[j[2]]-Y[j[0]])-(Y[j[1]]-Y[j[0]])*(X[j[2]]-X[j[0]]);
        a[i]=(i&1)?-d:d;}
      double eta=2; 
      for(int i=0;i<4;i++)for(int m=i+1;m<4;m++){ if((a[i]>0)!=(a[m]>0)){double p=fabs(a[i]),q=fabs(a[m]);double e=p<q?p/q:q/p; if(e<eta)eta=e;}}
      for(int i=0;i<3;i++){ if(eta<=et[i])ls[i]++; if(eta>=eq[i])lq[i]++; }
    }
    #pragma omp critical
    {for(int i=0;i<3;i++){cs[i]+=ls[i];cq[i]+=lq[i];}}
  }
  long long tot=(N/omp_get_max_threads())*omp_get_max_threads();
  printf("model %d N=%lld\n",model,tot);
  for(int i=0;i<3;i++){double p=(double)cs[i]/tot; printf("eps=%.4f P/eps=%.5f +-%.5f\n",eps[i],p/eps[i],sqrt(p/tot)/eps[i]);}
  for(int i=0;i<3;i++){double p=(double)cq[i]/tot; printf("Q=%g Q^2P=%.5f +-%.5f\n",Qs[i],Qs[i]*Qs[i]*p,Qs[i]*Qs[i]*sqrt(p/tot));}
  return 0;}
