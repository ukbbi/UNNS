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

#define NE 9
int main(int argc,char**argv){
  double alpha=atof(argv[1]); long long N=atoll(argv[2]); uint64_t seed=atoll(argv[3]);
  double eps[NE]={1e-2,3e-3,1e-3,3e-4,1e-4,3e-5,1e-5,3e-6,1e-6}; double Qs[]={10,20,40,80,160};
  double et[NE],eq[5];
  for(int i=0;i<NE;i++)et[i]=2*eps[i]/(1+2*eps[i]);
  for(int i=0;i<5;i++)eq[i]=2*(Qs[i]-1)/(2*Qs[i]-1);
  long long cs[NE]={0},cq[5]={0,0,0,0,0};
  #pragma omp parallel
  {
    rng r; uint64_t x=seed*1000003ULL+omp_get_thread_num()*7919ULL+1; for(int i=0;i<4;i++)r.s[i]=sm(&x);
    long long ls[NE]={0},lq[5]={0,0,0,0,0};
    long long n=N/omp_get_num_threads();
    for(long long it=0;it<n;it++){
      double P[4][3];
      for(int i=0;i<4;i++){double g1=gam(&r,alpha),g2=gam(&r,alpha),g3=gam(&r,alpha),s=g1+g2+g3; P[i][0]=g1/s;P[i][1]=g2/s;P[i][2]=g3/s;}
      double a[4];
      for(int i=0;i<4;i++){int j[3],k=0;for(int m=0;m<4;m++)if(m!=i)j[k++]=m;
        double (*A)[3]=NULL; double *p=P[j[0]],*q=P[j[1]],*w=P[j[2]];
        double d=p[0]*(q[1]*w[2]-q[2]*w[1])-p[1]*(q[0]*w[2]-q[2]*w[0])+p[2]*(q[0]*w[1]-q[1]*w[0]); (void)A;
        a[i]=(i&1)?-d:d;}
      double eta=2;
      for(int i=0;i<4;i++)for(int m=i+1;m<4;m++){ if((a[i]>0)!=(a[m]>0)){double p=fabs(a[i]),q=fabs(a[m]);double e=p<q?p/q:q/p; if(e<eta)eta=e;}}
      for(int i=0;i<NE;i++) if(eta<=et[i])ls[i]++;
      for(int i=0;i<5;i++) if(eta>=eq[i])lq[i]++;
    }
    #pragma omp critical
    {for(int i=0;i<NE;i++)cs[i]+=ls[i];for(int i=0;i<5;i++)cq[i]+=lq[i];}
  }
  long long tot=(N/omp_get_max_threads())*omp_get_max_threads();
  printf("alpha=%g N=%lld\n",alpha,tot);
  for(int i=0;i<NE;i++){double p=(double)cs[i]/tot; printf("eps=%.0e F=%.6e +-%.2e  F/eps=%.4f\n",eps[i],p,sqrt(p/tot),p/eps[i]);}
  for(int i=0;i<5;i++){double p=(double)cq[i]/tot; printf("Q=%g Q^2P=%.5f +-%.5f\n",Qs[i],Qs[i]*Qs[i]*p,Qs[i]*Qs[i]*sqrt(p/tot));}
  return 0;}
