# Emit new closed rational and Nat inequalities from named previously certified tables.
from pathlib import Path
import sys,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pricetest import *
def save(name,content):
 p=S/(name+'.lean')
 assert not p.exists()
 assert not re.search(r'\b(?:sorry|admit|native_decide)\b',content)
 assert re.findall('^theorem (\\w+)',content,re.M)==re.findall('^#print axioms (\\w+)',content,re.M)
 p.write_text(content)
 print(name,len(content),hashlib.sha256(p.read_bytes()).hexdigest())
def literal(x):return '['+','.join(map(str,x))+']'
def old():
 # Verify against two independent transcriptions, all of which are used as data only.
 c=(L/'ym4d-walk85c/Walk85c.lean').read_text()
 assert ast.literal_eval(re.search('def pathsM .*:= #(.*)',c).group(1))[::2]==M
 assert all(ast.literal_eval(re.search('def counts%d .*:= #(.*)'%j,c).group(1))==v for j,v in enumerate(counts))
 assert '\ndef total : List Nat := '+literal(N)+'\n' in (S/'QheatMean.lean').read_text()
 oldlines=[re.search('def counts%d .*'%j,c).group() for j in range(4)]
 return '\n'.join(oldlines)+'\n'+''.join('def '+key+' : Array Nat := #'+literal(data)+'\n'for key,data in [('folded',O),('wrap',W),('marked',M),('residue',N)])
pre='''namespace R2456.Price
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option exponentiation.threshold 10000
def beta : Rat := 8245/10000
def x : Rat := 2033/10000
def s : Rat := 74/100
def rho : Rat := 687/1000
def depth := 39
'''
mid='''def TW (a b : Rat) (w : Array Rat) : Array Rat :=
  let p := w[0]!
  let i := w[1]!
  let j := w[2]!
  let k := w[3]!
  let l := w[4]!
  let m := w[5]!
  #[p+4*i, 2*b*(p+i)+j, 2*a*(p+i)+k, 2*b*(p+i)+l,
    2*p+3*i, 2*(p+i)+m]
def q := (x^2+x^4)/((1+x^2)*(1+x^4))
def schur (t delta a b : Rat) (w : Array Rat) (z : Rat) :=
  let u := TW a b (TW a b w)
  1/2 ≤ t ∧ t < 1 ∧ rho < delta ∧ delta < 1 ∧ delta^26 ≥ t^12 ∧
  delta^2 ≤ a ∧ 0 < a ∧ a < 1 ∧ a^2 ≥ delta^2*rho ∧ a^2 ≥ rho^3 ∧
  0 < b ∧ b ≤ 1 ∧ b ≥ 1-q*(1+delta-2*delta^2) ∧
  w.size = 6 ∧ w[0]! ≤ z ∧ w[5]! ≤ z ∧
  (List.range 6).all (fun i => 0 < w[i]! && 1+x^2*u[i]! ≤ w[i]!) = true
'''
# Keep the conjunction transparent for the Decidable instance.
def witness():
 def fmt(z):return str(round(10**8*z))+'/100000000'
 code=pre+mid.replace('def schur','abbrev schur')
 for n,label,t,b in [('first','s',.74,'45064/1000'),('single','(1/2)',.5,'17256/1000'),('last','(1/(2*s))',1/(2*.74),'28405/1000')]:
  _,d,a,z,w=par(.2033,t)
  code+=f'theorem {n} : schur {label} {fmt(d).join(["(",")"])} ({fmt(a)}) ({fmt(z)})\n    #{literal(map(fmt,w))} ({b}) := by decide +kernel\n#print axioms {n}\n'
 return code+'end R2456.Price\n'
