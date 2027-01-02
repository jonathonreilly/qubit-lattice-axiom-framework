# Emit integer implications for product-form trace growth. Float suggestions only, every inequality checked by Lean.
from math import ceil, log1p
from pathlib import Path
D=10**10
folder=Path(__file__).parent
def tests(head,values):
    out=[f'theorem {head} :']
    for j,s in enumerate(values):
        out+=['    '+s+(' ∧' if j+1<len(values) else ' := by decide +kernel')]
    return out+[f'#print axioms {head}']
def grow1(x,p,r):
    b=r*log1p(x)
    L=0;H=1
    h=lambda y:log1p(y)-log1p(y**p)/p
    if b>=h(1):raise ValueError("out of range")
    for j in range(54):
        y=(L+H)/2
        if h(y)>b:H=y
        else:L=y
    return H
def route(stem,route,x):
    header=[
       'namespace R2456.'+stem,
       'set_option maxRecDepth 10000',
       'def D : Nat := 10000000000',
       'def cost (a b h y x v : Nat) : Prop :=',
       '  0<a ∧ a<b ∧ b≤h ∧ x<D ∧',
       '  x^b * D^a ≤ v^a * D^b ∧',
       '  (D+y)^h * D^b * (D+v)^a < (D+x)^b * D^(h+a)',
       'instance (a b h y x v : Nat) : Decidable (cost a b h y x v) := by unfold cost; infer_instance',
       'def later (a t x y : Nat) : Prop :=',
       '  0<a ∧ a≤t ∧ x^t * D^a ≤ y^a * D^t',
       'instance (a t x y : Nat) : Decidable (later a t x y) := by unfold later; infer_instance',
    ]
    x=round(D*x)
    for j,((a,b),(t,h)) in enumerate(zip(route,route[1:])):
        terms=[]; row=[a,b,h,t,x]
        if b<h:
            for i in range(3):
                y=x
                x=ceil(D*grow1(y/D,b/a,h/b))+5
                v=ceil(D*(x/D)**(b/a))
                row.append(x)
                terms.append(f'cost {a} {b} {h} {y} {x} {v}')
        y=x
        if t>a:x=ceil(D*(x/D)**(t/a))+1
        terms.append(f'later {a} {t} {y} {x}')
        row.append(x)
        print(stem,*row)
        header+=tests('step'+str(j),terms)
    if route[-1][0]*2==route[-1][1]:
        header+=tests('terminal',[f'{x} * 200 ≤ D'])
    header+=['end R2456.'+stem]
    with (folder/(stem+'.lean')).open('x') as f:f.write('\n'.join(header)+'\n')
base=[(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,13),(10,16),(13,20),(17,26),(21,33),(27,41),(32,50),(32,64)]
route('SeedChain',base,.0085)
route('SeedChainB',base[1:],.0272)
route('SeedShort',[(2,3),(3,4),(4,6),(4,8)],.0049)
route('SeedShortB',[(2,4),(3,4),(4,6),(4,8)],.0144)
