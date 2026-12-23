#!/bin/zsh
# S4: b = 3, image after two steps at Nt 4 against image after one step at Nt 12; starts only when run5.sh is finished
until grep -q done5 out5.txt; do sleep 20; done
B=$(/usr/local/bin/python3 -I - <<'P'
import re
pts=[]
for l in open('out5.txt'):
    m=re.match(r'k 2 mode 2 b 3 beta ([\d.]+) Nt 4 .*U4 ([-\d.]+) \+- ([\d.]+)',l)
    if m: pts.append((float(m[1]),float(m[2]),float(m[3])))
pts.sort()
b=None
for (x,u,e),(y,v,f) in zip(pts,pts[1:]):
    if u<=0.465<=v: b=x+(0.465-u)*(y-x)/(v-u)
if b is None:
    # extrapolate with the slope of the nearest pair
    (x,u,e),(y,v,f)=(pts[0],pts[1]) if pts[0][1]>0.465 else (pts[-2],pts[-1])
    b=x+(0.465-u)*(y-x)/(v-u)
print("%.3f"%b)
P
)
echo "beta_2(4) for b = 3 from the points above: $B" >> out6.txt
for d in 0.00 0.06; do
  be=$(printf "%.3f" $((B+d)))
  t=tab/b3_k1_$be.txt
  /usr/local/bin/python3 mktab.py 3 1 $be $t > /dev/null
  echo -n "k 1 " >> out6.txt
  nice -n 15 ./th3 2 3 $be 12 24 600 5000 $((RANDOM+1)) $t 5 3 >> out6.txt 2>&1
done
echo done6 >> out6.txt
