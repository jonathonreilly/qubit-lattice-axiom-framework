import Pencil

/- The small witness of section 7.4. It contains seven child rows, five
   first-visit rows, two mass bounds, and six classes at the root. -/
namespace ShortEdge
open PlanarEdge PlanarProfile

set_option Elab.async false
set_option maxHeartbeats 0
set_option maxRecDepth 32768

def localQ (v : Nat) := q v 100000
def x := localQ 12930
def d2 := localQ 13034
def c2 := localQ 1677
def d4 := localQ 13138
def c4 := localQ 1692
def beta := q 25859 50000
def sc (n : Nat) := n*1000000
def priceScale (n : Nat) := n*10000
def tab (v : Array (Array Nat)) := v.map (fun r => r.map sc)
def a : PlanarProfile.Data :=
  ⟨25859,50000,0,1,tab #[#[1324,192,53],#[190,56,26]], #[0,sc 41],
   #[sc 2939,0,sc 168],#[0,sc 3015,sc 3015],tab #[#[0,0,0],#[0,0,0],#[0,0,0]],
   tab #[#[0,2591,2898],#[2597,2895,3015],#[2959,3015,3015]]⟩
def source : SourceFirst.Witness :=
  ⟨a,1,#[143916,103522,81187].map (fun v => v*100000),
   #[12930,13060,13081,13160,13239].map priceScale,#[],0⟩
def cp : Prices :=
  ⟨priceScale 12930,priceScale 13034,priceScale 1677,priceScale 13138,
    priceScale 1692,priceScale 13138,priceScale 1692⟩
def w : Pencil.Witness := ⟨source,cp,#[12503,12368,12369,12370].map priceScale,
  #[101156,101141,101145].map priceScale,24⟩

def lower : Bool :=
  let ub := (1489 : Q)
  let ud := (1477 : Q)
  let uf := (206 : Q)
  le 1324 (10000*d4+2*c4*(ub+ud-2*1324)) && le 192 (x*ub) &&
  le 53 (2*c4*(ub+uf-2*53)) && le 190 (x*ud) &&
  le 56 (d4*41+c4*(ub+ud+uf-3*56)) && le 26 (x*uf) &&
  le 41 (2*d2*56+c2*(ud+uf-2*41))

def visits : Bool :=
  let n := fun (t : Int) => q ([1841,600,149][t.natAbs]?.getD 0) 1
  let p := fun (t : Int) => q ([10000,1605,278][t.natAbs]?.getD 0) 1
  (List.range 3).all fun i =>
    let t : Int := i
    let n1 := n (t-1)+n (t+1)
    let p1 := p (t-1)+p (t+1)
    le (n t) (c4*(2*n t+4*n1+n (t-2)+n (t+2))+(d2+2*c2)*p t+c2*p1) &&
    (i==0 || le (p t) ((2*d4+4*c4)*n t+2*c4*n1+d2*p1))

def masses : Bool :=
  let nn := 12*c4
  let nh := 2*d4+8*c4
  let hn := d2+4*c2
  let hh := 2*d2
  let det := (1-nn)*(1-hh)-nh*hn
  let v := q 1761 10000
  let u := q 328 10000
  let m := q 492 10000
  let hit := d4*((1+sq v+2*u*m)*1841+2*v*(u+m)*600+2*u*m*149)/10000
  let H := q 2939 10000
  let B := q 168 10000
  let W := 1+H*(H+4*B)
  lt nn 1 && lt hh 1 && lt (nh*hn) ((1-nn)*(1-hh)) &&
  lt (q 25249 1000000) hit && le (v+2*u) H && le (q 82 10000) B &&
  lt (d4*((1+4*x)*(1-hh)+2*x*hn)) (q 3018 10000*det) &&
  lt (d4*hn) (q 508 10000*det) &&
  lt (q 15865 10000*det) ((1+4*x)*nh+2*x*(1-nn)) &&
  lt (q 15607 10000*det) (1-nn) &&
  lt (q 400 10000) (q 25249 1000000*q 15865 10000) &&
  lt (q 394 10000) (q 25249 1000000*q 15607 10000) &&
  lt (q 3018 10000*W) (H+q 400 10000) && lt (q 508 10000*W) (B+q 394 10000)

theorem entry : (SourceFirst.priceCheck source && Pencil.shape w) = true := by decide +kernel
theorem child : (lower && visits && masses) = true := by decide +kernel
theorem rootRows : (Pencil.farOK w && (List.range 3).all (Pencil.shortRow w)) = true := by decide +kernel
theorem edge : Pencil.outer w = true := by decide +kernel

#print axioms entry
#print axioms child
#print axioms rootRows
#print axioms edge
end ShortEdge
