from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rheat import *
import ast
sums=[]
for j in range(16):
 name='Qheat%02d'%j
 out=S/(name+'.lean')
 assert not out.exists()
 body=base()
 for n in range(j*16,j*16+16):
  s=hroot(n)
  if n!=37:body+=f'theorem sector{n} : seq {n} = {record(s)} := by decide +kernel\n#print axioms sector{n}\n'
  else:assert (S/'RTrial.lean').read_text().endswith(f'theorem sector37 : seq 37 = {record(s)} := by decide +kernel\n#print axioms sector37\nend R2456.Res\n')
  sums.append(record(s))
 body+='end R2456.Res\n'
 out.write_text(body)
 print(name,len(sums),flush=True)
target=ast.literal_eval((S/'quotient8h.log').read_text())
assert sum(sums)==(1<<dim)*record(target)
assert len(target)==24
code=base()
code+='def roots : List Nat := '+leanList(sums)+'\n'
code+='def total : List Nat := '+leanList(target)+'\n'
code+='''def pack := total.foldr (fun m a => ((m+bias) + (a <<< bits))) 0
theorem fourierMean : roots.length=256 ∧ total.length=24 ∧
    roots.sum = 256*pack ∧ total.all (fun v => v < bias) = true := by decide +kernel
#print axioms fourierMean
theorem packing : 6*5^last < bias ∧ 16*bias < 2^bits ∧
    tag.size=32 ∧ tag.all (fun n => n < 2^dim) = true ∧
    2^dim=256 ∧ 1 + last/2=24 ∧ board.size=192 ∧
    (List.range 192).all (fun i =>
     let a := board[i]!
     let b := board[a.rev]!
     a.rev < 192 && b.rev == i && b.jump == -a.jump &&
     a.left < 32 && a.right < 32 && b.left == a.left && b.right == a.right
    ) = true := by decide +kernel
#print axioms packing
end R2456.Res
'''
out=S/'QheatMean.lean'
assert not out.exists()
out.write_text(code)
