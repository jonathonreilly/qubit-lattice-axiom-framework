from port_verify import f2,w,text,pair
import re
from pathlib import Path
def pack(u):
 assert all(0<=x<2**40 for x in u)
 return '0x'+format(sum(x<<(40*i) for i,x in enumerate(u)),'x')
rep='def w (i : Nat) := ('+pack(w)+' >>> (40*i)) &&& 0xffffffffff\ndef fRow (i : Nat) : Nat := match i with\n'
rep+=''.join('  | '+str(j)+' => '+pack(f2[j*64:j*64+64])+'\n' for j in range(12))
rep+='  | _ => 0\ndef f (i : Nat) := (fRow (i/64) >>> (40*(i%64))) &&& 0xffffffffff'
src=re.sub(r'def w : Array Nat.*\ndef f : Array Nat.*',rep,text.replace('R2456.PortPacket','R2456.PortPacketB'))
src=re.sub(r'\b([wf])\[([^\]]*)\]!',r'(\1 (\2))',src)
src=src[:src.index("def rowSum")]+'''def rowSum (j : Nat) := (List.range 64).foldl (fun s i => s+pair (64*j+i)) 0
def normSum (j : Nat) := (List.range 64).foldl (fun s i => s+(f (64*j+i))^2) 0
def valid (j : Nat) := (List.range 64).all (fun i => checkF (64*j+i))
theorem inverse : (List.range 64).all checkW = true := by decide +kernel
#print axioms inverse
'''
sums=[]
for j in range(12):
 I=range(64*j,64*j+64)
 a=sum(pair(i) for i in I)
 b=sum(f2[i]**2 for i in I)
 sums.append((a,b))
 src+=f'''theorem row{j} : valid {j} = true ∧ rowSum {j} = {a} ∧ normSum {j} = {b} := by decide +kernel
#print axioms row{j}
'''
src+='theorem radius : 1000*('+'+'.join(str(a) for a,b in sums)+') ≤ 240*den^2 ∧\n    2500*('+'+'.join(str(b) for a,b in sums)+') ≤ d^2 := by decide +kernel\n#print axioms radius\n'
src+=text[text.index('def b : Rat'):].replace('R2456.PortPacket','R2456.PortPacketB')
Path(__file__).with_name("PortPacketB.lean").open("x").write(src)
