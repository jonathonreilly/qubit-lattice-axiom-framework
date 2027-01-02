namespace R2456.DecOrbitsB
set_option maxHeartbeats 0
set_option maxRecDepth 100000
def bit (i : Nat) := (1:Nat) <<< i
def trit (z i : Nat) := z/3^i%3
def dif (a b i : Nat) := (trit a i+3-trit b i)%3
def rel (e f : Nat) :=
    let i := e%3
    let a := f/3
    let b := e/3
    let u := dif a b i+3*dif a b ((i+1)%3)+9*dif a b ((i+2)%3)
    3*u+(f%3+3-i)%3
def flip (n s i : Nat) := if (s >>> i)%2=0 then trit n i else (3-trit n i)%3
def orbitIndex (j s : Nat) :=
    let a := j/3
    let d := j%3
    let x := flip a s 0
    let y := flip a s 1
    let z := flip a s 2
    if s<8 then 3*(x+3*y+9*z)+d else 3*(x+9*y+3*z)+(3-d)%3
def many (j : Nat) :=
    (List.range 16).foldl (fun v i => v+bit (81*i+orbitIndex j i)) 0
def root (g : List Nat) (e : Nat) := g.foldl (fun z f => z+many (rel e f)) 0
def digit (r i : Nat) := (r >>> (i*81)) &&& (bit 81-1)
def multiplicity (g : List Nat) (c : Nat) :=
    g.foldl (fun z e =>
        let a := root g e
        (List.range 16).foldl (fun u i =>
            let y := digit a i
            if y<c then u+10000 else if y=c then u+1 else u) z) 0
def ordered : List Nat → Bool
    | [] => true
    | [_] => true
    | a::b::t => a<b && ordered (b::t)
def bits : Nat := 20
def mask : Nat := bit bits-1
def vec (x : Nat) := bit (bits*x)
def endpt (e k : Nat) :=
    let i := e%3
    let n := e/3
    n-trit n i*3^i + ((trit n i+k)%3)*3^i
def pair (e : Nat) := vec (endpt e 1) + vec (endpt e 2)
def synd (g : List Nat) :=
    g.foldl (fun w e => w ^^^ (pair e + bit (bits*27+e%3))) 0
def merge (l : List Nat) (e : Nat) :=
    let x := pair e
    let y := l.foldl (fun r u => if x &&& u = 0 then r else r ||| u) x
    y::l.filter (fun u => x &&& u == 0)
def groups (g : List Nat) := g.foldl merge []
def lines (v i : Nat) :=
    let r := bits*3^i
    let p := bit (2*r)+bit r+1
    let m := (bit (bits*27)-1)/p
    let w := (v &&& m)+((v >>> r) &&& m)+((v >>> (2*r)) &&& m)
    w*p-v
def get (v i : Nat) := (v >>> (bits*i)) &&& mask
def removeLinks (g : List Nat) (v : Nat) (diag : Bool) :=
    g.foldl (fun a e =>
        let x := endpt e 1
        let y := endpt e 2
        let f := get v x
        let h := get v y
        if diag then a+f*vec x+h*vec y else a+f*vec y+h*vec x) 0
def adj (g : List Nat) (v : Nat) := lines v 0+lines v 1+lines v 2-removeLinks g v false
def deg (g : List Nat) (v : Nat) := 6*v-removeLinks g v true
def both (x v : Nat) := ((v &&& (x*mask))%mask)/2
def start (g : List Nat) (x : Nat) :=
    let a := adj g x
    let b := adj g a - deg g x
    (a,b)
def stat (g : List Nat) :=
    let pieces := groups g
    let x := pieces.sum
    let w := start g x
    let p := pieces.foldl (fun r y =>
         let t := if x=y then w else start g y
         (r.1+both y t.1,r.2+both y t.2)) ((0:Nat),(0:Nat))
    let a := w.1
    let b := w.2
    let c := adj g b + a - deg g a
    let d := adj g c + b - deg g b
    let e := adj g d + c - deg g c
    let f := adj g e + d - deg g d
    [x%mask,pieces.length,p.1,both x a-p.1,p.2,both x b-p.2,
       both x c,both x d,both x e,both x f]
structure CaseInfo where
    id : Nat
    graph : List Nat
    number : Nat
    facts : List Nat
    cap : Nat
