#!/bin/zsh
# second-step tests S3 (b = 3, Nt 2 against 6) and S2 (b = 2, Nt 4 against 8); starts when run3 is finished; one process at a time
until grep -q done3 out.txt; do sleep 5; done
pt(){ # b k beta Nt Ns neq nmeas
  local t=tab/b$1_k$2_$3.txt
  [ -s $t ] || /usr/local/bin/python3 mktab.py $1 $2 $3 $t > /dev/null
  echo -n "k $2 " >> out4.txt
  nice -n 15 ./th2 2 $1 $3 $4 $5 $6 $7 $((RANDOM+1)) $t >> out4.txt 2>&1
}
for be in 1.95 2.05 2.15 2.25; do pt 3 2 $be 2 4 3000 40000; done
for be in 2.25 2.32 2.39 2.46; do pt 3 1 $be 6 12 3000 20000; done
for be in 2.30 2.37 2.44 2.51; do pt 2 2 $be 4 8 3000 30000; done
for be in 2.32 2.39 2.46 2.53; do pt 2 1 $be 8 16 3000 16000; done
echo done4 >> out4.txt
