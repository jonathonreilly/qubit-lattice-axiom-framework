from fractions import Fraction as Q
from pathlib import Path
import re
D=Path(__file__).parent
source=(D/'CurrentSourceB.lean').read_text()
rows=(D/'CurrentRowsB.lean').read_text()
b={int(i):int(v) for i,v in re.findall(r'def srow(\d+) : Int := (-?\d+)',source)}
sol=[]
for i in range(9):
 term,den=re.search(r'theorem minv'+str(i)+r' : (.*) = (\d+)\*X '+str(i)+r' :=',rows).groups()
 sol.append(Q(sum(int(v)*b[int(k)] for v,k in re.findall(r'\((-?\d+)\)\*mrow(\d+)',term)),int(den)*96))
if __name__=='__main__':print(sol)