def valid (k : Nat) (o : CaseInfo) : Bool :=
    let g := o.graph
    g.length == k && ordered g && g.all (fun e => e<81) &&
    (g.map bit).sum == o.id && synd g == 0 &&
    o.number*multiplicity g o.id == 1296 && stat g == o.facts
def okFact (k : Nat) : List Nat → Bool
    | [v,p,_,_,_,_,_,_,_,_] =>
        let r := k-v+p
        v≤k && 1≤r && (k>8 || r≤2) && (k>6 || v==k)
    | _ => false
def expCap (x : Rat) := 1+x+x^2/2+x^3/6+x^4/24+x^5/120+x^6/720+
    x^7/5040+x^8/40320+x^9/(362880*(1-x/10))
def choose (i : Nat) : Rat := (i*(i-1)/2:Nat)
def q : Rat := 4261/100000
def u : Rat := 2064/10000
def R : Rat := 401/100
def score (k : Nat) (bnd : Nat) : List Nat → Bool
    | [v,p,i,o,j,b,m,n,s,t] =>
        let h := k-v
        let r := h+p
        let C : Rat := (if h=0 then 1217 else if h=1 then 1263 else 1307)/1000
        let J : Rat := (if h=0 then 1106 else if h=1 then 1190 else 1275)/1000
        let f := (100011/100000:Rat)^(27-v)*(100171/100000:Rat)^v*(1008/1000:Rat)^h
        let y := C*q
        let x := C*y*i
        let z := C*y*o
        let xx := C*y^2*j
        let zz := C*y^2*b
        let tri := R*27*y^3
        let tau := tri+R*(81*y^4+324*y^5+1148*y^6+5508*y^7+
                    26366*y^8+108405*y^9+81*5^8*y^10/(10*(1-5*y)))
        let long := C*y^7*(v*8*5^5:Nat)/(1-5*y)
        let m3 := if k=4 then m-4 else m
        let x3 := C*y^3*m3
        let e := tau+long+x+z+xx+zz+x3+C*(y^4*n+y^5*s+y^6*t)
        let G := expCap e - (z+zz)*(1+x+xx+tau)
        let rest :=
          if k=4 then G-1-xx-x3-tri
          else if k=6 then G-1-x-xx-(x^2+z^2)/2-tri+
               q^2*(j*J^3+(choose i+choose o)*J^4)+27*R*(q*J)^3
          else if k=8 then G-1-x+q*i*J^2
          else G-2/2^r
        let W :=
          if k=4 then 2*f*u^10*J^4*m3
          else if k=6 then 2*(u^6*(if r=2 then (12/10000:Rat) else 0)+u^8*(121/1000)*i)
          else if k=8 ∧ r=2 then 2*u^8*(121/1000)
          else 0
        decide (0≤e ∧ e<10 ∧ 0≤rest ∧ 2^r*rest*f*u^k+W < (bnd:Rat)/10^12)
    | _ => false
