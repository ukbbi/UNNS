// exact P3(B,alpha) = P(three iid Dirichlet-multinomial(B;alpha,alpha,alpha) compositions are collinear (incl coincident))
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int gcd(int a,int b){a=abs(a);b=abs(b);while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  double al=atof(argv[1]);
  for(int ai=2;ai<argc;ai++){
    int B=atoi(argv[ai]);
    int npts=0; int *X=malloc(sizeof(int)*(B+1)*(B+2)/2),*Y=malloc(sizeof(int)*(B+1)*(B+2)/2); double*w=malloc(sizeof(double)*(B+1)*(B+2)/2);
    double lg3=lgamma(3*al)-lgamma(3*al+B)+lgamma(B+1)-3*lgamma(al);
    double tw=0;
    for(int x=0;x<=B;x++)for(int y=0;y<=B-x;y++){int z=B-x-y;
      double lw=lg3-lgamma(x+1)-lgamma(y+1)-lgamma(z+1)+lgamma(al+x)+lgamma(al+y)+lgamma(al+z);
      X[npts]=x;Y[npts]=y;w[npts]=exp(lw);tw+=w[npts];npts++;}
    for(int i=0;i<npts;i++)w[i]/=tw;
    double sum=0; for(int i=0;i<npts;i++)sum+=w[i]*w[i]*w[i];
    int span=2*B*B+2*B+3; // line index range dy*x-dx*y in [-B*B..B*B]*...
    int off=2*B*B+B; int L=4*B*B+2*B+3;
    double*S1=calloc(L,sizeof(double)),*S3=calloc(L,sizeof(double));
    for(int dx=0;dx<=B;dx++)for(int dy=-B;dy<=B;dy++){
      if(dx==0&&dy<=0)continue; if(gcd(dx,dy)!=1)continue;
      // touched lines list
      for(int i=0;i<npts;i++){int id=dy*X[i]-dx*Y[i]+off; S1[id]+=w[i]; S3[id]+=w[i]*w[i]*w[i];}
      for(int i=0;i<npts;i++){int id=dy*X[i]-dx*Y[i]+off; if(S1[id]!=0||S3[id]!=0){double s=S1[id]; sum+=s*s*s-S3[id]; S1[id]=0;S3[id]=0;}}
    }
    printf("alpha=%g B=%d P3=%.8e P3*B^2=%.6f\n",al,B,sum,sum*B*(double)B);
    fflush(stdout);
    free(X);free(Y);free(w);free(S1);free(S3);
  }
}
