import WilsonShearMultiplier

/-! The spatially weighted score has a local correction. It is
orthogonal to every continuous test ignoring the rotated link. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Ward
open Information Information.Junction Overlap.Two
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ} (per : N = 2*B) (d : Step) (j : Fin 3) (i : Fin 4)

def corrected (N : ℕ) [NeZero N] : Obs G N :=
  ⟨fun U => score β j i U * mag j i N U + slope j i N U,
    ((score_cont β j i).mul (mag j i N).continuous).add (slope j i N).continuous⟩

def signal (N : ℕ) : Obs G N :=
  ⟨fun U => β * Wall.impulse j 2 i true U * mag j i N U,
    (continuous_const.mul (Wall.impulse_cont j 2 i true)).mul (mag j i N).continuous⟩

theorem orthogonal (hn : 2 ≤ N) (bp : 0 ≤ β) (a : i ≠ 0)
    (f : Obs G N) (h : ∀ u s U, f (act u j i s U) = f U) :
    bil β f (corrected β j i N) = 0 := by
  have k : linear_response j i (mag j i N * f) (slope j i N * f) := by
    intro u U
    simp only [ContinuousMap.mul_apply,h,← sub_mul,response j i hn a u U,mul_assoc]
  refine Eq.trans ?_ (parts β j i _ _ hn bp k)
  change (∫ U, (score β j i U * mag j i N U + slope j i N U) * f U ∂law G N β) = _
  simp only [ContinuousMap.mul_apply,add_mul,mul_assoc]

def sites (i : Fin 4) (N : ℕ) : Finset (Site N) :=
  {0, -(Pi.single i 1), -(Pi.single 0 1),
    offset i true, offset i false, offset 0 true, offset 0 false,
    offset i true - Pi.single 0 1, offset i false - Pi.single 0 1,
    offset 0 true - Pi.single i 1, offset 0 false - Pi.single i 1}

omit [NeZero N] in
theorem count_sites : (sites i N).card ≤ 11 := by
  unfold sites
  have step {s : Finset (Site N)} {x : Site N} {n : ℕ} (h : s.card ≤ n) :
      (insert x s).card ≤ n+1 := (card_insert_le _ _).trans (Nat.add_le_add h le_rfl)
  repeat apply step
  simp

omit [NeZero N] in
theorem mag_local {U V : Field G N} (e : ∀ x ∈ sites i N, U x = V x) :
    mag j i N U = mag j i N V := by
  have h (t u : Bool) : plaquette U i 0 t u = plaquette V i 0 t u := by
    have p : U (offset i t) = V (offset i t) := e _ (by cases t <;> simp [sites])
    have q : U (offset 0 u) = V (offset 0 u) := e _ (by cases u <;> simp [sites])
    have r : U (offset i t - Pi.single 0 1) = V (offset i t - Pi.single 0 1) :=
      e _ (by cases t <;> simp [sites])
    have w : U (offset 0 u - Pi.single i 1) = V (offset 0 u - Pi.single i 1) :=
      e _ (by cases u <;> simp [sites])
    simp only [plaquette,edge,zero_sub,p,q,r,w,e 0 (by simp [sites]),
      e (-(Pi.single i 1)) (by simp [sites]),e (-(Pi.single 0 1)) (by simp [sites])]
  change Wall.component j 0 i U = Wall.component j 0 i V
  simp only [Wall.component,Wall.impulse,h]

def hood (i : Fin 4) (N : ℕ) := Local.nbr (0:Site N) ∪ sites i N

omit [NeZero N] in
theorem count : (hood i N).card ≤ 36 :=
  (card_union_le _ _).trans (Nat.add_le_add (Local.count_nbr _) (count_sites _))

theorem localize {U V : Field G N} {x : Site N} (hx : x ∉ hood i N)
    (h : Local.agreeOff x U V) : corrected β j i N U = corrected β j i N V := by
  have k := not_or.mp (mt mem_union.mpr hx)
  have t (s) : β * Tangent.change unit j i 0 U s = β * Tangent.change unit j i 0 V s := by
    have a := relative_far ct β (Tangent.moveLeg unit j i s) 0 k.1 h
    rw [Tangent.weight_ratio,Tangent.weight_ratio] at a
    exact Real.exp_injective a
  have e : score β j i U = score β j i V := by simp only [score,mul_sub,t]
  have w (z) (hz : z ∈ sites i N) : U z = V z := h z (fun p => k.2 (p ▸ hz))
  have m (s) : mag j i N (act unit j i s U) = mag j i N (act unit j i s V) := by
    apply mag_local
    intro z hz
    funext a
    simp only [act,changeLinks,w z hz]
  have l : slope j i N U = slope j i N V :=
    congrArg₂ (fun a b : ℝ => (a-b)/2) (m true) (m false)
  exact congrArg₂ (· + ·) (congrArg₂ (· * ·) e (mag_local j i w)) l

#print axioms orthogonal
#print axioms localize
#print axioms count
end Ward
end ObliqueWilson.Time.Shear
