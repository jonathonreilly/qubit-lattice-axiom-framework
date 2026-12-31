import WilsonSliceSusSplit

/-!
At each axis the estimate retains either a contact term or
an even sum. Four axes give sixteen susceptibilities, independent
of the period and of the number and signs of the coefficients.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

def budget (β : ℝ) (B : ℕ) : List (Fin 4) → Obs G N → ℝ
  | [], f => Q β f
  | j::js, f => 32 * budget β B js f + 2 * budget β B js (pile B j f) / B

def based (js : List (Fin 4)) (f : Obs G N) : Prop :=
  ∀ j ∈ js, ∃ a, ∀ x : Site N, x j = 0 → rotate j (tr x f) ∈ wing a

variable {js : List (Fin 4)} {j : Fin 4} {f : Obs G N}

omit [NeZero N] in
theorem pile_based (h : based js f) (fresh : j ∉ js) (B : ℕ) :
    based js (pile B j f) := by
  intro i hi
  obtain ⟨a,q⟩ := h i hi
  refine ⟨a,fun x hx => ?_⟩
  have ne : i ≠ j := by rintro rfl; exact fresh hi
  simp only [as_sum,slide,map_sum,← tr_add]
  apply Submodule.sum_mem
  intro d _
  apply q
  simp [hx,ne]

theorem pile_bound {B : ℕ} (per : N = 2*B) (h : based (j::js) f)
    (c : Site N → ℝ) :
    Q β (expand c f) ≤ ∑ t, (32 * Q β (expand (part j c t) f) +
      2 * chi β B j (expand (part j c t) f)) := by
  obtain ⟨a,p⟩ := h j (by simp)
  rw [← part_expand j c f]
  apply sum_rows β per (j:=j) (a:=a) (fun t => expand (part j c t) f)
  intro t
  simp only [expand,map_sum,map_smul]
  apply Submodule.sum_mem
  intro x _
  by_cases hx : x j = 0
  · exact Submodule.smul_mem _ _ (p x hx)
  rw [part,if_neg hx,zero_smul]
  exact Submodule.zero_mem _

theorem tensor {B : ℕ} (per : N = 2*B) (distinct : js.Nodup)
    (h : based js f) {c : Site N → ℝ} (s : supported js c) :
    Q β (expand c f) ≤ budget β B js f * norm2 c := by
  induction js generalizing f c with
  | nil =>
    have t (x : Site N) (ne : x ≠ 0) : c x = 0 := by
      by_contra u
      exact ne (funext fun j => s x u j (by simp))
    have a : expand c f = c 0 • f := by
      rw [expand,sum_eq_single_of_mem 0 (mem_univ _),tr_zero]
      intro x _ hx
      rw [t x hx,zero_smul]
    have b : norm2 c = c 0 ^ 2 := by
      rw [norm2,sum_eq_single_of_mem 0 (mem_univ _)]
      intro x _ hx
      simp [t x hx]
    rw [a,b,scaleQ,budget,mul_comm]
  | cons j js ih =>
    obtain ⟨fresh,ds⟩ := List.nodup_cons.mp distinct
    have k : based js f := fun i hi => h i (List.mem_cons_of_mem _ hi)
    apply (pile_bound β per h c).trans
    rw [← part_norm j c,mul_sum]
    apply sum_le_sum
    intro t _
    have z := part_support j c s t
    have m := ih ds k z
    have n := ih ds (pile_based k fresh B) z
    rw [chi,expand_pile,budget]
    apply (add_le_add (mul_le_mul_of_nonneg_left m (by norm_num : (0:ℝ) ≤ 32))
      (mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right n (Nat.cast_nonneg B))
        (by norm_num : (0:ℝ) ≤ 2))).trans_eq
    ring

#print axioms pile_based
#print axioms tensor

end ObliqueWilson.Time.Columns
