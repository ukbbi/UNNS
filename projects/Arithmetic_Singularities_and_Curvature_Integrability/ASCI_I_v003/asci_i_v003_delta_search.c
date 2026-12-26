/* ASCI-I v003: smallest area constant Delta found for a strictly convex lattice n-gon with equal vertex triangles.
   gcc -O3 asci_i_v003_delta_search.c -o ds && ./ds 7 24 130 120     (n, box half-width, largest Delta, seconds per Delta) */
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static int n,M,D; static int ex[24],ey[24]; static int *succ,*ns,S; static time_t t0; static int limit;
#define ID(x,y) (((x)+M)*(2*M+1)+((y)+M))
static int up(int x,int y){return y>0||(y==0&&x>0);}
static long ticks;
static int rec(int k,int sx,int sy,int turns){
  if(k==n-2){
    int px=ex[n-3],py=ey[n-3]; long d=(long)px*sy-(long)py*sx; int x,y;
    if(!d){ if(sx!=px||sy!=py) return 0; /* det(p,x)=D and det(e0,S+x)=D */
      long r2=D-((long)ex[0]*sy-(long)ey[0]*sx), d2=(long)(-py)*ex[0]-(long)(-ey[0])*px; if(!d2) return 0;
      long ax=(long)D*ex[0]-r2*px, ay=(long)(-py)*r2-(long)(-ey[0])*D; if(ax%d2||ay%d2) return 0;
      x=ax/d2; y=ay/d2; goto check; }
    /* px*y-py*x=D ; sx*y-sy*x=D */
    long nx=(long)D*sx-(long)D*px, ny=(long)(-py)*D*-1; 
    nx=(long)px*D-(long)sx*D; ny=(long)py*D-(long)sy*D; long dd=(long)sx*py-(long)sy*px;
    /* solve */
    if(nx%dd||ny%dd) return 0; x=nx/dd; y=ny/dd;
    check:
    if((long)px*y-(long)py*x!=D || (long)sx*y-(long)sy*x!=D) return 0;
    int lx=-sx-x, ly=-sy-y;
    if((long)lx*ey[0]-(long)ly*ex[0]!=D) return 0;
    ex[n-2]=x;ey[n-2]=y;ex[n-1]=lx;ey[n-1]=ly;
    int w=0; for(int i=0;i<n;i++){int j=(i+1)%n; if(!up(ex[i],ey[i])&&up(ex[j],ey[j])) w++;}
    return w==1;
  }
  if((++ticks&1023)==0 && time(NULL)-t0>limit) return -1;
  int id=ID(ex[k-1],ey[k-1]);
  for(int i=0;i<ns[id];i++){ int v=succ[id*S+i]; int x=v/(2*M+1)-M, y=v%(2*M+1)-M;
    int t=turns+(!up(ex[k-1],ey[k-1])&&up(x,y)); if(t>1) continue;
    ex[k]=x;ey[k]=y; int r=rec(k+1,sx+x,sy+y,t); if(r) return r; }
  return 0;
}
int main(int argc,char**argv){
  n=atoi(argv[1]); M=atoi(argv[2]); int Dmax=atoi(argv[3]); limit=atoi(argv[4]);
  int N=(2*M+1)*(2*M+1); S=4*M+4; succ=malloc(sizeof(int)*N*S); ns=malloc(sizeof(int)*N);
  for(D=2;D<=Dmax;D++){
    for(int x=-M;x<=M;x++)for(int y=-M;y<=M;y++){int id=ID(x,y); ns[id]=0; if(!x&&!y) continue;
      for(int u=-M;u<=M;u++)for(int v=-M;v<=M;v++) if(x*v-y*u==D && ns[id]<S) succ[id*S+ns[id]++]=ID(u,v);}
    t0=time(NULL); int res=0;
    /* e0 up to the box symmetries */
    for(int x=1;x<=M&&!res;x++)for(int y=0;y<=x&&!res;y++){ ex[0]=x;ey[0]=y; int id=ID(x,y);
      for(int i=0;i<ns[id]&&!res;i++){int v=succ[id*S+i]; ex[1]=v/(2*M+1)-M; ey[1]=v%(2*M+1)-M; res=rec(2,x+ex[1],y+ey[1],0);} }
    if(res==1){ printf("n=%d Delta=%d edges:",n,D); for(int i=0;i<n;i++)printf(" (%d,%d)",ex[i],ey[i]); puts(""); return 0;}
    printf("n=%d Delta=%d M=%d: %s\n",n,D,M,res?"timeout":"none"); fflush(stdout);
  }
}
