echo "# planted instanton rho=3, m=8, b=1, beta=6"
./fk2 8 1 0 1 0 6 0.01 2.0 5 60 1 2 inst0-8-1-3.bin
echo "# same window, trivial pin, vacuum sector"
./fk 8 1 0.0 1 0 6 0.01 4.0 5 40 1
