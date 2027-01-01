import RadiusWallPeak

/-! A volume-independent list of local translations, one of which reaches the chosen trace neighborhood from any field. -/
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
def Covers (S : Finset G.Carrier) (u : ℝ) :=
  ∀ x : G.Carrier, ∃ r : S, Line.defect (r.val*x) ≤ u

theorem cover {u : ℝ} (p : 0 < u) : ∃ S, Covers S u := by
  let A (r : G.Carrier) := {x : G.Carrier | Line.defect (r*x) < u}
  have c (r) : IsOpen (A r) :=
    isOpen_lt (continuous_const.sub (ct.comp (continuous_const.mul continuous_id))) continuous_const
  have h : Set.univ ⊆ ⋃ r, A r := by
    intro x _
    apply Set.mem_iUnion.mpr
    refine ⟨x⁻¹,?_⟩
    change 1 - G.normalizedRealTrace (x⁻¹*x) < u
    have v : G.normalizedRealTrace 1 = 1 := by change τ 1 = 1; simp [τ,G,reTrace]
    rwa [inv_mul_cancel,v,sub_self]
  obtain ⟨S,b⟩ := isCompact_univ.elim_finite_subcover A c h
  refine ⟨S,fun x => ?_⟩
  obtain ⟨r,m,d⟩ := Set.mem_iUnion₂.mp (b (Set.mem_univ x))
  exact ⟨⟨r,m⟩,le_of_lt d⟩

variable (S : Finset G.Carrier)
abbrev Choices (S : Finset G.Carrier) (N : ℕ) := (window N) → Fin 4 → S

def turns (r : Choices S N) : Field G N :=
  fun x i => if h : x ∈ window N then (r ⟨x,h⟩ i).val else 1

def rotate (r : Choices S N) := central N * turns S r

omit [NeZero N]
theorem rotation_count : Fintype.card (Choices S N) ≤ (S.card+1)^88 := by
  simp only [Choices,Fintype.card_fun,Fintype.card_fin,Fintype.card_coe,← pow_mul]
  exact (Nat.pow_le_pow_left (Nat.le_succ _) _).trans
    (Nat.pow_le_pow_right (by omega) (Nat.mul_le_mul_left 4 count_window))

theorem rotation_support (r : Choices S N) : onSet (window N) (rotate S r) := by
  apply on_mul
  · intro x h
    have z : x ≠ 0 := fun a => h (by rw [a]; simp [window,sites])
    funext j
    simp [central,changeOne,z]
  intro x h
  funext j
  simp [turns,h]

theorem reaches {u : ℝ} (p : Covers S u) (hn : 4 ≤ N) (U : Field G N) :
    ∃ r : Choices S N, 8-128*u ≤ contrast (rotate S r * U) := by
  choose g e using p
  let r : Choices S N := fun x i => g (U x.val i)
  refine ⟨r,?_⟩
  rw [rotate,mul_assoc]
  apply align _ hn
  intro x h k
  simpa only [turns,r,Pi.mul_apply,dif_pos h] using e (U x k)

#print axioms cover
#print axioms rotation_count
#print axioms rotation_support
#print axioms reaches
end Surface
end ObliqueWilson.Time.Staple.Radius
