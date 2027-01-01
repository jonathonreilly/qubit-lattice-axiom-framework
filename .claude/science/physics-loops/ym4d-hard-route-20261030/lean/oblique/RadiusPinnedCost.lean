import RadiusDescent

/-! A pinned covariance estimate from near-minimal oscillation cost. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace ReturnPath
open Local

variable {A H : Region N} {w : Site N → ℝ} {p : ℝ}

theorem pinned_cost (pp : 0 ≤ p) (weak : 16000*|β| * p ≤ 1)
    (wp : ∀ i, 0 ≤ w i)
    (thick : ∀ i, ¬ H.has i → 0 < w i ∧ ∀ j ∈ nbr i, w j ≤ p*w i)
    (start : ∀ i, ¬ H.has i → A.has i → 1 ≤ w i)
    (kf : A.reads f) (zero : ∀ g, H.reads g → test (law G N β) f g = 0) :
    Bound β f w (Band.mass β f) := by
  intro h c o
  let m := Band.mass β f
  have mp : 0 ≤ m := integral_nonneg fun _ => abs_nonneg _
  let v := test (law G N β) f h
  let S := {x : ℝ | ∃ (g : Obs G N) (b : Site N → ℝ),
    test (law G N β) f g = v ∧ Osc g b ∧ Local.cost w b = x}
  have init : Local.cost w c ∈ S := ⟨h,c,rfl,o,rfl⟩
  have low : BddBelow S := by
    refine ⟨0,?_⟩
    rintro _ ⟨g,b,_,u,rfl⟩
    exact sum_nonneg fun i _ => mul_nonneg (wp i) (u.pos i)
  let L := ∑ i, 2 / w i
  have lp : 0 ≤ L := sum_nonneg fun i _ => div_nonneg (by norm_num) (wp i)
  by_contra! bad
  let ε := (v - m * Local.cost w c) / (1 + m + L*m)
  have ep : 0 < ε := div_pos (sub_pos.mpr bad) (by positivity)
  obtain ⟨_,⟨g,b,eq,u,rfl⟩,close⟩ := exists_lt_of_csInf_lt (Set.nonempty_of_mem init)
    (show sInf S < sInf S + ε by linarith only [ep])
  have estimate (i : Site N) : outside H b i ≤ w i * b i + (2 / w i) * ε := by
    have a := mul_nonneg (div_nonneg (by norm_num : (0:ℝ) ≤ 2) (wp i)) ep.le
    have d := mul_nonneg (wp i) (u.pos i)
    unfold outside
    split
    · exact add_nonneg d a
    next off =>
      by_cases k : A.has i
      · exact (le_mul_of_one_le_left (u.pos i) (start i off k)).trans (le_add_of_nonneg_right a)
      obtain ⟨pos,n⟩ := thick i off
      let g' : Obs G N := ⟨update i β g,update_cont i β ct g.continuous⟩
      have z : test (law G N β) f g' = v :=
        (preserve i β ct g.continuous f.continuous (fun U V =>
          (Band.off_mask A.d kf k (put_off i U V)).symm)).trans eq
      have e : Local.cost w (refresh β i b) ∈ S :=
        ⟨g',_,z,after_move β u i,rfl⟩
      have r := descent β wp u.pos i pp weak n
      refine le_trans ?_ (le_add_of_nonneg_left d)
      rw [div_mul_eq_mul_div,le_div_iff₀ pos]
      linarith only [csInf_le low e,r,close]
  have a := sum_le_sum (s:=univ) fun i _ => estimate i
  rw [sum_add_distrib,← sum_mul] at a
  have bnd : ∑ i, outside H b i ≤ Local.cost w c + ε + L*ε :=
    a.trans (add_le_add_left (close.le.trans (add_le_add_left (csInf_le low init) _)) _)
  have er := pairing_error β H f u
  rw [eq,zero _ (freeze_reads H g),zero_add] at er
  have e : ε * (1 + m + L*m) = v - m * Local.cost w c := div_mul_cancel₀ _ (by positivity)
  change v ≤ _ * m at er
  linarith only [ep,er,mul_le_mul_of_nonneg_right bnd mp,e]

#print axioms pinned_cost
end ReturnPath
end ObliqueWilson.Time.Staple.Radius
