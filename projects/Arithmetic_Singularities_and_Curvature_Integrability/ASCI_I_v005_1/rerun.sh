#!/bin/bash
# usage: rerun.sh lo hi logfile  -- runs the optimised search on lo..hi in chunks of 20, records exit codes and times
lo=$1; hi=$2; log=$3   # requires ./hs_fast built with: gcc -O3 -march=native -o hs_fast asci_i_v005_1_heptagon_search.c -lm
for ((a=lo; a<=hi; a+=20)); do
  b=$((a+19)); if [ $b -gt $hi ]; then b=$hi; fi
  s=$(date +%s); out=$(./hs_fast $a $b 2>/dev/null); rc=$?; e=$(date +%s)
  echo "range $a-$b exit=$rc seconds=$((e-s))" >> $log
  echo "$out" | grep PRIM >> $log
done
echo "finished" >> $log
