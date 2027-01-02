Reader's scratch for R03. Own guide calculation, floating point, no proof.
pins.c   classical minimum action S(x,y) of the SU(2) Wilson slab (L^3 x L/2) from direct starts; noise=0 keeps Cartan pins in U(1) (control).
cross.c  same, but S(x,1) is also started from the free-end minimiser with a gauge-fixed middle slice (needed: direct starts get
         stuck in the wrong winding sector and overestimate S(x,1) for non-commuting pins, L >= 12).
asc2.c   gradient ascent of Delta(x) = 2S(x,1)-S(x,x)-S(1,1) over the pin x, best value re-minimised as in cross.c.
hom.py   exact 1D path for the homogeneous pin U_i = exp(i sigma_i a); continuum value 70.90.
s.py     search helper over record/.   fix1.py ... fix5.py  one-time text corrections of R03.md.
out.txt, more.txt, more16.txt, more20a.txt, more20b.txt, more24a.txt, more24b.txt  recorded outputs; the table in R03.md takes, for each pin and L,
         Delta = 2 min S(x,1) - min 2Efree with the minima taken over all recorded runs.
asc.txt, asc8.txt, asc12.txt, asc16.txt  recorded outputs of asc2.c (asc8.txt was cut at 10 minutes, 21 of 36 runs finished).
Compile: cc -O3 -ffast-math -o cross cross.c -lm ; run: ./cross L type alpha noise maxsweeps modes gauges rounds
types: 0 Cartan cosine, 1 three non-commuting cosines, 2 homogeneous non-commuting, 3 random links, 4 three commuting cosines, 5 constant commuting (angle alpha*pi/L)
