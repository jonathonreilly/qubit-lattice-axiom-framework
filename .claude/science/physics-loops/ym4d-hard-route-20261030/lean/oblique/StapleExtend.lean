import StapleFreeze

/-! A dual bound on tests of the retained links extends to all
tests. Sites shared by the two masks may have weight zero. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Local
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) [IsProbabilityMeasure (law G N β)]
open scoped Classical

def Weight (A : Region N) (w : Site N → ℝ) : Prop :=
  (∀ i, 0 ≤ w i) ∧
  ∀ i, ¬ A.has i → 0 < w i ∧ ∀ j ∈ nbr i, w j ≤ 4*w i

def Bound (f : Obs G N) (w : Site N → ℝ) (K : ℝ) : Prop :=
  ∀ (h : Obs G N) (c : Site N → ℝ), Osc h c →
    test (law G N β) f h ≤ K * Local.cost w c

/-- The descent in WilsonOsc also holds with zero weights at frozen sites. -/
private theorem descent {w c : Site N → ℝ} (wp : ∀ i, 0 ≤ w i) (cp : ∀ i, 0 ≤ c i)
    {s : Finset (Site N)} (size : s.card ≤ 25) (i : Site N)
    (close : ∀ j ∈ s, w j ≤ 4*w i) :
    Local.cost w (raised s i c) ≤ Local.cost w c - w i * c i / 2 := by
  have e (j : Site N) : w j * raised s i c j =
      w j * c j - (if j = i then w i * c i else 0) +
      (if j ∈ s then w j * (c i / 200) else 0) := by
    by_cases h : i = j
    · subst j
      simp [raised,mul_ite]
    · simp [raised,h,Ne.symm h,mul_add,mul_ite]
  unfold Local.cost
  simp_rw [e]
  rw [sum_add_distrib,sum_sub_distrib,sum_ite_eq' _ i,if_pos (mem_univ i),← sum_filter]
  have h := sum_le_sum (s := s) fun j hj =>
    mul_le_mul_of_nonneg_right (close j hj) (div_nonneg (cp i) (by norm_num : (0:ℝ) ≤ 200))
  rw [sum_const,nsmul_eq_mul] at h
  have a : (s.card:ℝ) ≤ 25 := by exact_mod_cast size
  have b := mul_le_mul_of_nonneg_right a
    (show 0 ≤ 4*w i*(c i/200) from mul_nonneg
      (mul_nonneg (by norm_num) (wp i)) (div_nonneg (cp i) (by norm_num)))
  rw [show univ.filter (fun j => j ∈ s) = s by ext; simp]
  linarith only [h,b]

variable (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (small : |β| ≤ 1/64000)
  {A : Region N} {w : Site N → ℝ} {f : Obs G N}

include ct tr small in
theorem extend (hw : Weight A w) (kf : A.reads f) {K : ℝ} (kp : 0 ≤ K)
    (start : ∀ (h : Obs G N) (c : Site N → ℝ), A.reads h → Osc h c →
      test (law G N β) f h ≤ K * Local.cost w c) : Bound β f w K := by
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
    exact sum_nonneg fun i _ => mul_nonneg (hw.1 i) (u.pos i)
  let L := ∑ i, 2 / w i
  have lp : 0 ≤ L := sum_nonneg fun i _ => div_nonneg (by norm_num) (hw.1 i)
  by_contra! bad
  let ε := (v - K * Local.cost w c) / (1 + K + L*m)
  have ep : 0 < ε := div_pos (sub_pos.mpr bad) (by positivity)
  obtain ⟨_,⟨g,b,eq,u,rfl⟩,close⟩ := exists_lt_of_csInf_lt (Set.nonempty_of_mem init)
    (show sInf S < sInf S + ε by linarith only [ep])
  have cost_le : Local.cost w (inside A b) ≤ Local.cost w c + ε := by
    have h₁ : Local.cost w (inside A b) ≤ Local.cost w b := by
      apply sum_le_sum
      intro i _
      apply mul_le_mul_of_nonneg_left _ (hw.1 i)
      unfold inside
      split
      · exact le_rfl
      exact u.pos i
    exact h₁.trans (close.le.trans (add_le_add_left (csInf_le low init) _))
  have estimate (i : Site N) : outside A b i ≤ (2 / w i) * ε := by
    unfold outside
    split
    · exact mul_nonneg (div_nonneg (by norm_num) (hw.1 i)) ep.le
    next free =>
      obtain ⟨p,n⟩ := hw.2 i free
      let g' : Obs G N := ⟨update i β g,update_cont i β ct g.continuous⟩
      let b' := raised (nbr i) i b
      have z : test (law G N β) f g' = v :=
        (preserve i β ct g.continuous f.continuous (fun U V =>
          (Band.off_mask A.d kf free (put_off i U V)).symm)).trans eq
      have a : Local.cost w b' ∈ S :=
        ⟨g',b',z,Local.spread tr small ct g.continuous u i,rfl⟩
      have r := descent (w:=w) hw.1 u.pos (count_nbr i) i n
      rw [div_mul_eq_mul_div,le_div_iff₀ p]
      linarith only [csInf_le low a,r,close]
  have a := sum_le_sum (s:=univ) fun i _ => estimate i
  rw [← sum_mul] at a
  have main := start _ _ (freeze_reads A g) (freeze_osc A u)
  have err := pairing_error β A f u
  rw [eq] at err
  have e : ε * (1 + K + L*m) = v - K * Local.cost w c := div_mul_cancel₀ _ (by positivity)
  linarith only [ep,main,err,mul_le_mul_of_nonneg_left cost_le kp,mul_le_mul_of_nonneg_right a mp,e]

#print axioms extend
end ObliqueWilson.Time.Staple
