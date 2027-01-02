namespace R2456.DecOrbitsC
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
    ⟨18014437202272769, [0, 9, 13, 16, 18, 22, 25, 32, 35, 54], 324, [8, 1, 2, 0, 10, 0, 64, 276, 1296, 6050], 1166433⟩,
    ⟨18019453705125889, [0, 18, 21, 24, 32, 35, 36, 39, 42, 54], 648, [10, 3, 0, 2, 4, 20, 152, 565, 2446, 11047], 964747⟩,
    ⟨18059478486556961, [0, 5, 8, 13, 16, 18, 40, 43, 45, 54], 648, [10, 2, 1, 6, 13, 6, 105, 475, 2153, 9800], 445102⟩,
    ⟨18059478523970337, [0, 5, 8, 9, 22, 25, 40, 43, 45, 54], 648, [10, 2, 1, 4, 13, 12, 111, 503, 2244, 9952], 414978⟩,
    ⟨18084943616279555, [0, 1, 10, 19, 28, 32, 35, 37, 46, 54], 324, [10, 3, 0, 5, 4, 17, 125, 517, 2251, 10190], 1034369⟩,
    ⟨18084943619956753, [0, 4, 13, 22, 28, 32, 35, 37, 46, 54], 324, [9, 2, 0, 0, 8, 12, 117, 424, 1940, 8749], 961009⟩,
    ⟨18085047500802313, [0, 3, 8, 11, 19, 30, 32, 38, 46, 54], 1296, [10, 1, 5, 0, 25, 0, 109, 499, 2278, 10083], 158091⟩,
    ⟨18085047533836545, [0, 8, 11, 12, 25, 30, 32, 38, 46, 54], 1296, [10, 1, 3, 0, 31, 0, 115, 519, 2377, 10319], 113694⟩,
    ⟨18091407277309985, [0, 5, 14, 22, 33, 35, 41, 42, 46, 54], 1296, [10, 1, 5, 0, 25, 0, 111, 501, 2244, 9995], 158242⟩,
    ⟨18155449799936003, [0, 1, 11, 20, 28, 32, 35, 38, 47, 54], 324, [10, 2, 3, 0, 7, 16, 142, 553, 2351, 10812], 459669⟩,
    ⟨18304811850006797, [0, 2, 3, 8, 29, 32, 37, 43, 48, 54], 1296, [10, 1, 7, 0, 19, 0, 103, 485, 2174, 9750], 207444⟩,
    ⟨18304815608103273, [0, 3, 5, 6, 8, 33, 37, 43, 48, 54], 1296, [10, 2, 2, 5, 12, 9, 98, 468, 2183, 9685], 472799⟩,
    ⟨18445411363587337, [0, 3, 8, 10, 20, 32, 43, 47, 48, 54], 1296, [10, 1, 4, 0, 24, 0, 128, 518, 2300, 10390], 130989⟩,
    ⟨18445411365748993, [0, 8, 16, 20, 21, 32, 43, 47, 48, 54], 1296, [10, 1, 4, 0, 24, 0, 128, 517, 2310, 10374], 130987⟩,
    ⟨18578488777245699, [0, 1, 10, 19, 31, 32, 35, 40, 49, 54], 324, [10, 3, 0, 4, 4, 18, 138, 528, 2272, 10408], 1006677⟩,
    ⟨18578488810340481, [0, 7, 16, 25, 31, 32, 35, 40, 49, 54], 648, [9, 2, 0, 2, 8, 10, 104, 388, 1790, 8309], 979782⟩,
    ⟨18579551948915457, [0, 8, 9, 14, 25, 27, 32, 41, 49, 54], 1296, [10, 1, 7, 0, 19, 0, 106, 468, 2155, 9868], 207619⟩,
    ⟨18579581846470753, [0, 5, 6, 14, 15, 19, 35, 41, 49, 54], 1296, [10, 1, 6, 0, 22, 0, 110, 486, 2190, 9841], 182402⟩,
    ⟨18595043732488737, [0, 5, 9, 17, 22, 35, 36, 44, 49, 54], 1296, [10, 1, 6, 0, 22, 0, 108, 479, 2214, 9973], 182221⟩,
    ⟨20552679084261377, [0, 31, 32, 34, 35, 39, 42, 48, 51, 54], 162, [10, 2, 3, 0, 7, 16, 142, 553, 2367, 10748], 459673⟩,
    ⟨20557568904528233, [0, 3, 5, 6, 8, 40, 43, 48, 51, 54], 648, [10, 2, 2, 4, 10, 10, 117, 489, 2190, 10006], 453822⟩,
    ⟨20557617222909953, [0, 30, 32, 33, 35, 40, 43, 48, 51, 54], 324, [10, 2, 3, 4, 7, 12, 106, 469, 2159, 9872], 495944⟩,
    ⟨20587912848474113, [0, 32, 35, 36, 39, 42, 45, 48, 51, 54], 162, [10, 3, 0, 3, 4, 19, 142, 553, 2367, 10748], 982337⟩,
    ⟨20905190672564225, [0, 32, 35, 37, 40, 42, 46, 49, 51, 54], 324, [10, 2, 3, 2, 7, 14, 125, 517, 2255, 10182], 472059⟩,
    ⟨23090901676982273, [0, 31, 32, 34, 35, 40, 43, 49, 52, 54], 162, [10, 3, 0, 7, 4, 15, 106, 481, 2139, 9732], 1109589⟩
]
def len : Nat := 10
def caps := cases.foldl (fun a o => a+o.number * o.cap^2) 0
theorem geom : ordered (cases.map CaseInfo.id) = true ∧
    cases.all (fun o => valid len o && okFact len o.facts) = true ∧
    (cases.map CaseInfo.number).sum = 18954 ∧ cases.length = 25 ∧
    (cases.map CaseInfo.id).head?=some 18014437202272769 ∧ (cases.map CaseInfo.id).getLast?=some 23090901676982273 := by decide +kernel
#print axioms geom
theorem upper : cases.all (fun o => score len o.cap o.facts) = true ∧
    caps = 4237576151375574 := by decide +kernel
#print axioms upper
end R2456.DecOrbitsC
