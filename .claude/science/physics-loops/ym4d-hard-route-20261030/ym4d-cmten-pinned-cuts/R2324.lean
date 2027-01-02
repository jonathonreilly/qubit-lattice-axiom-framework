import Std

namespace R2324

-- Four sites in each sheet. Edges leaving layer 3 and layer 1 can change sheet.
def endpoint (cuts0 cuts1 : Bool) (v : Nat) : Nat :=
  let t := v % 4
  let s := v / 4
  let exchange := (t == 3 && cuts0) || (t == 1 && cuts1)
  4 * (if exchange then 1 - s else s) + (t + 1) % 4

def spin (bits vertex : Nat) : Nat := (bits / 2 ^ vertex) % 2

def weight (cuts0 cuts1 : Bool) (bits : Nat) : Nat :=
  ((List.range 8).map fun v =>
    if spin bits v == spin bits (endpoint cuts0 cuts1 v) then 3 else 1).prod

def z (cuts0 cuts1 : Bool) : Nat :=
  ((List.range 256).map (weight cuts0 cuts1)).sum

-- Integer numerators, before dividing by the common 4^8. The one-step
-- integer transfer matrix has eigenvalues 4 and 2.
set_option maxRecDepth 8192 in
set_option maxHeartbeats 8000000 in
theorem rewiredSpinCorners :
    [z false false, z true false, z false true, z true true] =
    [(4^4 + 2^4)^2, 4^8 + 2^8, 4^8 + 2^8, (4^4 + 2^4)^2] := by decide
#print axioms rewiredSpinCorners

def flipArc (v : Nat) : Nat :=
  let sheet := v / 4
  let t := v % 4
  4 * (if t < 2 then 1 - sheet else sheet) + t

theorem twoCutRelabel :
    (List.range 8).all (fun v =>
      flipArc (endpoint true true v) == endpoint false false (flipArc v)) = true := by decide
#print axioms twoCutRelabel

def axes := (List.range 4).flatMap fun i =>
  ((List.range 4).filter (fun j => i < j)).map fun j => (i,j)

theorem plaquettesPerSite : axes.length = 6 := by decide
#print axioms plaquettesPerSite

theorem directionalCoefficients :
    ([2*(8:Int), 2*4-8, 2*2-4, 2*1-2, -1] : List Int) = [16,0,0,0,-1] := by decide
#print axioms directionalCoefficients

-- Powers of T in the first three implicit derivatives of the frame,
-- the coarse-price third derivative and its Hessian modulus on a local cube.
theorem derivativePowers :
    (8 + 2 = 10) ∧ (8 + 3 + 2*10 = 31) ∧
    (8 + max (4 + 3*10) (3 + 10 + 31) = 52) ∧
    (max (3 + 3*10) (max (2 + 10 + 31) (1 + 52)) = 53) ∧
    (53 + 2 = 55) := by decide
#print axioms derivativePowers

end R2324

