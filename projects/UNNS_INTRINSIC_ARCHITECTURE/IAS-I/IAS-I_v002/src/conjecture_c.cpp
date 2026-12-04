// IAS-I v002, finite search for Conjecture C (G_2).
// Looks for x, N, b, d with N | x, 1 < N < x, b | (x+1)^2, d | x r_N, d != x and r_x r_b = r_N r_d,
// where r_n = (n+1)^2 / n.  The identity is tested exactly in integers.
// Build:  g++ -O2 -std=c++17 conjecture_c.cpp -o conjecture_c      Run: ./conjecture_c 3000000
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <utility>
#include <vector>
typedef unsigned long long u64;
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
  long X = argc > 1 ? atol(argv[1]) : 100000;
  if (X > 3000000) { puts("range limited to 3000000 (integer and floating widths)"); return 2; }
  std::vector<int> spf(X + 2, 0);
  for (long i = 2; i <= X + 1; i++)
    if (!spf[i]) for (long j = i; j <= X + 1; j += i) if (!spf[j]) spf[j] = (int)i;
  auto fac = [&](long n) { std::vector<std::pair<long, int>> f;
    while (n > 1) { long p = spf[n]; int e = 0; while (n % p == 0) { n /= p; e++; } f.push_back({p, e}); } return f; };
  auto divs = [&](std::vector<std::pair<long, int>> f, int mult) { std::vector<u64> d{1};
    for (auto &pe : f) { size_t s = d.size(); u64 q = 1;
      for (int i = 1; i <= pe.second * mult; i++) { q *= pe.first; for (size_t j = 0; j < s; j++) d.push_back(d[j] * q); } }
    return d; };
  long found = 0;
  for (long x = 4; x <= X; x++) {
    auto Ns = divs(fac(x), 1);
    if (Ns.size() < 3) continue;
    auto Bs = divs(fac(x + 1), 2);
    for (u64 N : Ns) {
      if (N == 1 || N == (u64)x) continue;
      u128 M = (u128)(x / (long)N) * (N + 1) * (N + 1);          // x r_N
      for (u64 b : Bs) {
        long double R = (long double)(x + 1) * (x + 1) / x * ((long double)(b + 1) * (b + 1) / b)
                        / ((long double)(N + 1) * (N + 1) / N);   // required value of r_d
        if (R < 4 || R > (long double)M + 4) continue;            // d <= x r_N
        long double d0 = (R - 2 + sqrtl((R - 2) * (R - 2) - 4)) / 2;
        for (long long d = llroundl(d0) - 1; d <= llroundl(d0) + 1; d++) {
          if (d < 1 || (u64)d == (u64)x || M % (u128)d) continue;
          u128 q = M / (u128)d, u = (u128)(x + 1) * (x + 1) / b;
          // identity: u (b+1)^2 = q (d+1)^2, compared after removing gcd(b+1, d+1)
          u64 g = std::gcd((u64)(b + 1), (u64)(d + 1));
          u128 be = (b + 1) / g, de = (d + 1) / g, b2 = be * be, d2 = de * de;
          if (u % d2 || q % b2 || u / d2 != q / b2) continue;
          if (++found <= 40) printf("x=%ld N=%llu b=%llu d=%lld\n", x, N, b, d);
        }
      }
    }
  }
  printf("X=%ld found=%ld\n", X, found);
  return 0;
}
