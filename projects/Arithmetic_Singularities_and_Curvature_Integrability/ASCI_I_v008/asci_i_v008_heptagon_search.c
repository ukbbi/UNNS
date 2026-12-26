/* ASCI-I v008 (code unchanged since v007; derived from v005/v006): complete exact search for lattice heptagons with all e_i ^ e_{i+1} = D.
   Same search as in versions 004-006 (guards on the narrowing casts), plus optional mode 'all': for argv[3]=2 print every primitive solution as its seven coefficients a_i = e_{i-1}^e_{i+1}/D (cyclic marking and orientation not normalised; classify in the verifier).
   Build: gcc -O3 -o hs asci_i_v008_heptagon_search.c -lm
   Safety build (traps any signed 64-bit overflow): gcc -O2 -ftrapv -o hs asci_i_v008_heptagon_search.c -lm
   Run:   ./hs 1201 1785   (prints 'PRIM D ...' when the smallest area constant of some heptagon is D)
   Validation history: 1..400 and 1770..1785 with -ftrapv (v005); 1201..1785 with -O3 -march=native, exit codes logged (v005.1); ten divisor values 1848..10101 with -O2 -ftrapv (v006, t39_log.txt). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <limits.h>
typedef long long ll; typedef __int128 L;
static ll gcdl(ll a,ll b){a=llabs(a);b=llabs(b);while(b){ll t=a%b;a=b;b=t;}return a;}
static L gcdL(L a,L b){if(a<0)a=-a;if(b<0)b=-b;while(b){L t=a%b;a=b;b=t;}return a;}
static int issq(L n,ll*r){ if(n<0)return 0; if(n>((L)1<<120)){fprintf(stderr,"sqrt overflow\n");abort();} ll x=(ll)sqrtl((long double)n); while((L)x*x>n)x--; while((L)(x+1)*(x+1)<=n)x++; *r=x; return (L)x*x==n;}
int main(int argc,char**argv){
 int lo=atoi(argv[1]), hi=atoi(argv[2]), mode=argc>3?atoi(argv[3]):0, stop=(mode==1);
 for(int D=lo;D<=hi;D++){
  ll found=0, prim=0; ll ex[7][2]; int have=0;
  for(ll g=1;g<=D;g++){ if(D%g)continue; for(ll h=1;h<=D/g;h++){ if((D/g)%h)continue;
   for(ll u=1;u<2*D;u++) for(ll v=1;v<2*D;v++){
    ll Dn=u*(v+h)*g*h, A=v*(u+g)*(u*v-g*h), B=Dn-A-u*h*v*(u+g);
    ll Sn[2],Sd[2]; int nr=0;
    if(A==0){ if(B){Sn[nr]=Dn;Sd[nr]=B;nr++;} }
    else { L disc=(L)B*B+(L)4*A*Dn; ll r; if(!issq(disc,&r))continue; Sn[0]=-B+r;Sd[0]=2*A;Sn[1]=-B-r;Sd[1]=2*A; nr=r?2:1; }
    for(int k=0;k<nr;k++){
     ll sn=Sn[k], sd=Sd[k]; if(sd<0){sn=-sn;sd=-sd;} ll c=gcdl(sn,sd); sn/=c; sd/=c;
     if(sn<=sd) continue; if((D/h)%sd) continue;
     L tn=(L)v*(u+g)*sn, td=(L)u*(v+h)*sd, c2=gcdL(tn,td); tn/=c2; td/=c2;
     if(tn<=td) continue; if(td>D || (D/g)%(ll)td) continue;
     if(tn>(L)LLONG_MAX/4||td>(L)LLONG_MAX/4){fprintf(stderr,"cast overflow\n");abort();}
     ll Tn=(ll)tn, Td=(ll)td;
     /* all coordinates have denominator dividing N */
     ll N=sd; N=N/gcdl(N,Td)*Td; N=N/gcdl(N,g)*g; N=N/gcdl(N,h)*h;
     ll S=sn*(N/sd), T=Tn*(N/Td), P=u*(N/g), Q=v*(N/h);
     /* values scaled by N */
     ll e[7][2];
     e[0][0]=N; e[0][1]=0; e[1][0]=0; e[1][1]=N; e[2][0]=-N; e[2][1]=Q; e[6][0]=P; e[6][1]=-N;
     ll s=S-N, t=T-N;
     if((s*v)%h || (t*u)%g) { /* refine denominator */ 
       ll M=g*h; N*=M; S*=M; T*=M; P*=M; Q*=M; s*=M; t*=M;
       for(int i=0;i<7;i++){ if(i>=3&&i<=5)continue; e[i][0]*=M; e[i][1]*=M; } }
     e[3][0]=-s; e[3][1]=s*v/h-N; e[5][0]=t*u/g-N; e[5][1]=-t;
     e[4][0]=0;e[4][1]=0; for(int i=0;i<7;i++) if(i!=4){e[4][0]-=e[i][0]; e[4][1]-=e[i][1];}
     int ok=1; L NN=(L)N*N, G=0;
     for(int i=0;i<7;i++){ int j=(i+1)%7, m=(i+6)%7;
       if((L)e[i][0]*e[j][1]-(L)e[i][1]*e[j][0]!=NN) ok=0;
       if((L)e[m][0]*e[j][1]-(L)e[m][1]*e[j][0]<=0) ok=0; }
     if(!ok) continue;
     for(int i=0;i<7;i++)for(int j=i+1;j<7;j++) G=gcdL(G,(L)e[i][0]*e[j][1]-(L)e[i][1]*e[j][0]);
     ll D0=(ll)(NN/G); found++;
     if(mode==2 && D0==D){ printf("SOL %d",D); for(int i=0;i<7;i++){ int j=(i+1)%7, m=(i+6)%7; L num=(L)e[m][0]*e[j][1]-(L)e[m][1]*e[j][0]; L gg=gcdL(num,NN); printf(" %lld/%lld",(ll)(num/gg),(ll)(NN/gg)); } printf("\n"); }
     if(D0==D){ prim++; if(!have){have=1; for(int i=0;i<7;i++){ex[i][0]=e[i][0];ex[i][1]=e[i][1];} printf("PRIM %d first: g=%lld h=%lld u=%lld v=%lld S=%lld/%lld N=%lld edges*N:",D,g,h,u,v,sn,sd,N); for(int i=0;i<7;i++)printf(" (%lld,%lld)",e[i][0],e[i][1]); printf("\n"); fflush(stdout);} }
    }
   }
  }}
  if(prim && stop) { printf("STOP at D=%d (solutions with index D: %lld)\n",D,prim); return 0; }
  if(D%100==0){fprintf(stderr,"done %d\n",D);}
 }
 return 0;
}
