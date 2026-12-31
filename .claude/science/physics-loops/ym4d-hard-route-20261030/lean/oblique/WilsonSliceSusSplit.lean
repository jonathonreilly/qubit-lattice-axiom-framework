import WilsonSliceSusFace

/-!
Disintegrate a coefficient vector along a coordinate.
Every coefficient is used once, including on very small tori.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

def expand (c : Site N → ℝ) (f : Obs G N) := ∑ x, c x • tr x f
def norm2 (c : Site N → ℝ) := ∑ x, c x ^ 2

def part (j : Fin 4) (c : Site N → ℝ) (r : ZMod N) (x : Site N) : ℝ :=
  if x j = 0 then c (Pi.single j r + x) else 0

variable (j : Fin 4) (c : Site N → ℝ)

theorem partition_sum {M : Type*} [AddCommMonoid M] (f : Site N → M) :
    (∑ r : ZMod N, ∑ x : Site N, if x j = 0 then f (Pi.single j r + x) else 0) =
      ∑ x, f x := by
  have k (r : ZMod N) :
      (∑ x : Site N, if x j = 0 then f (Pi.single j r + x) else 0) =
      ∑ y, if y j = r then f y else 0 := by
    rw [← Equiv.sum_comp (Equiv.addLeft (Pi.single j r : Site N))
      (fun y => if y j = r then f y else 0)]
    simp
  simp_rw [k]
  rw [sum_comm]
  simp

theorem part_norm : ∑ r, norm2 (part j c r) = norm2 c := by
  simpa only [norm2,part,ite_pow,show (0:ℝ)^2 = 0 by norm_num]
    using partition_sum j (fun y => c y ^ 2)

theorem part_expand (f : Obs G N) :
    combine j (fun r => expand (part j c r) f) = expand c f := by
  unfold combine expand
  simp only [slide,map_sum,map_smul,← tr_add]
  simp only [part,ite_smul,zero_smul]
  exact partition_sum j (fun y => c y • tr y f)

def supported (js : List (Fin 4)) (c : Site N → ℝ) : Prop :=
  ∀ x, c x ≠ 0 → ∀ j, j ∉ js → x j = 0

omit [NeZero N] in
theorem part_support {js : List (Fin 4)} (s : supported (j::js) c) (r : ZMod N) :
    supported js (part j c r) := by
  intro x hx i hi
  unfold part at hx
  split_ifs at hx with e
  · by_cases p : i = j
    · rwa [p]
    simpa [p] using s _ hx i (by simp [hi,p])
  exact (hx rfl).elim

theorem expand_pile (f : Obs G N) (B : ℕ) :
    pile B j (expand c f) = expand c (pile B j f) := by
  have k (x : Site N) : pile B j (tr x f) = tr x (pile B j f) := by
    simp only [as_sum,slide,map_sum,← tr_add,add_comm x]
  simp only [expand,map_sum,map_smul,k]

#print axioms part_norm
#print axioms part_expand
#print axioms part_support
#print axioms expand_pile

end ObliqueWilson.Time.Columns
