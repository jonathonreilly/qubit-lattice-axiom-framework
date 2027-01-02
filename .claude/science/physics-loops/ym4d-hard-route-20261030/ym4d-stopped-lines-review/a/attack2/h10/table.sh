echo "## table rows f (m+2b)^2 = 5, h=0, q=1"
while read m b f; do ./hh 1 $m $b $f 1 0 0 12 -999; ./hh 3 $m $b $f 1 0 0 12 -999 | tail -2; done <<X
3 1 0.2
4 2 0.078125
6 3 0.0347222
8 4 0.01953125
X
echo "## h>0, no fold / folds, field plane 12 and 14"
while read m b f h pl fo; do ./hh 3 $m $b $f 1 $h 0 $pl $fo | tail -2; done <<X
6 2 0.05 0 12 -999
6 2 0.05 0.1 12 -999
4 1 0.05 0 12 -999
4 1 0.05 0.2 12 -999
4 1 0.05 0.2 12 1
4 1 0.05 0.2 12 2
4 1 0.05 0.2 14 -999
4 1 0.05 0.2 14 2
4 1 0 0.2 12 -999
4 1 0 0.2 12 2
X
