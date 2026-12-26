cd ~/ym4d-lead/heat-test; : > out.txt
one(){ nice -n 10 ./heat $@ >> out.txt; }
( one 10 4 2.0 300 14000 1 11; one 10 4 2.2 300 14000 1 12; one 10 4 2.4 300 14000 1 13; one 10 10 2.0 300 6000 1 14 ) &
( one 10 10 2.2 300 7000 1 15; one 10 10 2.4 300 7000 1 16 ) &
wait; echo done >> out.txt
