namespace R2456.DecOrbitsA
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
    ⟨2462929, [0, 4, 6, 7, 10, 12, 15, 16, 18, 21], 324, [9, 1, 8, 0, 8, 0, 53, 348, 1672, 7321], 770756⟩,
    ⟨4825809, [0, 4, 6, 7, 9, 13, 15, 16, 19, 22], 324, [8, 1, 4, 0, 8, 0, 49, 256, 1281, 5737], 1374906⟩,
    ⟨6041961509, [0, 2, 5, 10, 16, 21, 27, 29, 30, 32], 1296, [10, 1, 7, 0, 21, 0, 99, 465, 2184, 9677], 210262⟩,
    ⟨9797936155, [0, 1, 3, 4, 10, 13, 15, 27, 30, 33], 648, [10, 2, 4, 3, 8, 11, 106, 469, 2175, 9860], 534109⟩,
    ⟨9798004881, [0, 4, 7, 12, 13, 15, 16, 27, 30, 33], 648, [10, 2, 4, 2, 8, 12, 117, 483, 2207, 10078], 523021⟩,
    ⟨9798157017, [0, 3, 4, 6, 7, 9, 18, 27, 30, 33], 324, [10, 3, 0, 7, 4, 15, 102, 477, 2195, 9896], 1108238⟩,
    ⟨9798267393, [0, 9, 12, 13, 15, 16, 18, 27, 30, 33], 648, [10, 3, 0, 6, 4, 16, 116, 485, 2206, 10095], 1068784⟩,
    ⟨9800097811, [0, 1, 4, 13, 15, 16, 21, 27, 30, 33], 1296, [10, 2, 3, 2, 13, 12, 109, 494, 2274, 10179], 483802⟩,
    ⟨9804809217, [0, 10, 15, 16, 19, 21, 22, 27, 30, 33], 648, [10, 2, 3, 3, 13, 11, 101, 478, 2213, 9882], 494340⟩,
    ⟨13422108773, [0, 2, 5, 6, 13, 16, 18, 29, 32, 33], 1296, [9, 1, 4, 0, 14, 0, 84, 375, 1728, 7878], 541983⟩,
    ⟨13438878757, [0, 2, 5, 10, 16, 18, 24, 29, 32, 33], 1296, [10, 1, 7, 0, 19, 0, 106, 473, 2167, 9804], 207643⟩,
    ⟨38789186481, [0, 4, 5, 7, 8, 9, 18, 27, 32, 35], 324, [10, 2, 3, 4, 7, 12, 102, 489, 2143, 9852], 495440⟩,
    ⟨38791025059, [0, 1, 5, 7, 8, 12, 21, 27, 32, 35], 648, [10, 2, 3, 2, 7, 14, 125, 509, 2251, 10286], 471998⟩,
    ⟨3092381190153, [0, 3, 11, 14, 19, 22, 36, 38, 39, 41], 648, [10, 1, 6, 0, 20, 0, 118, 487, 2193, 9991], 179985⟩,
    ⟨5016543297563, [0, 1, 3, 4, 19, 22, 24, 36, 39, 42], 648, [10, 2, 4, 2, 8, 12, 116, 485, 2215, 10077], 522883⟩,
    ⟨5026320031745, [0, 13, 16, 18, 27, 30, 33, 36, 39, 42], 648, [10, 3, 0, 5, 4, 17, 124, 516, 2241, 10235], 1034049⟩,
    ⟨5026357445121, [0, 9, 22, 25, 27, 30, 33, 36, 39, 42], 324, [10, 3, 0, 7, 4, 15, 104, 479, 2153, 9808], 1108901⟩,
    ⟨5646003281921, [0, 13, 16, 18, 28, 31, 33, 37, 40, 42], 1296, [10, 2, 3, 2, 7, 14, 124, 515, 2240, 10247], 471890⟩,
    ⟨5646040695297, [0, 9, 22, 25, 28, 31, 33, 37, 40, 42], 648, [10, 2, 3, 2, 7, 14, 125, 514, 2234, 10227], 472028⟩,
    ⟨9983786033153, [0, 13, 16, 18, 27, 31, 34, 36, 40, 43], 648, [10, 2, 3, 4, 7, 12, 103, 481, 2154, 9838], 495543⟩,
    ⟨9983823446529, [0, 9, 22, 25, 27, 31, 34, 36, 40, 43], 324, [10, 2, 3, 4, 7, 12, 104, 479, 2153, 9808], 495692⟩,
    ⟨10022306185505, [0, 5, 8, 31, 32, 34, 35, 36, 40, 43], 324, [10, 1, 7, 0, 19, 0, 106, 481, 2139, 9740], 207670⟩,
    ⟨11115375386897, [0, 4, 8, 13, 14, 34, 35, 36, 41, 43], 324, [10, 1, 4, 0, 24, 0, 132, 512, 2272, 10352], 131245⟩,
    ⟨40151503930433, [0, 6, 10, 16, 21, 31, 34, 39, 42, 45], 648, [10, 2, 2, 1, 10, 17, 130, 527, 2380, 10519], 425096⟩,
    ⟨40151506518025, [0, 3, 15, 19, 22, 31, 34, 39, 42, 45], 1296, [10, 2, 2, 2, 10, 14, 128, 519, 2304, 10365], 432142⟩
]
def len : Nat := 10
def caps := cases.foldl (fun a o => a+o.number * o.cap^2) 0
theorem geom : ordered (cases.map CaseInfo.id) = true ∧
    cases.all (fun o => valid len o && okFact len o.facts) = true ∧
    (cases.map CaseInfo.number).sum = 17496 ∧ cases.length = 25 ∧
    (cases.map CaseInfo.id).head?=some 2462929 ∧ (cases.map CaseInfo.id).getLast?=some 40151506518025 := by decide +kernel
#print axioms geom
theorem upper : cases.all (fun o => score len o.cap o.facts) = true ∧
    caps = 5824511825755752 := by decide +kernel
#print axioms upper
end R2456.DecOrbitsA
