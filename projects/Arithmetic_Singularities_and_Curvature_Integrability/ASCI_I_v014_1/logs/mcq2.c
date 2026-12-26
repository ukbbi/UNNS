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



#define NQ 12
static inline double feval(double alpha,double lk,double x,double y){ // density kappa*(x y (1-x-y))^(alpha-1) on triangle, in (p1,p3); 0 outside
  double z=1-x-y; if(x<=0||y<=0||z<=0) return 0.0; return exp(lk+(alpha-1)*(log(x)+log(y)+log(z)));}
int main(int argc,char**argv){
  double alpha=atof(argv[1]); long long N=atoll(argv[2]); uint64_t seed=atoll(argv[3]); int K=argc>4?atoi(argv[4]):4;
  double Qs[NQ]; for(int i=0;i<NQ;i++)Qs[i]=10*pow(2.0,i);   // 10 ... 20480
  double lk=lgamma(3*alpha)-3*lgamma(alpha);
  double S1[NQ]={0},S2[NQ]={0};
  int nth=omp_get_max_threads();
  #pragma omp parallel
  {
    rng r; uint64_t x=seed*1000003ULL+omp_get_thread_num()*7919ULL+1; for(int i=0;i<4;i++)r.s[i]=sm(&x);
    double s1[NQ]={0},s2[NQ]={0};
    long long n=N/nth;
    for(long long it=0;it<n;it++){
      double P[3][2];
      for(int i=0;i<3;i++){double g1=gam(&r,alpha),g2=gam(&r,alpha),g3=gam(&r,alpha),s=g1+g2+g3; P[i][0]=g1/s;P[i][1]=g3/s;}
      double ux=P[1][0]-P[0][0],uy=P[1][1]-P[0][1],vx=P[2][0]-P[0][0],vy=P[2][1]-P[0][1];
      double W=fabs(ux*vy-uy*vx);
      // cheap rejection: D0 must be near the triangle: need D0 inside enlarged triangle; windows are tiny (<=1/(Q-1)) so skip only if clearly outside by >0.12
      double d0x=P[1][0]+P[2][0]-P[0][0], d0y=P[1][1]+P[2][1]-P[0][1];
      double z0=1-d0x-d0y; double tol=0.12;
      double contrib[NQ]; for(int i=0;i<NQ;i++)contrib[i]=0;
      if(!(d0x<-tol||d0y<-tol||z0<-tol)){
        for(int i=0;i<NQ;i++){
          double Q=Qs[i]; double etaQ=2*(Q-1)/(2*Q-1); double c=1.03/(2*Q-2);
          double acc=0;
          for(int k=0;k<K;k++){
            // stratified-ish uniform in [-c,c]^2
            double s=(2*(u01(&r))-1)*c, t=(2*(u01(&r))-1)*c;
            double ca=1+s+t, cb=1+s, cc=1+t, cd=1;
            // opposite-sign pairs: (A,B),(A,C),(D,B),(D,C)
            double e=1e9; double pr[4][2]={{ca,cb},{ca,cc},{cd,cb},{cd,cc}};
            for(int m=0;m<4;m++){double p=pr[m][0],q=pr[m][1]; double rr=p<q?p/q:q/p; if(rr<e)e=rr;}
            if(e<etaQ) continue;
            double Dx=P[0][0]+(1+s)*ux+(1+t)*vx, Dy=P[0][1]+(1+s)*uy+(1+t)*vy;
            acc+=feval(alpha,lk,Dx,Dy);
          }
          contrib[i]=3.0*W*(2*c)*(2*c)*acc/K;
        }
      }
      for(int i=0;i<NQ;i++){double v=contrib[i]*Qs[i]*Qs[i]; s1[i]+=v; s2[i]+=v*v;}
    }
    #pragma omp critical
    {for(int i=0;i<NQ;i++){S1[i]+=s1[i];S2[i]+=s2[i];}}
  }
  long long tot=(N/nth)*nth;
  printf("alpha=%g N=%lld K=%d\n",alpha,tot,K);
  for(int i=0;i<NQ;i++){double m=S1[i]/tot,v=S2[i]/tot-m*m; printf("Q=%g Q2G=%.6f +-%.6f\n",Qs[i],m,sqrt(v/tot));}
  return 0;}
