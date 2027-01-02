namespace R2456.DecOrbitsF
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
    ⟨5188727415983177985, [0, 8, 17, 25, 35, 36, 44, 49, 59, 62], 1296, [9, 1, 4, 0, 16, 0, 84, 373, 1712, 7871], 548051⟩,
    ⟨5190689941125894657, [0, 9, 12, 15, 40, 43, 48, 51, 59, 62], 648, [10, 2, 2, 2, 10, 12, 136, 524, 2285, 10492], 432266⟩,
    ⟨5193233111521051137, [0, 9, 14, 17, 41, 44, 49, 52, 59, 62], 648, [10, 1, 7, 0, 19, 0, 105, 477, 2150, 9790], 207572⟩,
    ⟨5476422229015150593, [0, 14, 23, 31, 40, 43, 45, 58, 59, 62], 1296, [9, 1, 2, 0, 22, 0, 85, 398, 1830, 8043], 458398⟩,
    ⟨5477505245963649027, [0, 1, 15, 24, 27, 41, 50, 58, 59, 62], 324, [10, 2, 1, 2, 13, 18, 116, 531, 2371, 10160], 394588⟩,
    ⟨5477550325789360145, [0, 4, 40, 41, 43, 45, 50, 58, 59, 62], 648, [10, 2, 1, 4, 13, 12, 112, 487, 2265, 10086], 415015⟩,
    ⟨9223407240554700801, [0, 13, 14, 16, 17, 18, 31, 34, 45, 63], 648, [10, 2, 1, 2, 13, 18, 112, 537, 2356, 10268], 394084⟩,
    ⟨9223952588154617925, [0, 2, 6, 14, 25, 29, 33, 44, 49, 63], 1296, [10, 1, 3, 0, 29, 0, 120, 535, 2372, 10416], 111479⟩,
    ⟨9223955879710171153, [0, 4, 13, 25, 31, 40, 41, 44, 49, 63], 1296, [10, 2, 2, 4, 12, 10, 109, 489, 2204, 9846], 457603⟩,
    ⟨9224515531141300241, [0, 4, 14, 22, 23, 25, 31, 44, 50, 63], 1296, [10, 1, 6, 0, 22, 0, 107, 493, 2207, 9880], 182197⟩,
    ⟨9225079578454679553, [0, 13, 14, 23, 25, 40, 44, 49, 50, 63], 648, [10, 1, 4, 0, 28, 0, 110, 523, 2300, 10215], 135212⟩,
    ⟨9225905330972672073, [0, 3, 6, 14, 17, 31, 34, 48, 51, 63], 648, [10, 2, 2, 0, 10, 14, 152, 565, 2450, 11031], 421590⟩,
    ⟨9228438625090421025, [0, 5, 8, 14, 17, 32, 35, 49, 52, 63], 648, [10, 1, 7, 0, 19, 0, 104, 477, 2156, 9820], 207490⟩,
    ⟨9241966981966479617, [0, 8, 14, 25, 27, 32, 44, 49, 54, 63], 648, [10, 1, 6, 0, 24, 0, 101, 470, 2220, 9938], 184700⟩,
    ⟨9367560376817942533, [0, 2, 17, 22, 35, 39, 41, 46, 57, 63], 324, [10, 1, 1, 0, 41, 0, 96, 585, 2401, 10552], 77066⟩,
    ⟨9371993024122454281, [0, 3, 8, 17, 22, 29, 41, 52, 57, 63], 1296, [10, 1, 4, 0, 28, 0, 112, 518, 2300, 10115], 135335⟩,
    ⟨9371993059019063301, [0, 2, 17, 22, 30, 35, 41, 52, 57, 63], 1296, [10, 1, 3, 0, 33, 0, 106, 527, 2355, 10202], 115727⟩,
    ⟨9511637614567301121, [0, 13, 16, 17, 18, 23, 34, 45, 58, 63], 1296, [10, 2, 0, 3, 16, 15, 112, 538, 2352, 10287], 367104⟩,
    ⟨9512182961630347297, [0, 5, 23, 25, 31, 32, 44, 49, 58, 63], 1296, [10, 1, 5, 0, 23, 0, 116, 510, 2260, 10136], 155758⟩,
    ⟨9512745905099710993, [0, 4, 9, 13, 16, 18, 44, 50, 58, 63], 1296, [9, 1, 4, 0, 16, 0, 83, 374, 1714, 7903], 547897⟩,
    ⟨9512745905101481097, [0, 3, 7, 10, 13, 21, 44, 50, 58, 63], 1296, [10, 1, 5, 0, 23, 0, 117, 507, 2250, 10149], 155820⟩,
    ⟨9512745905101549571, [0, 1, 12, 13, 16, 21, 44, 50, 58, 63], 648, [10, 1, 4, 0, 32, 0, 98, 501, 2306, 10011], 139810⟩,
    ⟨9512745905116155979, [0, 1, 3, 6, 12, 24, 44, 50, 58, 63], 1296, [10, 2, 0, 4, 18, 10, 110, 521, 2318, 10186], 380726⟩,
    ⟨9512745905118249161, [0, 3, 6, 7, 21, 24, 44, 50, 58, 63], 1296, [10, 2, 1, 4, 13, 10, 117, 509, 2254, 10119], 414342⟩,
    ⟨9512745905133486161, [0, 4, 6, 15, 19, 25, 44, 50, 58, 63], 1296, [10, 1, 6, 0, 22, 0, 109, 490, 2204, 9825], 182342⟩
]
def len : Nat := 10
def caps := cases.foldl (fun a o => a+o.number * o.cap^2) 0
theorem geom : ordered (cases.map CaseInfo.id) = true ∧
    cases.all (fun o => valid len o && okFact len o.facts) = true ∧
    (cases.map CaseInfo.number).sum = 24624 ∧ cases.length = 25 ∧
    (cases.map CaseInfo.id).head?=some 5188727415983177985 ∧ (cases.map CaseInfo.id).getLast?=some 9512745905133486161 := by decide +kernel
#print axioms geom
theorem upper : cases.all (fun o => score len o.cap o.facts) = true ∧
    caps = 2716563874595976 := by decide +kernel
#print axioms upper
end R2456.DecOrbitsF
