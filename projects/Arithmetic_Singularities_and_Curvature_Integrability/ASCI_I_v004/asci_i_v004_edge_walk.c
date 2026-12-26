/* ASCI-I v004 control: walks lattice edges from every normal-form start and solves the last three
   edges linearly; it does not use the lemma's recursion (only the bound a_i g_i < 2D).
   Build: gcc -O3 -o ew asci_i_v004_edge_walk.c ; Run: ./ew 1 60  and  ./ew 120 120 */
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static ll gc(ll a,ll b){a=llabs(a);b=llabs(b);while(b){ll t=a%b;a=b;b=t;}return a;}
#define DET(a,b) ((a)[0]*(b)[1]-(a)[1]*(b)[0])
int main(int argc,char**argv){
 int lo=atoi(argv[1]), hi=atoi(argv[2]); 
 for(ll D=lo;D<=hi;D++){ ll sol=0;
  for(ll g=1;g<=D;g++){ if(D%g)continue; for(ll r=0;r<D/g;r++){
    ll e[7][2]; e[0][0]=g;e[0][1]=0;e[1][0]=r;e[1][1]=D/g;
    ll g1=gc(r,D/g);
    for(ll u=1;u<2*D*g1;u++){ if((u*e[1][0])%g1||(u*e[1][1])%g1)continue;  /* a1=u/g1 */
      e[2][0]=u*e[1][0]/g1-e[0][0]; e[2][1]=u*e[1][1]/g1-e[0][1]; ll g2=gc(e[2][0],e[2][1]); if(!g2)continue;
      for(ll v=1;v<2*D;v++){ e[3][0]=v*(e[2][0]/g2)-e[1][0]; e[3][1]=v*(e[2][1]/g2)-e[1][1]; ll g3=gc(e[3][0],e[3][1]); if(!g3)continue;
        for(ll w=1;w<2*D;w++){ e[4][0]=w*(e[3][0]/g3)-e[2][0]; e[4][1]=w*(e[3][1]/g3)-e[2][1];
          ll S[2]={e[0][0]+e[1][0]+e[2][0]+e[3][0]+e[4][0], e[0][1]+e[1][1]+e[2][1]+e[3][1]+e[4][1]};
          /* det(e4,e5)=D and det(S,e5)=D */
          ll den=DET(e[4],S); if(!den)continue;
          /* e5 = (D*e4 - D*S)/det(S,e4) */
          ll nx=D*(e[4][0]-S[0]), ny=D*(e[4][1]-S[1]), dd=DET(S,e[4]);
          if(nx%dd||ny%dd)continue;
          e[5][0]=nx/dd; e[5][1]=ny/dd;
          if(DET(e[4],e[5])!=D){ e[5][0]=-e[5][0]; e[5][1]=-e[5][1]; if(DET(e[4],e[5])!=D)continue; }
          e[6][0]=-S[0]-e[5][0]; e[6][1]=-S[1]-e[5][1];
          int ok=1; for(int i=0;i<7;i++){ if(DET(e[i],e[(i+1)%7])!=D){ok=0;break;} if(DET(e[(i+6)%7],e[(i+1)%7])<=0){ok=0;break;} }
          if(ok) sol++;
        }}}
  }}
  printf("D=%lld solutions=%lld\n",D,sol); fflush(stdout);
 }
}
