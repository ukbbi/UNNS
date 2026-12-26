# ASCI-I v005.1: corrections to v005 (all from the Collective review of v005)

v005 files are unchanged in ASCI_I_v005. This folder is v005 with the following corrections.

1. Script/paper mismatch: the paper says 240 points n1 G1 + n2 G2 + kT with |n<sub>i</sub>| <= 5 and X > 0; the script used |n<sub>i</sub>| <= 4 (160 points). Script now uses -5..5 and asserts 240 (V5).
2. G1, G2 are now described as independent points of infinite order (nonzero height-matrix determinant), saturated at all primes <= 13; full saturation is not claimed.
3. The PARI check no longer reports PASS when cypari2 is missing; it reports SKIP, and the final line says SKIP counts as not passed.
4. Search provenance: v005 shipped an empty log for 1201-1520 and no exit codes. The search 1201-1785 was rerun with rerun.sh (chunks of 20, exit codes and times logged in logs/, build gcc -O3 -march=native): all 15+15 chunks exit 0, PRIM lines 1680 and 1785 only. (An earlier identical rerun was interrupted and its logs were not retained; the rerun in logs/ is complete, two processes, ranges 1201-1500 and 1501-1785.) The original v005 run also found no other index; its exit codes were not recorded.
5. Prior art added to the text: Rabin on equal-area polygons, Kubert (Tate normal form), Shioda and Schuett (modular surface of Gamma<sub>1</sub>(7)). Exact citations of Rabin not verified beyond the title.