datafun='''def coeff (i : Nat) (p q : Array (Nat × Nat)) (peak : Bool) : Nat :=
  let f := fun (v : Nat × Nat) => if peak then v.2 else v.1
  4*f p[i-1]! + 2*f q[i-1]!
def ordinary (i : Nat) := coeff i counts0 counts1 false
def zeroCount (i : Nat) := coeff i counts2 counts3 false
def peakCount (i : Nat) := coeff i counts2 counts3 true
def sumNat (lo hi : Nat) (f : Nat → Nat) :=
  (List.range (hi-lo)).foldl (fun acc j => acc + f (j+lo)) 0
def lower (kind j : Nat) : Nat :=
  (if j % (if kind == 1 then 4 else 2) == 0 then 4 else 0) +
  (if j%3 == 0 then (if kind == 0 || j%6 == 0 then 168 else 24) else 0)
def disc (k i : Nat) := 4*sumNat 2 i (fun j => 5^(i-j-1)*lower k j)
def liftO (i : Nat) :=
  let a := folded[i]! - disc 0 i
  if i ≤ 11 then min a (ordinary i) else a
def lift (k i : Nat) :=
  let o := liftO i
  if k == 0 then o else if k == 1 then
    let u := min o (marked[i]! - disc 1 i)
    if i ≤ 10 then min u (zeroCount i) else u
  else min o (residue[i]! - disc 2 i)
def collision (k r : Nat) :=
  let n := r-1
  6*5^r + 16*sumNat 2 r (fun i => (r-i)*5^(r-i-1)*lift k i) +
  30*(wrap[n]! + 4*sumNat 1 n (fun i => 5^(i-1)*wrap[n-i]!))
def boundO (j : Nat) := min (liftO j+6*wrap[j]!) (collision 0 j)
def piD (j : Nat) := collision 2 (min j 24)*25^(j-24)
def boundC (j : Nat) := min (boundO j)
  (if j < 24 then min (lift 2 j+6*wrap[j]!) (piD j) else piD j)
def boundZ (j : Nat) := min (boundC j)
  (min (lift 1 j+6*wrap[j]!) (collision 1 j))
def boundJ (j : Nat) := min (boundO j) (piD j)
def boundF (j : Nat) := min (piD j) (if j ≤ 10 then peakCount j else collision 1 j)
theorem checks : counts0.size = 11 ∧ counts1.size = 11 ∧
    counts2.size = 10 ∧ counts3.size = 10 ∧ folded.size = 60 ∧ wrap.size = 60 ∧
    marked.size = 24 ∧ residue.size = 24 ∧ depth = 39 ∧
    (List.range 37).all (fun i => disc 0 (i+2) ≤ folded[i+2]!) = true ∧
    (List.range 22).all (fun i =>
      disc 1 (i+2) ≤ marked[i+2]! && disc 2 (i+2) ≤ residue[i+2]!) = true ∧
    boundO 2 = 4 ∧ boundO 3 = 168 ∧ boundC 3 = 24 ∧ boundJ 2 = 4 ∧
    boundZ 2 = 0 ∧ boundZ 3 = 24 := by decide +kernel
#print axioms checks
'''
def bounds():
 out=pre+old()+datafun
 for n,fn,vals in [('O','boundO',[ret(0,i)for i in range(2,39)]),
        ('C','boundC',[ret(2,i)for i in range(2,39)]),
        ('Z','boundZ',[min(ret(2,i),ret(1,i))for i in range(2,24)]),
        ('J','boundJ',[min(ret(0,i),col(2,i))for i in range(2,39)]),
        ('F','boundF',[min(col(2,i),value(1,i,1)if i<=10 else col(1,i))for i in range(4,24)])]:
  start=4 if n=='F' else 2
  out+=f'def table{n} : Array Nat := #{literal([0]*start+vals)}\n'
  out+=f'theorem lookup{n} : table{n}.size = {len(vals)+start} ∧\n    (List.range {len(vals)}).all (fun j => {fn} (j+{start}) == table{n}[j+{start}]!) = true := by decide +kernel\n#print axioms lookup{n}\n'
 out+=f'def co := {col(0,39)}\ndef cp := {col(2,24)}\n'
 out+='''theorem tails : collision 0 39 = co ∧ collision 2 24 = cp ∧
    piD 39 = cp*25^15 ∧ piD 39 ≤ co := by decide +kernel
#print axioms tails
'''
 return out
if __name__=='__main__':
 save('PivotMiddle',witness())
 save('PivotLookup',bounds()+'end R2456.Price\n')
