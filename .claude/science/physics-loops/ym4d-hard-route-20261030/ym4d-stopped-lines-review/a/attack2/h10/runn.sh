echo "# running of the prefactor: vacuum sector, trivial pin, b=1, h=0"
./fk 3 1 0.0 1 0 10 0.008 4.0 5 1500 31 | sed -n '1p;4,8p'
./fk 4 1 0.0 1 0 10 0.008 4.0 5 500 31 | sed -n '1p;4,8p'
./fk 6 1 0.0 1 0 10 0.008 5.0 5 150 31 | sed -n '1p;4,8p'
./fk 8 1 0.0 1 0 10 0.008 6.0 5 60 31 | sed -n '1p;4,8p'
