// MC for q_* of four iid Dirichlet(alpha,alpha,alpha) points (barycentric -> plane via first two coords)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
typedef struct{uint64_t s[4];}rng;
static inline uint64_t nxt(rng*r){uint64_t*s=r->s;uint64_t res=rotl(s[0]+s[3],23)+s[0],t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static inline double u01(rng*r){return ((nxt(r)>>11)+0.5)*(1.0/9007199254740992.0);}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static inline double gauss(rng*r){return sqrt(-2*log(u01(r)))*cos(6.283185307179586*u01(r));}
static double gam(rng*r,double a){ // Marsaglia-Tsang, a>=1 ; for a<1 boost
  if(a<1){double g=gam(r,a+1);return g*pow(u01(r),1.0/a);}
  double d=a-1.0/3,c=1/sqrt(9*d);
  for(;;){double x=gauss(r),v=1+c*x; if(v<=0)continue; v=v*v*v; double u=u01(r);
    if(log(u)<0.5*x*x+d-d*v+d*log(v))return d*v;}
}

int main(int argc,char**argv){
  double alpha=atof(argv[1]); long long N=atoll(argv[2]); uint64_t seed=atoll(argv[3]);
  double lc=lgamma(3*alpha)-3*lgamma(alpha);
  double sum=0,sum2=0; long long tot=0;
  #pragma omp parallel reduction(+:sum,sum2,tot)
  {
    rng r; uint64_t x=seed*1000003ULL+omp_get_thread_num()*7919ULL+1; for(int i=0;i<4;i++)r.s[i]=sm(&x);
    long long n=N/omp_get_num_threads();
    for(long long it=0;it<n;it++){
      double X[3],Y[3];
      for(int i=0;i<3;i++){double g1=gam(&r,alpha),g2=gam(&r,alpha),g3=gam(&r,alpha),s=g1+g2+g3; X[i]=g1/s;Y[i]=g2/s;}
      double det=fabs((X[1]-X[0])*(Y[2]-Y[0])-(Y[1]-Y[0])*(X[2]-X[0]));
      double tx=X[1]+X[2]-X[0], ty=Y[1]+Y[2]-Y[0], tz=1-tx-ty, v=0;
      if(tx>0&&ty>0&&tz>0) v=det*exp(lc+(alpha-1)*(log(tx)+log(ty)+log(tz)));
      sum+=v; sum2+=v*v; tot++;
    }
  }
  double m=sum/tot, var=sum2/tot-m*m;
  printf("alpha=%g N=%lld  C_inf=%.6f +- %.6f\n",alpha,tot,3*m,3*sqrt(var/tot));
  return 0;}
