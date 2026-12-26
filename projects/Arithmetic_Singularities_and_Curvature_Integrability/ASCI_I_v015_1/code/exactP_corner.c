// corner-restricted exact sum: alphabets of class c in triangle size B with all n3,n5 <= Rc at all 7 vertices
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc,char**argv){
  double alpha=atof(argv[1]); double B=atof(argv[2]); int Rc=atoi(argv[3]); int V[7][2];
  for(int j=0;j<7;j++){V[j][0]=atoi(argv[4+2*j]);V[j][1]=atoi(argv[5+2*j]);}
  int aut=atoi(argv[18]);
  int ex=abs(V[1][0]-V[0][0])+abs(V[2][0]-V[1][0]), ey=abs(V[1][1]-V[0][1])+abs(V[2][1]-V[1][1]);
  int det=(V[1][0]-V[0][0])*(V[2][1]-V[1][1])-(V[1][1]-V[0][1])*(V[2][0]-V[1][0]); if(det<0)det=-det;
  int Ra=(int)((long)Rc*(ex>ey?ex:ey)/det)+2;
  double lk=lgamma(3*alpha)+lgamma(B+1.0)-lgamma(B+3*alpha)-3*lgamma(alpha);
  int cap=(2*Ra+1)*(2*Ra+1); int *ra=malloc(cap*sizeof(int)),*rb=malloc(cap*sizeof(int)),*raw=malloc(cap*7*sizeof(int)); int n=0;
  for(int a=-Ra;a<=Ra;a++)for(int b=-Ra;b<=Ra;b++){ if(!a&&!b)continue; int mi=1<<30,ma=-(1<<30); int p[7];
    for(int j=0;j<7;j++){p[j]=a*V[j][0]+b*V[j][1]; if(p[j]<mi)mi=p[j]; if(p[j]>ma)ma=p[j];}
    if(ma-mi>Rc)continue; ra[n]=a;rb[n]=b; for(int j=0;j<7;j++)raw[7*n+j]=p[j]-mi; n++; }
  static double lphi[100000]; for(int k=0;k<100000;k++) lphi[k]=lgamma(k+alpha)-lgamma(k+1.0);
  double tot=0; long cnt=0;
  for(int i=0;i<n;i++)for(int k=0;k<n;k++){
    if((long)ra[i]*rb[k]-(long)rb[i]*ra[k]==0)continue;
    int *x=raw+7*i,*y=raw+7*k; int xm=0,ym=0; for(int j=0;j<7;j++){if(x[j]>xm)xm=x[j]; if(y[j]>ym)ym=y[j];}
    for(int t1=0;t1+xm<=Rc;t1++)for(int t2=0;t2+ym<=Rc;t2++){
      double s=0; for(int j=0;j<7;j++){int n3=x[j]+t1,n5=y[j]+t2; double n1=B-n3-n5; s+=lphi[n3]+lphi[n5]+(lgamma(n1+alpha)-lgamma(n1+1.0));}
      tot+=exp(s+7*lk); cnt++; }
  }
  printf("%.0f %d %ld %.15e\n",B,Rc,cnt/aut,5040.0*tot/aut);
  return 0;
}
