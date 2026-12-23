#!/bin/zsh
# repeat of run6.sh, whose background job reached its time limit while it was paused; same couplings, same statistics, same rule S4
until [ -f ../path/scan2.done ]; do sleep 5; done
for be in 2.472 2.532; do
  t=tab/b3_k1_$be.txt
  /usr/local/bin/python3 mktab.py 3 1 $be $t > /dev/null
  echo -n "k 1 " >> out7.txt
  nice -n 15 ./th3 2 3 $be 12 24 600 5000 $((RANDOM+1)) $t 5 3 >> out7.txt 2>&1
done
echo done7 >> out7.txt
