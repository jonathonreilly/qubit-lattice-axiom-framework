import PrepareLimit

/-! Finite equal-weight averages over a tail, formed by repeated
bisection. The same averaging tree acts on the three components. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

def bisect {X : Type} [Add X] [SMul ℂ X] (x y : X) := (2:ℂ)⁻¹ • (x+y)

inductive Pool {X : Type} [Add X] [SMul ℂ X] (s : Set X) : X → Prop where
  | take {x} : x ∈ s → Pool s x
  | pair {x y} : Pool s x → Pool s y → Pool s (bisect x y)

section
variable {X Y : Type} [Add X] [SMul ℂ X] [Add Y] [SMul ℂ Y] {s : Set X}
  {t : Set Y} {x : X}

theorem Pool.image (k : Pool s x) (f : X → Y)
    (lin : ∀ a b, f (bisect a b) = bisect (f a) (f b))
    (h : ∀ a ∈ s, f a ∈ t) : Pool t (f x) := by
  induction k with
  | take b => exact .take (h _ b)
  | pair _ _ a b => rw [lin]; exact .pair a b

theorem Pool.mono (k : Pool s x) {u : Set X} (h : s ⊆ u) : Pool u x :=
  k.image id (fun _ _ => rfl) (fun _ => @h _)
end

omit [CompleteSpace H] in
theorem bisect_bound {X : Type} [NormedAddCommGroup X] [NormedSpace ℂ X]
    {a b : X} {r : ℝ} (ha : ‖a‖ ≤ r) (hb : ‖b‖ ≤ r) : ‖bisect a b‖ ≤ r := by
  rw [bisect,norm_smul,norm_inv,Complex.norm_ofNat]
  linarith only [norm_add_le a b,ha,hb]

variable {T : HermitianScalarTheory H}
open ContinuousLinearMap

theorem move_bisect (T : HermitianScalarTheory H) (z : RealVec4) (A B : Op H) :
    move T z (bisect A B) = bisect (move T z A) (move T z B) := by
  simp only [bisect,move,mul_smul_comm,smul_mul_assoc,mul_add,add_mul]

theorem Pool.comm {s : Set (Op H)} {A C : Op H} (a : Pool s A)
    (z : RealVec4) (h : ∀ B ∈ s, Commute (move T z B) C) : Commute (move T z A) C := by
  induction a with
  | take b => exact h _ b
  | pair _ _ a b => rw [move_bisect]; exact (a.add_left b).smul_left _

def VacuumNet.averages (N : VacuumNet T) : VacuumNet T where
  ball r := {A | Pool (N.ball r) A}
  star r h _ k := Pool.image k adjoint (fun A B => by
    simp only [bisect,map_smulₛₗ,map_inv₀,map_ofNat,map_add]) (N.star r h)
  extend r s h z p _ k := Pool.image k (move T z) (move_bisect T z) (N.extend r s h z p)
  causal r s hr hs a b h _ x _ y := Pool.comm x a (fun U u =>
    (Pool.comm y b (fun V v => (N.causal r s hr hs a b h U u V v).symm)).symm)
  cyclic x ε h := by
    obtain ⟨r,hr,C,c,b⟩ := N.cyclic x ε h
    exact ⟨r,hr,C,Pool.take c,b⟩

#print axioms bisect_bound
#print axioms Pool.image
#print axioms VacuumNet.averages
end StressCharge.Preparation
