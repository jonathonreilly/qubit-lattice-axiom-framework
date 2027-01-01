import RadiusWallCover

/-! A uniform moment lower bound in the unmodified periodic Wilson law. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

open Spatial.Links

omit [NeZero N] in
theorem contrast_cont : Continuous (contrast (N:=N)) := by
  have h (i : Fin 4) (s : Bool) : Continuous (splitAt (N:=N) i s) :=
    (ct.comp (plaquette_cont i 0 s false)).sub (ct.comp (plaquette_cont i 0 s true))
  exact ((h _ _).add (h _ _)).add ((h _ _).add (h _ _))

def power (N k : ℕ) : Obs G N := ⟨fun U => contrast U ^ k,contrast_cont.pow k⟩

variable (S : Finset G.Carrier) {u : ℝ} (p : Covers S u)

theorem sum_square {ι : Type} [Fintype ι] (f : ι → ℝ) (r : ι)
    {a : ℝ} (h : a^2 ≤ f r ^ 2) : a^2 ≤ ∑ s, f s * f s := by
  rw [sq (f r)] at h
  exact h.trans (single_le_sum (f:=fun s => f s * f s)
    (fun _ _ => mul_self_nonneg _) (mem_univ r))

include p
omit [NeZero N] in
theorem cover_sum (hn : 4 ≤ N) (t : 0 ≤ 8-128*u) (k : ℕ) (U : Field G N) :
    ((8-128*u)^k)^2 ≤
      ∑ r : Choices S N, left (rotate S r) (power N k) U * left (rotate S r) (power N k) U := by
  obtain ⟨r,e⟩ := reaches S p hn U
  apply sum_square (fun s : Choices S N => left (rotate S s) (power N k) U) r
  exact pow_le_pow_left₀ (pow_nonneg t k) (pow_le_pow_left₀ t e k) 2

def bill (S : Finset G.Carrier) (K : ℝ) := ((S.card:ℝ)+1)^88 * Real.exp (160*K*22)

omit p in
theorem bill_pos (K : ℝ) : 0 < bill S K := by unfold bill; positivity

theorem cover_mass (hn : 4 ≤ N) (t : 0 ≤ 8-128*u) (k : ℕ)
    {K : ℝ} (bp : 0 ≤ β) (bk : β ≤ K) :
    ((8-128*u)^k)^2 ≤ bill S K * Q β (power N k) := by
  let F := fun r : Choices S N => left (rotate S r) (power N k)
  let μ := law G N β
  have m (r) (_ : r ∈ univ) := mul_int μ (F r) (F r)
  have w := integral_mono (integrable_const _) (integrable_finsetSum _ m) (cover_sum S p hn t k)
  rw [integral_const,probReal_univ,one_smul,integral_finsetSum _ m] at w
  apply (w.trans (sum_le_sum (fun r _ => shift β (rotation_support S r) (power N k)))).trans
  rw [sum_const,nsmul_eq_mul,card_univ,← mul_assoc]
  apply mul_le_mul_of_nonneg_right _ (Columns.nonneg β _)
  have e : (Fintype.card (Choices S N) : ℝ) ≤ ((S.card:ℝ)+1)^88 := by
    exact_mod_cast rotation_count (N:=N) S
  unfold bill Spatial.Links.price
  apply mul_le_mul e _ (Real.exp_pos _).le (pow_nonneg (add_nonneg (Nat.cast_nonneg _) zero_le_one) _)
  rw [Real.exp_le_exp,abs_of_nonneg bp]
  exact mul_le_mul (mul_le_mul_of_nonneg_left bk (by norm_num))
    (by exact_mod_cast count_window (N:=N)) (Nat.cast_nonneg _) (by linarith)

#print axioms contrast_cont
#print axioms sum_square
#print axioms cover_sum
#print axioms bill_pos
#print axioms cover_mass
end Surface
end ObliqueWilson.Time.Staple.Radius
