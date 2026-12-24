echo "# step check, trivial pin (3,1), beta=20"
./fk 3 1 0.0 1 0 20 0.001 1.2 6 150 2 | tail -3
./fk 3 1 0.0 1 0 20 0.004 2.4 6 400 3 | tail -3
echo "# collar dependence, trivial pin, beta=20, m=3, b=2,3"
./fk 3 2 0.0 1 0 20 0.006 2.4 6 250 4 | tail -4
./fk 3 3 0.0 1 0 20 0.006 2.4 6 120 5 | tail -4
