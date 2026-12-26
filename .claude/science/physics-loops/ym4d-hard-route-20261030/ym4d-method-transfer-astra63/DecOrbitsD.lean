namespace R2456.DecOrbitsD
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
    ⟨23126135441195009, [0, 32, 35, 36, 40, 43, 45, 49, 52, 54], 162, [10, 2, 3, 4, 7, 12, 106, 481, 2139, 9732], 496036⟩,
    ⟨36099303207406209, [0, 7, 9, 11, 16, 20, 22, 37, 46, 55], 648, [10, 2, 2, 0, 10, 16, 146, 556, 2434, 10886], 421209⟩,
    ⟨36169809385501833, [0, 3, 7, 10, 12, 13, 18, 38, 47, 55], 1296, [10, 1, 7, 0, 21, 0, 97, 472, 2179, 9706], 210123⟩,
    ⟨36169809387356873, [0, 3, 6, 7, 9, 15, 21, 38, 47, 55], 1296, [10, 2, 2, 5, 12, 9, 99, 470, 2178, 9643], 472982⟩,
    ⟨36169809387663489, [0, 7, 12, 13, 16, 18, 21, 38, 47, 55], 1296, [9, 1, 3, 0, 19, 0, 86, 385, 1789, 7950], 502190⟩,
    ⟨36310838932744193, [0, 11, 13, 16, 18, 20, 34, 39, 48, 55], 1296, [10, 2, 1, 1, 13, 13, 145, 559, 2444, 10907], 388450⟩,
    ⟨36314755942582345, [0, 3, 6, 11, 20, 34, 36, 42, 48, 55], 1296, [10, 2, 2, 0, 12, 14, 146, 559, 2450, 10867], 425469⟩,
    ⟨54184246551515265, [0, 7, 12, 21, 32, 35, 38, 47, 54, 55], 648, [10, 2, 1, 2, 13, 18, 113, 531, 2362, 10304], 394180⟩,
    ⟨54325276096595969, [0, 11, 20, 32, 34, 35, 39, 48, 54, 55], 324, [10, 2, 1, 0, 13, 16, 144, 581, 2521, 11054], 384223⟩,
    ⟨144115196802172229, [0, 2, 6, 8, 10, 16, 21, 27, 33, 57], 648, [10, 2, 2, 5, 10, 13, 93, 452, 2198, 9605], 470811⟩,
    ⟨144115196818956549, [0, 2, 8, 13, 16, 21, 24, 27, 33, 57], 1296, [10, 2, 2, 3, 10, 15, 110, 493, 2276, 10096], 441751⟩,
    ⟨144115223006883841, [0, 12, 13, 16, 18, 19, 25, 29, 35, 57], 1296, [9, 1, 3, 0, 21, 0, 72, 367, 1792, 7753], 505646⟩,
    ⟨144120239499018241, [0, 15, 19, 22, 29, 35, 36, 39, 42, 57], 1296, [10, 2, 2, 2, 12, 12, 128, 517, 2306, 10394], 435916⟩,
    ⟨144120239511053313, [0, 10, 13, 24, 29, 35, 36, 39, 42, 57], 648, [10, 2, 2, 0, 12, 14, 145, 560, 2448, 10891], 425349⟩,
    ⟨144185866061879813, [0, 2, 9, 11, 12, 22, 35, 38, 46, 57], 648, [10, 1, 4, 0, 28, 0, 112, 516, 2288, 10191], 135326⟩,
    ⟨144188408682528773, [0, 2, 14, 22, 35, 36, 39, 41, 46, 57], 648, [10, 1, 2, 0, 34, 0, 114, 550, 2402, 10515], 92998⟩,
    ⟨144203733125956101, [0, 2, 9, 17, 22, 35, 39, 44, 46, 57], 1296, [10, 1, 3, 0, 31, 0, 112, 541, 2338, 10309], 113560⟩,
    ⟨144401182163468353, [0, 6, 28, 29, 34, 35, 36, 42, 48, 57], 324, [10, 2, 2, 0, 10, 18, 138, 562, 2414, 10712], 420694⟩,
    ⟨144405596584878341, [0, 2, 8, 13, 16, 18, 37, 43, 48, 57], 1296, [10, 2, 1, 3, 13, 15, 112, 517, 2304, 10115], 403397⟩,
    ⟨144405596622291717, [0, 2, 8, 9, 22, 25, 37, 43, 48, 57], 1296, [10, 2, 1, 2, 13, 14, 130, 536, 2385, 10433], 394526⟩,
    ⟨162129591436124225, [0, 6, 13, 16, 21, 24, 29, 32, 54, 57], 648, [9, 1, 5, 0, 11, 0, 87, 374, 1662, 7877], 591128⟩,
    ⟨162200234535950341, [0, 2, 11, 12, 25, 32, 38, 46, 54, 57], 1296, [10, 1, 4, 0, 28, 0, 113, 507, 2314, 10189], 135369⟩,
    ⟨162218101600026629, [0, 2, 17, 25, 32, 39, 44, 46, 54, 57], 1296, [10, 1, 4, 0, 26, 0, 119, 524, 2300, 10232], 133107⟩,
    ⟨162767303329448045, [0, 2, 3, 5, 6, 42, 46, 49, 54, 57], 648, [10, 2, 2, 5, 10, 9, 104, 483, 2170, 9734], 468747⟩,
    ⟨166650783801147397, [0, 2, 17, 25, 30, 32, 44, 52, 54, 57], 648, [10, 1, 6, 0, 24, 0, 102, 486, 2205, 9727], 184840⟩
]
def len : Nat := 10
def caps := cases.foldl (fun a o => a+o.number * o.cap^2) 0
theorem geom : ordered (cases.map CaseInfo.id) = true ∧
    cases.all (fun o => valid len o && okFact len o.facts) = true ∧
    (cases.map CaseInfo.number).sum = 23490 ∧ cases.length = 25 ∧
    (cases.map CaseInfo.id).head?=some 23126135441195009 ∧ (cases.map CaseInfo.id).getLast?=some 166650783801147397 := by decide +kernel
#print axioms geom
theorem upper : cases.all (fun o => score len o.cap o.facts) = true ∧
    caps = 3440723341882932 := by decide +kernel
#print axioms upper
end R2456.DecOrbitsD
