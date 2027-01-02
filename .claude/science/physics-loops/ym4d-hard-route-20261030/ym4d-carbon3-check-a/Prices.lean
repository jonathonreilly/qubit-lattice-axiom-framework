import LeafBounds
import Square

namespace SquareCheck
open CarbonCheckA

def price8 : Prices := ⟨1230000000,
  #[1230000000,1233490309,1236995759,1240516448,1244052477],
  #[0,151483070,151999386,152519676,153044016]⟩
def price12 : Prices := ⟨1250000000,
  #[1250000000,1253725627,1257468231,1261227928,1265004836],
  #[0,156458608,157021857,157589721,158162293]⟩

def susceptibility (m : Nat) (D E : Rat) :=
  (1 + 7/90 * ((m : Rat)*D+E))/(1-(m : Rat)*D/4-E)

def coversPrices (b : Rat) (p : Prices) : Bool := Id.run do
  let x := b/4
  let D := leaf b
  let ds := b^2*(b+3/4)^2/96
  if x*(P : Rat) > (p.x : Rat) then return false
  for m in [:5] do
    let h := m-1
    let e := b^2*(h : Rat)*D/(4*(1-(h : Rat)*D))
    let g := 1-(m : Rat)*x^2
    let d := min (x*susceptibility m D 0) (x/g)
    let c := if m == 0 then 0 else min (x^2*susceptibility h D 0*susceptibility 1 ds e) (x^2/g)
    if g ≤ 0 || d*(P : Rat) > (p.d[m]! : Rat) || c*(P : Rat) > (p.c[m]! : Rat) then return false
  return true

theorem caps8 : coversPrices (123/250) price8 = true := by decide +kernel
theorem caps12 : coversPrices (1/2) price12 = true := by decide +kernel
#print axioms caps8
#print axioms caps12
end SquareCheck
