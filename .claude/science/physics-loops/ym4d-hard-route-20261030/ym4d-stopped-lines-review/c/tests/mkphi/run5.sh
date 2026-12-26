#!/bin/zsh
# S2 with the faster code, then the cheap half of S4 (b = 3, Nt 4); one process at a time
pt(){ # b k beta Nt Ns neq nmeas nor
  local t=tab/b$1_k$2_$3.txt
  [ -s $t ] || /usr/local/bin/python3 mktab.py $1 $2 $3 $t > /dev/null
  echo -n "k $2 " >> out5.txt
  nice -n 15 ./th3 2 $1 $3 $4 $5 $6 $7 $((RANDOM+1)) $t $8 3 >> out5.txt 2>&1
}
for be in 2.44 2.46 2.48 2.50; do pt 2 2 $be 4 8 2000 60000 3; done
for be in 2.46 2.50 2.42; do pt 2 1 $be 8 16 1000 14000 5; done
for be in 2.44 2.48 2.52; do pt 3 2 $be 4 8 2000 60000 3; done
echo done5 >> out5.txt
