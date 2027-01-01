import RadiusFeatureSum

/-! Use real SU(2) coordinates to bound a trace, with arbitrary fixed matrices on either side. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Spatial.Spin
variable {B : ℕ} {D F : Fn N} {ι : Type} [Fintype ι] (X : ι → Fn N)
  (u : ∀ i, Upper B (X i))


def Letter (B : ℕ) (X : ι → Fn N) (n : ℕ) (C : ℝ) (g : Field G N → SU) :=
  ∀ a b : SU, Price B X n C (fun U => τ (a * g U * b))

theorem trace_split (a b g h : SU) :
    τ (a * (g*h) * b) = ∑ j : Fin 4, coord g j * τ (1*h*(b*a*(axes j true)⁻¹)) := by
  have w : τ (a * (g*h) * b) = TraceApprox.inner g (h*(b*a))⁻¹ := by
    rw [TraceApprox.inner,← _root_.mul_inv_rev,trace_inv]
    rw [mul_assoc a,Response.cyc a,Response.cyc (h*(b*a))]
    simp only [mul_assoc]
  rw [w,TraceApprox.dot]
  apply sum_congr rfl
  intro j _
  rw [← show τ (axes j true * (h*(b*a))⁻¹) = coord (h*(b*a))⁻¹ j from evaluate _ _ true,
    ← trace_inv (axes j true * _),_root_.mul_inv_rev,inv_inv,one_mul,mul_assoc h]

variable {X} {n m : ℕ} {C E : ℝ} {g h : Field G N → SU}

theorem Letter.inverse (l : Letter B X n C g) : Letter B X n C (fun U => (g U)⁻¹) := by
  intro a b
  have e (t : SU) : τ (a * t⁻¹ * b) = τ (b⁻¹*t*a⁻¹) := by
    rw [← trace_inv (a * t⁻¹ * b),_root_.mul_inv_rev,_root_.mul_inv_rev,inv_inv,mul_assoc]
  simp_rw [e]
  exact l _ _

include u

theorem as_letter (r : ∀ j, ∃ i, X i = fun U => coord (g U) j) :
    Letter B X 1 (4^4) g := by
  intro a b
  have e (t : SU) : τ (a*t*b) = ∑ j, coord t j * τ (1*1*(b*a*(axes j true)⁻¹)) := by
    simpa only [mul_one] using trace_split a b t 1
  simp_rw [e]
  let Y (j : Fin 4) (U : Field G N) := coord (g U) j * τ (1*1*(b*a*(axes j true)⁻¹))
  have h (j : Fin 4) (_ : j ∈ univ) : Price B X 1 1 (Y j) := by
    obtain ⟨i,eq⟩ := r j
    have p := coordinate u i
    rw [eq] at p
    have z := Price.mul u p (scalar (τ (1*1*(b*a*(axes j true)⁻¹))) (su_bound 2 (by decide) _))
    simpa only [Y,one_mul,Nat.add_zero] using z
  simpa only [Y,card_univ,Fintype.card_fin,mul_one] using
    prices u univ Y (by norm_num) h

theorem Letter.product (l : Letter B X n C g) (r : Letter B X m E h) :
    Letter B X (n+m) (4^4 * (C*E)) (fun U => g U*h U) := by
  intro a b
  simp_rw [trace_split a b]
  let Y (j : Fin 4) (U : Field G N) := coord (g U) j * τ (1*h U*(b*a*(axes j true)⁻¹))
  have k (j : Fin 4) (_ : j ∈ univ) : Price B X (n+m) (C*E) (Y j) := by
    have p := l (axes j true) 1
    have e (x : SU) : τ (axes j true * x) = coord x j := evaluate _ _ true
    simp only [mul_one,e] at p
    exact Price.mul u p (r _ _)
  simpa only [card_univ,Fintype.card_fin] using
    prices u univ Y (mul_nonneg (l 1 1).pos (r 1 1).pos) k

#print axioms trace_split
#print axioms Letter.inverse
#print axioms as_letter
#print axioms Letter.product
end Seam
end ObliqueWilson.Time.Staple.Radius
