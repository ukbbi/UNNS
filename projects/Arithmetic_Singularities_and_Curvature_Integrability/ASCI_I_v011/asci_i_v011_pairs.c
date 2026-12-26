/* all admissible pairs (u/g, v/h): gcd=1, uv>gh, G=(uv-gh)*Ftilde a perfect square, heights <= T0.  gcc -O3 -o pairs asci_i_v011_pairs.c -lm ; ./pairs 250 > pairs250.txt */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef __int128 i128;
static int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static int is_square(i128 x){ if(x<0) return 0; long double r=sqrtl((long double)x); unsigned long long s=(unsigned long long)r; for(unsigned long long t=(s>2?s-2:0);t<=s+2;t++) if((i128)t*t==x) return 1; return 0;}
int main(int argc,char**argv){
  int T=atoi(argv[1]); long cnt=0;
  for(int v=1;v<=T;v++)for(int h=1;h<=T;h++){ if(gcd(v,h)!=1) continue;
    i128 v2=(i128)v*v,v3=v2*v,h2=(i128)h*h,h3=h2*h;
    for(int u=1;u<=T;u++)for(int g=1;g<=T;g++){
      if((long)u*v<=(long)g*h) continue;
      if(gcd(u,g)!=1) continue;
      i128 u2=(i128)u*u,u3=u2*u,g2=(i128)g*g,g3=g2*g;
      i128 Ft=u3*v3+2*u3*v2*h+u3*v*h2+2*u2*g*v3+5*u2*g*v2*h+2*u2*g*v*h2-u2*g*h3+u*g2*v3+2*u*g2*v2*h+2*u*g2*v*h2-g3*v2*h;
      i128 val=((i128)u*v-(i128)g*h)*Ft;
      if(is_square(val)){ printf("%d %d %d %d\n",u,g,v,h); cnt++; }
    }}
  fprintf(stderr,"pairs: %ld\n",cnt); return 0; }
