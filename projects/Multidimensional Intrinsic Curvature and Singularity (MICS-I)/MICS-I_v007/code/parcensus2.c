// Independent exact census of r_x r_y = r_z r_w, distinct x<=y, z<=w, {x,y}!={z,w}, labels <=N, r_n=(n+1)^2/n
// Method: 64-bit mixing hash of reduced fraction, sort, exact 128-bit verification of equal-hash groups.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
typedef struct __attribute__((packed)) { u64 h; uint32_t p; } E;
static u64 gcdu(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
static int cmp(const void*a,const void*b){u64 x=((E*)a)->h,y=((E*)b)->h; return x<y?-1:x>y;}
int main(int argc,char**argv){
  int N=atoi(argv[1]); int P=argc>2?atoi(argv[2]):1; u64 M=(u64)N*(N+1)/2;
  E*A=malloc((M/P+M/(P*50)+1000)*sizeof(E)); u64 gn=0,groups=0,pairs=0,found=0;
  for(int pass=0;pass<P;pass++){ u64 n=0;
  for(u64 x=1;x<=(u64)N;x++) for(u64 y=x;y<=(u64)N;y++){
    u64 num=(x+1)*(x+1)*(y+1)*(y+1), den=x*y; u64 g=gcdu(num,den); num/=g; den/=g;
    u64 h=num*0x9E3779B97F4A7C15ULL ^ (den+0x7F4A7C15ULL)*0xC2B2AE3D27D4EB4FULL; h^=h>>29; h*=0xBF58476D1CE4E5B9ULL; h^=h>>32;
    gn++; if((int)(h%P)!=pass) continue; A[n].h=h; A[n].p=(uint32_t)(x<<15|y); n++; }
  qsort(A,n,sizeof(E),cmp);
  for(u64 i=0;i<n;){ u64 j=i; while(j<n&&A[j].h==A[i].h) j++;
    if(j-i>1){ groups++;
      for(u64 s=i;s<j;s++) for(u64 t=s+1;t<j;t++){
        u64 x=A[s].p>>15,y=A[s].p&32767,z=A[t].p>>15,w=A[t].p&32767; pairs++;
        // (x+1)^2(y+1)^2 z w == (z+1)^2(w+1)^2 x y  (exact, 128 bit)
        u128 L=(u128)((x+1)*(x+1)*(y+1)*(y+1))*(z*w), R=(u128)((z+1)*(z+1)*(w+1)*(w+1))*(x*y);
        if(L==R){ found++; printf("EQ (%llu,%llu) (%llu,%llu)%s\n",x,y,z,w,(x==z||x==w||y==z||y==w)?"  [shared label]":""); } } }
    i=j; }
  }
  printf("N=%d products=%llu hashgroups=%llu pairs_checked=%llu exact_equal=%llu\n",N,gn/P,groups,pairs,found);
}
