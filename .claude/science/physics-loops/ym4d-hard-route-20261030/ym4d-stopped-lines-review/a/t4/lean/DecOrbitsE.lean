namespace R2456.DecOrbitsE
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
    ⟨289358475082171459, [0, 1, 6, 10, 15, 16, 18, 41, 50, 58], 1296, [10, 1, 7, 0, 21, 0, 98, 474, 2177, 9650], 210215⟩,
    ⟨307372912246260353, [0, 7, 9, 18, 32, 35, 41, 50, 54, 58], 324, [10, 2, 1, 6, 13, 6, 106, 469, 2155, 9858], 445220⟩,
    ⟨307372912262807555, [0, 1, 15, 24, 32, 35, 41, 50, 54, 58], 648, [10, 2, 1, 4, 13, 12, 111, 503, 2244, 9968], 414978⟩,
    ⟨308501011452936193, [0, 14, 23, 28, 32, 35, 42, 51, 54, 58], 648, [10, 2, 1, 2, 13, 10, 145, 539, 2378, 10784], 394666⟩,
    ⟨648523371487170561, [0, 12, 19, 25, 33, 36, 39, 42, 56, 59], 648, [10, 2, 2, 4, 12, 10, 108, 480, 2210, 9969], 457375⟩,
    ⟨648563427393995777, [0, 10, 16, 21, 30, 40, 43, 45, 56, 59], 648, [10, 1, 6, 0, 24, 0, 102, 466, 2226, 9906], 184764⟩,
    ⟨648563427425914881, [0, 12, 19, 25, 30, 40, 43, 45, 56, 59], 648, [10, 1, 5, 0, 23, 0, 120, 499, 2240, 10111], 156011⟩,
    ⟨648808754986419201, [0, 10, 16, 21, 27, 37, 43, 48, 56, 59], 648, [10, 1, 7, 0, 19, 0, 105, 475, 2153, 9800], 207564⟩,
    ⟨648808755018338305, [0, 12, 19, 25, 27, 37, 43, 48, 56, 59], 648, [10, 1, 5, 0, 25, 0, 111, 503, 2244, 9952], 158249⟩,
    ⟨649083495888470533, [0, 2, 9, 14, 25, 29, 41, 49, 56, 59], 1296, [10, 2, 2, 3, 12, 11, 121, 496, 2235, 10119], 445581⟩,
    ⟨649098957770850309, [0, 2, 17, 25, 29, 36, 44, 49, 56, 59], 1296, [10, 2, 1, 3, 13, 11, 129, 518, 2290, 10372], 403262⟩,
    ⟨649156063085498889, [0, 3, 9, 12, 15, 42, 46, 49, 56, 59], 648, [10, 2, 2, 5, 10, 9, 105, 477, 2150, 9789], 468854⟩,
    ⟨649156063085797441, [0, 6, 13, 16, 18, 42, 46, 49, 56, 59], 1296, [9, 1, 2, 0, 18, 0, 100, 403, 1808, 8278], 449769⟩,
    ⟨649156063102567425, [0, 10, 16, 18, 24, 42, 46, 49, 56, 59], 1296, [10, 1, 5, 0, 21, 0, 125, 511, 2239, 10251], 153548⟩,
    ⟨649156063104598025, [0, 3, 18, 21, 24, 42, 46, 49, 56, 59], 648, [10, 2, 2, 3, 10, 11, 125, 512, 2241, 10238], 441382⟩,
    ⟨649156063119573505, [0, 9, 15, 19, 25, 42, 46, 49, 56, 59], 1296, [10, 1, 7, 0, 19, 0, 104, 478, 2153, 9819], 207494⟩,
    ⟨649156063123210817, [0, 6, 9, 22, 25, 42, 46, 49, 56, 59], 1296, [9, 1, 3, 0, 19, 0, 85, 379, 1776, 7988], 501980⟩,
    ⟨1315056107751735809, [0, 9, 22, 25, 36, 39, 42, 54, 57, 60], 324, [10, 3, 0, 4, 4, 18, 136, 524, 2284, 10502], 1006068⟩,
    ⟨2594128361060040705, [0, 22, 23, 25, 26, 41, 44, 45, 58, 61], 324, [10, 1, 3, 0, 31, 0, 112, 537, 2357, 10266], 113549⟩,
    ⟨5188191850707813009, [0, 4, 7, 9, 18, 40, 43, 45, 59, 62], 648, [10, 2, 1, 6, 13, 6, 104, 477, 2156, 9820], 444954⟩,
    ⟨5188191850709651587, [0, 1, 7, 12, 21, 40, 43, 45, 59, 62], 1296, [10, 2, 1, 3, 13, 15, 113, 505, 2326, 10184], 403461⟩,
    ⟨5188710822511181953, [0, 7, 16, 25, 27, 31, 40, 49, 59, 62], 162, [8, 1, 0, 0, 16, 0, 74, 264, 1376, 6358], 1002969⟩,
    ⟨5188711954100798209, [0, 8, 9, 14, 25, 35, 41, 49, 59, 62], 1296, [9, 1, 3, 0, 19, 0, 89, 363, 1773, 8062], 502468⟩,
    ⟨5188718602677126147, [0, 1, 10, 19, 34, 36, 43, 49, 59, 62], 1296, [10, 2, 2, 2, 12, 12, 130, 514, 2289, 10380], 436170⟩,
    ⟨5188718602710220929, [0, 7, 16, 25, 34, 36, 43, 49, 59, 62], 1296, [9, 1, 4, 0, 16, 0, 84, 369, 1718, 7879], 548018⟩
]
def len : Nat := 10
def caps := cases.foldl (fun a o => a+o.number * o.cap^2) 0
theorem geom : ordered (cases.map CaseInfo.id) = true ∧
    cases.all (fun o => valid len o && okFact len o.facts) = true ∧
    (cases.map CaseInfo.number).sum = 21870 ∧ cases.length = 25 ∧
    (cases.map CaseInfo.id).head?=some 289358475082171459 ∧ (cases.map CaseInfo.id).getLast?=some 5188718602710220929 := by decide +kernel
#print axioms geom
theorem upper : cases.all (fun o => score len o.cap o.facts) = true ∧
    caps = 3760787522620062 := by decide +kernel
#print axioms upper
end R2456.DecOrbitsE
