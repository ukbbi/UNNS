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
  double sum=0,sum2=0; long long tot=0;
  #pragma omp parallel reduction(+:sum,sum2,tot)
  {
    rng r; uint64_t x=seed*1000003ULL+omp_get_thread_num()*7919ULL+1; for(int i=0;i<4;i++)r.s[i]=sm(&x);
    long long n=N/omp_get_num_threads();
    for(long long it=0;it<n;it++){
      double X[3],Y[3];
      for(int i=0;i<3;i++){
        if(model==0){double a=u01(&r),b=u01(&r); if(a+b>1){a=1-a;b=1-b;} X[i]=a;Y[i]=b;}
        else{double u1=u01(&r),u2=u01(&r); if(u1<1e-300)u1=1e-300; double R=sqrt(-2*log(u1)); X[i]=R*cos(6.283185307179586*u2); Y[i]=R*sin(6.283185307179586*u2);}
      }
      double det=fabs((X[1]-X[0])*(Y[2]-Y[0])-(Y[1]-Y[0])*(X[2]-X[0]));
      double tx=X[1]+X[2]-X[0], ty=Y[1]+Y[2]-Y[0], v;
      if(model==0) v=(tx>=0&&ty>=0&&tx+ty<=1)?det:0.0;
      else v=det*exp(-0.5*(tx*tx+ty*ty))/6.283185307179586;
      sum+=v; sum2+=v*v; tot++;
    }
  }
  double m=sum/tot, var=sum2/tot-m*m; double c=(model==0)?6.0:3.0;
  printf("model %d N=%lld  C_inf=%.6f +- %.6f\n",model,tot,c*m,c*sqrt(var/tot));
  return 0;}
