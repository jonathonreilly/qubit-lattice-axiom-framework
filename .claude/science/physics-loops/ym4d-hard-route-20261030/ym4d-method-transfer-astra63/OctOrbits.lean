namespace R2456.OctOrbits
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
    ⟨13851, [0, 1, 3, 4, 9, 10, 12, 13], 81, [8, 1, 6, 0, 10, 0, 52, 294, 1518, 6848], 3278705⟩,
    ⟨275595, [0, 1, 3, 7, 10, 12, 13, 18], 324, [8, 1, 6, 0, 10, 0, 50, 303, 1506, 6855], 3275941⟩,
    ⟨299225, [0, 3, 4, 6, 7, 12, 15, 18], 324, [8, 2, 1, 5, 5, 5, 51, 298, 1514, 6847], 3211405⟩,
    ⟨2437251, [0, 1, 7, 12, 13, 16, 18, 21], 162, [7, 1, 2, 0, 12, 0, 39, 220, 1162, 5173], 3762308⟩,
    ⟨9800057921, [0, 6, 10, 16, 21, 27, 30, 33], 648, [8, 2, 1, 3, 5, 7, 73, 325, 1517, 7147], 2694602⟩,
    ⟨9816842241, [0, 13, 16, 21, 24, 27, 30, 33], 648, [8, 2, 1, 2, 5, 8, 82, 333, 1560, 7394], 2524749⟩,
    ⟨5016523965505, [0, 6, 10, 16, 21, 36, 39, 42], 648, [8, 2, 1, 0, 5, 10, 98, 364, 1663, 7834], 2356494⟩,
    ⟨19859966672897, [0, 14, 17, 22, 25, 36, 41, 44], 648, [8, 1, 4, 0, 12, 0, 73, 328, 1512, 7108], 2287201⟩,
    ⟨35272419254273, [0, 13, 16, 18, 31, 34, 36, 45], 324, [8, 2, 0, 2, 8, 10, 74, 350, 1616, 7330], 1870160⟩,
    ⟨45080111292417, [0, 13, 16, 18, 27, 40, 43, 45], 81, [8, 2, 0, 4, 8, 4, 72, 324, 1524, 7152], 2244985⟩,
    ⟨282042181165057, [0, 13, 16, 18, 28, 34, 39, 48], 324, [8, 2, 0, 1, 8, 9, 90, 365, 1673, 7662], 1771747⟩,
    ⟨565183474843905, [0, 8, 14, 22, 27, 35, 41, 49], 324, [8, 1, 3, 0, 13, 0, 82, 333, 1569, 7364], 1836140⟩,
    ⟨580615187595297, [0, 5, 17, 25, 32, 36, 44, 49], 324, [8, 1, 2, 0, 16, 0, 84, 340, 1618, 7472], 1459178⟩,
    ⟨18014398644035873, [0, 5, 8, 13, 16, 18, 27, 54], 324, [8, 2, 0, 4, 8, 4, 72, 328, 1516, 7136], 2245563⟩,
    ⟨18014437166289027, [0, 1, 7, 12, 21, 32, 35, 54], 648, [8, 2, 0, 2, 8, 10, 75, 344, 1632, 7354], 1872241⟩,
    ⟨18014437166351369, [0, 3, 10, 16, 21, 32, 35, 54], 648, [7, 1, 1, 0, 11, 0, 53, 240, 1155, 5350], 2760928⟩,
    ⟨18049709583106049, [0, 31, 32, 34, 35, 36, 45, 54], 81, [8, 2, 0, 0, 8, 16, 72, 392, 1696, 7616], 1674684⟩,
    ⟨18296479345016833, [0, 28, 32, 34, 35, 39, 48, 54], 162, [8, 2, 0, 0, 8, 8, 104, 384, 1728, 8096], 1732024⟩,
    ⟨18579581850107937, [0, 5, 14, 22, 35, 41, 49, 54], 1296, [8, 1, 4, 0, 12, 0, 73, 326, 1516, 7130], 2287060⟩,
    ⟨9223952583322779681, [0, 5, 14, 25, 32, 44, 49, 63], 1296, [8, 1, 2, 0, 18, 0, 74, 350, 1611, 7361], 1500192⟩,
    ⟨9512745905137123345, [0, 4, 22, 25, 44, 50, 58, 63], 648, [8, 1, 3, 0, 15, 0, 74, 339, 1559, 7208], 1882034⟩,
    ⟨11827578521381838849, [0, 13, 16, 50, 53, 58, 61, 63], 324, [8, 1, 2, 0, 18, 0, 74, 350, 1616, 7330], 1500205⟩,
    ⟨295728869600170869249, [0, 9, 25, 27, 36, 52, 59, 68], 162, [8, 1, 4, 0, 12, 0, 72, 324, 1524, 7152], 2285362⟩
]
def len : Nat := 8
def caps := cases.foldl (fun a o => a+o.number * o.cap^2) 0
theorem geom : ordered (cases.map CaseInfo.id) = true ∧
    cases.all (fun o => valid len o && okFact len o.facts) = true ∧
    (cases.map CaseInfo.number).sum = 10449 ∧ cases.length = 23 ∧
    (cases.map CaseInfo.id).head?=some 13851 ∧ (cases.map CaseInfo.id).getLast?=some 295728869600170869249 := by decide +kernel
#print axioms geom
theorem upper : cases.all (fun o => score len o.cap o.facts) = true ∧
    caps = 53271088221029094 := by decide +kernel
#print axioms upper
end R2456.OctOrbits
