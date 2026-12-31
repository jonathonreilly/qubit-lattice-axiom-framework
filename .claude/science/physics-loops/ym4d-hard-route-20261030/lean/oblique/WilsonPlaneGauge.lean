import WilsonPlaneExpose

/-! When no observed link starts after time t, a gauge change
at the upper tip of a time link based at t acts on that link alone
in the observation. It can be taken off both bounding planes. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

variable {N : ℕ} {S : Finset (Link N)} {R : Reader ℝ} {f : Obs G N}

theorem agrees (a : R.uses S f) {U V : Field G N}
    (h : ∀ x ∈ S, fetch x U = fetch x V) : f U = f V := by
  obtain ⟨p,u,r,e⟩ := a
  rw [e,e]
  apply congrArg (fun v => R.expr (p,v))
  funext i
  rcases r i with ⟨_,w⟩|⟨x,k,w⟩
  · rw [w,w]
  rw [w,w,h x k]

def atTip (x : Site N) (r : G.Carrier) (y : Site N) :=
  if y=x+Pi.single 2 1 then r⁻¹ else 1

variable [NeZero N] (x : Site N) (r : G.Carrier)
  (fit : (x 2).val+1 < N)

include fit in
theorem over_read (a : R.uses S f) (last : ∀ y ∈ S, (y.1 2).val ≤ (x 2).val)
    (U : Field G N) :
    f (Fold.gauge (atTip x r) U) = f (replace (x,2) U (U x 2 * r)) := by
  apply agrees a
  rintro ⟨y,j⟩ hy
  have l : (y 2).val ≤ (x 2).val := last _ hy
  have e := time_add x 2 fit
  rw [if_pos rfl] at e
  have d : y ≠ x+Pi.single 2 1 := by intro eq; rw [eq,e] at l; omega
  have c : y+Pi.single j 1 = x+Pi.single 2 1 ↔ y=x ∧ j=2 := by
    constructor
    · intro h
      have t := time_add y j (by omega)
      rw [h,e] at t
      have v : j = 2 := by split at t <;> first | assumption | omega
      subst j
      exact ⟨add_right_cancel h,rfl⟩
    rintro ⟨rfl,rfl⟩
    rfl
  simp only [fetch,Fold.gauge,replace,atTip,if_neg d,c,Prod.mk.injEq,one_mul]
  split
  · rename_i h
    obtain ⟨rfl,rfl⟩ := h
    rw [inv_inv]
  rw [inv_one,mul_one]

include fit in
theorem over_fixed (y : Site N) (h : (y 2).val+1 < (x 2).val+1 ∨ (x 2).val+1 < (y 2).val)
    (m : (y 2).val+1 < N) (U : Field G N) : Fold.gauge (atTip x r) U y = U y := by
  funext j
  have e := time_add x 2 fit
  rw [if_pos rfl] at e
  have a : y ≠ x+Pi.single 2 1 := by intro eq; rw [eq,e] at h; omega
  have b : y+Pi.single j 1 ≠ x+Pi.single 2 1 := by
    intro eq
    have t := step_time y m j
    rw [eq,e] at t
    omega
  simp [Fold.gauge,atTip,a,b]

#print axioms agrees
#print axioms over_read
#print axioms over_fixed
end ObliqueWilson.Time.Cylinder
