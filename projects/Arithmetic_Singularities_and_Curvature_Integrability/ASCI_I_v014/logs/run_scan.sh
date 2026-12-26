#!/bin/bash
cd "$(dirname "$0")"
for a in 0.1 0.2 0.25 0.3 0.3333333333333333 0.4 0.5 0.75 1 2 5; do ./mcs $a 400000000 17 > scan_alpha_$a.txt; done
echo done > scan_done.txt
