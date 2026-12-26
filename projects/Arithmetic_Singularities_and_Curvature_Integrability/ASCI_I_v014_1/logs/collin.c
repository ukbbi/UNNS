// exact number of ordered triples (p,q,r) in T_B^3 (T_B={x,y>=0,x+y<=B} lattice points) that are collinear (incl. coincident)
#include <stdio.h>
#include <stdlib.h>
typedef long long ll; typedef __int128 i128;
static int gcd(int a,int b){a=abs(a);b=abs(b);while(b){int t=a%b;a=b;b=t;}return a;}
static inline int mx(int a,int b){return a>b?a:b;}
static ll cnt(int B,int u1,int u2,int v1,int v2){
  int L=B-mx(0,mx(u1+u2,v1+v2))-mx(0,mx(-u1,-v1))-mx(0,mx(-u2,-v2));
  if(L<0)return 0; return (ll)(L+1)*(L+2)/2;}
int main(int argc,char**argv){
  for(int ai=1;ai<argc;ai++){
    int B=atoi(argv[ai]);
    i128 tot=0;
    // (u,v)=(0,0)
    tot+=cnt(B,0,0,0,0);
    // u=0, v!=0 ; v=0,u!=0 ; and both nonzero parallel
    for(int dx=0;dx<=B;dx++)for(int dy=-B;dy<=B;dy++){
      if(dx==0&&dy<=0)continue; if(gcd(dx,dy)!=1)continue;
      int r=mx(abs(dx),abs(dy)); int am=B/r;
      for(int a=-am;a<=am;a++)for(int b=-am;b<=am;b++){
        if(a==0&&b==0)continue;
        // d normalized to half-plane: (u,v)=(a d,b d); if both nonzero each parallel pair counted once; if a==0 or b==0 the pair with other nonzero counted for d and -d -> normalize
        if(a==0||b==0){ if(a==0&&b<0)continue; if(b==0&&a<0)continue; /* count v=b d with b>0 over d in half-plane gives only half; add symmetric below */ }
        tot+=cnt(B,a*dx,a*dy,b*dx,b*dy);
        if(a==0||b==0) tot+=cnt(B,-a*dx,-a*dy,-b*dx,-b*dy); // the (-d) copy
      }
    }
    double T=(B+1.0)*(B+2.0)/2; double P=(double)tot/(T*T*T);
    printf("B=%d Ncol=%.0f P3=%.6e P3*B^2=%.6f P3*B^2/lnB=%.6f\n",B,(double)tot,P,P*B*B,P*B*B/__builtin_log(B));
  }
}
