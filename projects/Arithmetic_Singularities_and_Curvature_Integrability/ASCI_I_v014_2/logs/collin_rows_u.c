// exact P3(B,alpha) = P(three iid Dirichlet-multinomial(B;alpha,alpha,alpha) compositions are collinear (incl coincident))
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int gcd(int a,int b){a=abs(a);b=abs(b);while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  double a1=atof(argv[1]),a2=atof(argv[2]),a3=atof(argv[3]); double S0=a1+a2+a3; double al=a1<a2?(a1<a3?a1:a3):(a2<a3?a2:a3);
  for(int ai=4;ai<argc;ai++){
    int B=atoi(argv[ai]);
    int npts=0; int *X=malloc(sizeof(int)*(B+1)*(B+2)/2),*Y=malloc(sizeof(int)*(B+1)*(B+2)/2); double*w=malloc(sizeof(double)*(B+1)*(B+2)/2);
    double lg3=lgamma(S0)-lgamma(S0+B)+lgamma(B+1)-lgamma(a1)-lgamma(a2)-lgamma(a3);
    double tw=0;
    for(int x=0;x<=B;x++)for(int y=0;y<=B-x;y++){int z=B-x-y;
      double lw=lg3-lgamma(x+1)-lgamma(y+1)-lgamma(z+1)+lgamma(a1+x)+lgamma(a2+y)+lgamma(a3+z);
      X[npts]=x;Y[npts]=y;w[npts]=exp(lw);tw+=w[npts];npts++;}
    for(int i=0;i<npts;i++)w[i]/=tw;
    double sum=0; for(int i=0;i<npts;i++)sum+=w[i]*w[i]*w[i];
    double d3=sum, rows=0; { double*mg=calloc(3*(B+1),sizeof(double)); for(int i=0;i<npts;i++){mg[X[i]]+=w[i]; mg[B+1+Y[i]]+=w[i]; mg[2*(B+1)+B-X[i]-Y[i]]+=w[i];}
      for(int j=0;j<3*(B+1);j++)rows+=mg[j]*mg[j]*mg[j]; rows-=2*d3; free(mg);} /* all-equal triples counted once */
    int span=2*B*B+2*B+3; // line index range dy*x-dx*y in [-B*B..B*B]*...
    int off=2*B*B+B; int L=4*B*B+2*B+3;
    double*S1=calloc(L,sizeof(double)),*S3=calloc(L,sizeof(double));
    for(int dx=0;dx<=B;dx++)for(int dy=-B;dy<=B;dy++){
      if(dx==0&&dy<=0)continue; if(gcd(dx,dy)!=1)continue;
      // touched lines list
      for(int i=0;i<npts;i++){int id=dy*X[i]-dx*Y[i]+off; S1[id]+=w[i]; S3[id]+=w[i]*w[i]*w[i];}
      for(int i=0;i<npts;i++){int id=dy*X[i]-dx*Y[i]+off; if(S1[id]!=0||S3[id]!=0){double s=S1[id]; sum+=s*s*s-S3[id]; S1[id]=0;S3[id]=0;}}
    }
    printf("alphamin=%g B=%d P3=%.10e rows=%.10e nonrow=%.10e nonrow*B^2/lnB=%.5f nonrow*B^2=%.5f rows*B^{3a}=%.5f P3*B^{3a}=%.5f\n",al,B,sum,rows,sum-rows,(sum-rows)*B*(double)B/log((double)B),(sum-rows)*B*(double)B,rows*pow(B,3*al),sum*pow(B,3*al));
    fflush(stdout);
    free(X);free(Y);free(w);free(S1);free(S3);
  }
}
