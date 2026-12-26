// exact P_alpha^{(c)}(B)=7! sum over alphabets of class c in triangle of size B of prod_x w_alpha(x); alphabets = AV+t, det A != 0
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc,char**argv){
  // args: alpha B V0x V0y ... V6x V6y aut
  double alpha=atof(argv[1]); int B=atoi(argv[2]); int V[7][2]; for(int j=0;j<7;j++){V[j][0]=atoi(argv[3+2*j]);V[j][1]=atoi(argv[4+2*j]);}
  int aut=atoi(argv[17]);
  static double lphi[4000]; for(int n=0;n<4000;n++) lphi[n]=lgamma(n+alpha)-lgamma(n+1.0);
  double lk=lgamma(3*alpha)+lgamma(B+1.0)-lgamma(B+3*alpha)-3*lgamma(alpha);
  // rows with width<=B
  int R=0; int maxR=0; for(int j=1;j<3;j++){}
  int ex=abs(V[1][0]-V[0][0])+abs(V[2][0]-V[1][0]), ey=abs(V[1][1]-V[0][1])+abs(V[2][1]-V[1][1]);
  int det=(V[1][0]-V[0][0])*(V[2][1]-V[1][1])-(V[1][1]-V[0][1])*(V[2][0]-V[1][0]); if(det<0)det=-det;
  int Ra=(int)((long)B*(ex>ey?ex:ey)/det)+2;
  int cap=(2*Ra+1)*(2*Ra+1); int *ra=malloc(cap*sizeof(int)),*rb=malloc(cap*sizeof(int)); int *raw=malloc(cap*7*sizeof(int)); int *mn=malloc(cap*sizeof(int));
  int n=0;
  for(int a=-Ra;a<=Ra;a++)for(int b=-Ra;b<=Ra;b++){ if(!a&&!b)continue; int mi=1<<30,ma=-(1<<30); int p[7];
    for(int j=0;j<7;j++){p[j]=a*V[j][0]+b*V[j][1]; if(p[j]<mi)mi=p[j]; if(p[j]>ma)ma=p[j];}
    if(ma-mi>B)continue; ra[n]=a;rb[n]=b; for(int j=0;j<7;j++)raw[7*n+j]=p[j]-mi; mn[n]=mi; n++; }
  double tot=0; long cnt=0;
  for(int i=0;i<n;i++)for(int k=0;k<n;k++){
    if((long)ra[i]*rb[k]-(long)rb[i]*ra[k]==0)continue;
    int *x=raw+7*i,*y=raw+7*k; int smax=0; for(int j=0;j<7;j++){int s=x[j]+y[j]; if(s>smax)smax=s;}
    int lim=B-smax; if(lim<0)continue;
    for(int t1=0;t1<=lim;t1++)for(int t2=0;t1+t2<=lim;t2++){
      double s=0; for(int j=0;j<7;j++){int n3=x[j]+t1,n5=y[j]+t2,n1=B-n3-n5; s+=lphi[n1]+lphi[n3]+lphi[n5];}
      tot+=exp(s+7*lk); cnt++; }
  }
  double fact=5040.0;
  printf("%d %ld %.15e\n",B,cnt/aut,fact*tot/aut);
  return 0;
}
