echo "# trivial pin, h=0, beta=20, larger windows (b=1)"
./fk 4 1 0.0 1 0 20 0.006 3.0 5 200 8 | tail -5
./fk 5 1 0.0 1 0 20 0.006 4.0 5 80 8 | tail -5
echo "# trivial pin, h=0, beta=2.5, larger windows (b=1)"
./fk 4 1 0.0 1 0 2.5 0.008 3.2 8 250 9 | tail -8
./fk 5 1 0.0 1 0 2.5 0.008 3.2 8 100 9 | tail -8
