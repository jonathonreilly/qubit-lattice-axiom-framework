#!/bin/zsh
# cold (0) and hot (1) starts, box (2r)^4 = 12^4; pauses my own long run meanwhile
pkill -STOP -f "scratch/mc 2 6 12" ; pkill -STOP -f "scratch/mc 2 12 12"
: > scratch/hotcold.txt
for b in 2.3 2.45 2.6; do for h in 0 1; do echo "SU2 12 12 $b start=$h $(nice -n 15 ./scratch/mc 2 12 12 $b 400 5000 1 $((77000+h)) $h)" >> scratch/hotcold.txt; done; done
for b in 1.005 1.0115 1.03; do for h in 0 1; do echo "U1 12 12 $b start=$h $(nice -n 15 ./scratch/mc 1 12 12 $b 400 3000 1 $((78000+h)) $h)" >> scratch/hotcold.txt; done; done
pkill -CONT -f "scratch/mc 2 6 12" ; pkill -CONT -f "scratch/mc 2 12 12"
echo done >> scratch/hotcold.txt