def cases : List CaseInfo := [
    ⟨40151520714753, [0, 13, 16, 21, 24, 31, 34, 39, 42, 45], 648, [10, 2, 2, 2, 10, 16, 123, 507, 2301, 10239], 432408⟩,
    ⟨40151539552257, [0, 12, 15, 22, 25, 31, 34, 39, 42, 45], 324, [10, 2, 2, 3, 10, 15, 112, 505, 2241, 9912], 442128⟩,
    ⟨45089642579009, [0, 6, 10, 16, 21, 30, 33, 40, 43, 45], 648, [10, 2, 2, 4, 10, 14, 102, 466, 2226, 9906], 454709⟩,
    ⟨45089645166601, [0, 3, 15, 19, 22, 30, 33, 40, 43, 45], 648, [10, 2, 2, 3, 10, 13, 120, 499, 2240, 10111], 441894⟩,
    ⟨45089659363329, [0, 13, 16, 21, 24, 30, 33, 40, 43, 45], 324, [10, 2, 2, 4, 10, 14, 104, 456, 2232, 9926], 454949⟩,
    ⟨46215995613457, [0, 4, 8, 13, 14, 31, 35, 41, 43, 45], 1296, [10, 1, 4, 0, 24, 0, 129, 519, 2286, 10371], 131061⟩,
    ⟨54994946637825, [0, 14, 17, 22, 25, 31, 34, 41, 44, 45], 324, [10, 1, 5, 0, 25, 0, 112, 505, 2241, 9912], 158332⟩,
    ⟨70656540576289, [0, 5, 9, 11, 15, 25, 32, 33, 38, 46], 1296, [10, 1, 4, 0, 26, 0, 123, 505, 2303, 10269], 133323⟩,
    ⟨77008902045953, [0, 8, 14, 22, 27, 33, 35, 41, 42, 46], 1296, [10, 1, 5, 0, 23, 0, 120, 498, 2245, 10115], 156008⟩,
    ⟨285959193166913, [0, 6, 10, 16, 21, 28, 34, 36, 42, 48], 324, [10, 2, 2, 2, 10, 12, 136, 524, 2286, 10482], 432266⟩,
    ⟨290417235002433, [0, 6, 10, 16, 21, 27, 33, 37, 43, 48], 324, [10, 2, 2, 5, 10, 9, 106, 475, 2149, 9770], 469004⟩,
    ⟨290417251786753, [0, 13, 16, 21, 24, 27, 33, 37, 43, 48], 648, [10, 2, 2, 4, 10, 12, 108, 480, 2210, 9968], 454036⟩,
    ⟨431012990484513, [0, 5, 16, 20, 21, 27, 32, 43, 47, 48], 324, [10, 1, 4, 0, 22, 0, 136, 524, 2286, 10482], 128852⟩,
    ⟨580645357224705, [0, 8, 9, 17, 22, 27, 35, 36, 44, 49], 324, [10, 1, 7, 0, 19, 0, 106, 475, 2149, 9770], 207647⟩,
    ⟨18014398646068521, [0, 3, 5, 8, 10, 13, 18, 21, 27, 54], 648, [10, 2, 3, 4, 7, 12, 102, 481, 2183, 9864], 495389⟩,
    ⟨18014404417225989, [0, 2, 8, 10, 16, 21, 29, 30, 32, 54], 1296, [10, 1, 7, 0, 23, 0, 91, 458, 2196, 9623], 212814⟩,
    ⟨18014408175322465, [0, 5, 6, 8, 10, 16, 21, 30, 33, 54], 1296, [10, 2, 2, 5, 10, 11, 97, 467, 2196, 9721], 469514⟩,
    ⟨18014408192106785, [0, 5, 8, 13, 16, 21, 24, 30, 33, 54], 648, [10, 2, 2, 4, 10, 10, 117, 483, 2199, 10063], 453778⟩,
    ⟨18014437166551571, [0, 1, 4, 9, 12, 18, 21, 32, 35, 54], 648, [10, 2, 3, 4, 7, 12, 103, 485, 2162, 9778], 495580⟩,
    ⟨18014437168915475, [0, 1, 4, 10, 13, 19, 22, 32, 35, 54], 648, [9, 2, 0, 4, 8, 6, 84, 374, 1716, 7836], 1016676⟩,
    ⟨18014437183099025, [0, 4, 7, 12, 15, 21, 24, 32, 35, 54], 324, [10, 2, 3, 4, 7, 12, 104, 483, 2161, 9752], 495729⟩,
    ⟨18014437183135817, [0, 3, 6, 13, 16, 21, 24, 32, 35, 54], 648, [8, 1, 2, 0, 10, 0, 64, 277, 1293, 6033], 1166448⟩,
    ⟨18014437183361537, [0, 9, 12, 15, 18, 21, 24, 32, 35, 54], 324, [10, 3, 0, 7, 4, 15, 104, 483, 2161, 9752], 1108975⟩,
    ⟨18014437185725441, [0, 10, 13, 15, 19, 22, 24, 32, 35, 54], 648, [9, 1, 4, 0, 14, 0, 84, 374, 1717, 7834], 541968⟩,
    ⟨18014437202010257, [0, 4, 7, 13, 16, 22, 25, 32, 35, 54], 324, [8, 1, 2, 0, 10, 0, 64, 276, 1296, 6050], 1166433⟩
]
def len : Nat := 10
def caps := cases.foldl (fun a o => a+o.number * o.cap^2) 0
theorem geom : ordered (cases.map CaseInfo.id) = true ∧
    cases.all (fun o => valid len o && okFact len o.facts) = true ∧
    (cases.map CaseInfo.number).sum = 16200 ∧ cases.length = 25 ∧
    (cases.map CaseInfo.id).head?=some 40151520714753 ∧ (cases.map CaseInfo.id).getLast?=some 18014437202010257 := by decide +kernel
#print axioms geom
theorem upper : cases.all (fun o => score len o.cap o.facts) = true ∧
    caps = 4338482535000180 := by decide +kernel
#print axioms upper
end R2456.DecOrbitsB
