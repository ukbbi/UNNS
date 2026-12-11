/* rigorous lower bound for (M^L)_{11}: floor arithmetic, weights scaled 2^40,
   vector scaled 2^60.  usage: iter file L ; prints value at steps where it is >= 1 */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
  FILE *f = fopen(argv[1], "r"); long L = atol(argv[2]);
  long n, m, one, md; if(fscanf(f, "%ld %ld %ld %ld", &n, &m, &one, &md)!=4) return 3;
  int *ea = malloc(m * sizeof(int)), *eb = malloc(m * sizeof(int));
  unsigned long long *w = malloc(m * 8);
  for (long i = 0; i < m; i++) { long a, b; unsigned long long x; if(fscanf(f, "%ld %ld %llu", &a, &b, &x)!=3) return 3; ea[i]=a; eb[i]=b; w[i]=x; }
  u128 *v = calloc(n, 16), *nv = calloc(n, 16);
  const u128 ONE = (u128)1 << 60;
  v[one] = ONE;
  long first = -1;
  for (long s = 1; s <= L; s++) {
    for (long i = 0; i < n; i++) nv[i] = 0;
    for (long i = 0; i < m; i++) if (v[ea[i]]) {
      u128 x = v[ea[i]];
      if (w[i] && x > ((u128)-1) / w[i]) { printf("OVERFLOW at step %ld\n", s); return 2; }
      u128 y = (x * w[i]) >> 40;
      if (nv[eb[i]] > ((u128)-1) - y) { printf("OVERFLOW at step %ld\n", s); return 2; }
      nv[eb[i]] += y;
    }
    u128 *t = v; v = nv; nv = t;
    if (v[one] >= ONE && first < 0) first = s;
    if (s % 500 == 0 || s == L) printf("step %ld  value >= %.12f\n", s, (double)(v[one] >> 20) / (double)((u128)1 << 40));
  }
  printf("first step with certified value >= 1: %ld\n", first);
  printf("FINAL %ld %.12f maxdrop %ld\n", L, (double)(v[one] >> 20) / (double)((u128)1 << 40), md);
  return 0;
}
