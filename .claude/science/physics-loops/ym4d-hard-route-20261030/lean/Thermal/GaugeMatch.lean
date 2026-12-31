import Thermal.GaugeMean
import ShortSteps.Signs

/-! The sign argument of ShortSteps.Signs on vertex gauges. The
translation acts on a vertex, so the classes here are matchings. -/

namespace GapChain.Thermal
open MeasureTheory Wilson ShortSteps
noncomputable section

variable {R : Box} {I : Type}

def gaugeScore (b : ℝ) (X : I → Gauges R → ℝ) (s : Finset I) (U : Gauges R) : ℝ :=
  ∑ i ∈ s, (b*X i U-b^2/2)

theorem continuous_gaugeScore (b : ℝ) {X : I → Gauges R → ℝ}
    (hc : ∀ i, Continuous (X i)) (s : Finset I) : Continuous (gaugeScore b X s) :=
  continuous_finsetSum s fun i _ => (continuous_const.mul (hc i)).sub continuous_const

/-- Pair the integrand with its translate by a sign change of a single
trace. The rest of the gaugeScore is invariant under that translation. -/
theorem gauge_moment [DecidableEq I] (b : ℝ) {X : I → Gauges R → ℝ}
    (hc : ∀ i, Continuous (X i)) (hb : ∀ i U, -1 ≤ X i U ∧ X i U ≤ 1)
    (s : Finset I) (hf : ∀ i ∈ s, ∃ g : Gauges R, ∀ j ∈ s, ∀ U,
      X j (g * U) = if i = j then -X j U else X j U) :
    (∫ U, Real.exp (gaugeScore b X s U) ∂gaugeHaar R) ≤ 1 := by
  have hi (t : Finset I) :
      Integrable (fun U => Real.exp (gaugeScore b X t U)) (gaugeHaar R) :=
    (continuous_gaugeScore b hc t).rexp.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  induction s using Finset.induction_on with
  | empty => simp [gaugeScore]
  | @insert i t hit ih =>
    obtain ⟨g,hg⟩ := hf i (Finset.mem_insert_self i t)
    have hrest := ih fun j hj => by
      obtain ⟨a,ha⟩ := hf j (Finset.mem_insert_of_mem hj)
      exact ⟨a,fun k hk => ha k (Finset.mem_insert_of_mem hk)⟩
    let f := fun U => Real.exp (gaugeScore b X (insert i t) U)
    have hif : Integrable (fun U => f (g*U)) (gaugeHaar R) :=
      by
        apply Continuous.integrable_of_hasCompactSupport _ (HasCompactSupport.of_compactSpace _)
        exact (continuous_gaugeScore b hc (insert i t)).rexp.comp
          ((continuous_const (y := g)).mul continuous_id)
    have hp (U : Gauges R) : f U + f (g*U) ≤ 2 * Real.exp (gaugeScore b X t U) := by
      have hfix : gaugeScore b X t (g*U) = gaugeScore b X t U := by
        apply Finset.sum_congr rfl
        intro j hj
        have hne : i ≠ j := by rintro rfl; contradiction
        rw [hg j (Finset.mem_insert_of_mem hj), if_neg hne]
      have he (V : Gauges R) :
          f V = Real.exp (b*X i V-b^2/2) * Real.exp (gaugeScore b X t V) := by
        unfold f gaugeScore
        rw [Finset.sum_insert hit, Real.exp_add]
      rw [he, he, hfix, hg i (Finset.mem_insert_self _ _), if_pos rfl, ← add_mul]
      exact mul_le_mul_of_nonneg_right (two_signs _ _ (hb i U).1 (hb i U).2) (Real.exp_pos _).le
    have h := integral_mono ((hi (insert i t)).add hif) ((hi t).const_mul 2) hp
    change (∫ U, f U + f (g*U) ∂gaugeHaar R) ≤ ∫ U, 2 * Real.exp (gaugeScore b X t U) ∂gaugeHaar R at h
    rw [integral_add (hi _) hif, integral_mul_left_eq_self f g, integral_const_mul] at h
    unfold f at h
    linarith


abbrev Shade := Fin 3 × Fin 2

def shade (e : Edge R) : Shade := (e.2, ⟨(e.1 e.2).val % 2, Nat.mod_lt _ (by decide)⟩)

def mark (u v : Slice R) (e : Edge R) (g : Gauges R) : ℝ :=
  halfTrace (gaugeAction R (v,g) e * (u e)⁻¹)

theorem mark_cont (u v : Slice R) (e : Edge R) : Continuous (mark u v e) :=
  continuous_halfTrace.comp (show Continuous
    (fun g : Gauges R => gaugeAction R (v,g) e * (u e)⁻¹) by fun_prop)

theorem mark_bounds (u v : Slice R) (e : Edge R) (g : Gauges R) :
    -1 ≤ mark u v e g ∧ mark u v e g ≤ 1 := by
  have h := halfTrace_le_one (centerMinus * (gaugeAction R (v,g) e * (u e)⁻¹))
  rw [halfTrace_centerMinus] at h
  unfold mark
  exact ⟨by linarith,halfTrace_le_one _⟩

theorem spatial_parity (x : Vertex R) (i : Fin 3)
    (he : 2 ∣ spatialSides R i) (hn : 2 ≤ spatialSides R i) :
    ((spatialStep x i) i).val % 2 ≠ (x i).val % 2 := by
  let : NeZero (spatialSides R i) := ⟨by omega⟩
  rw [show spatialStep x i i = x i + 1 by simp [spatialStep,finRotate_apply],Fin.val_add]
  rw [Nat.mod_mod_of_dvd _ he]
  have : (1 : Fin (spatialSides R i)).val = 1 := Nat.mod_eq_of_lt hn
  rw [this]
  omega

theorem mark_flip (hR : ∀ i, 2 ∣ spatialSides R i ∧ 2 ≤ spatialSides R i)
    (u v : Slice R) (e : Edge R) : ∃ g : Gauges R, ∀ f : Edge R, shade e = shade f →
    ∀ h, mark u v f (g*h) = if e = f then -mark u v f h else mark u v f h := by
  classical
  rcases e with ⟨x,i⟩
  let g : Gauges R := fun z => if z = x then centerMinus else 1
  refine ⟨g,?_⟩
  rintro ⟨y,j⟩ he h
  have hij : i = j := congrArg Prod.fst he
  subst j
  have hx : (x i).val % 2 = (y i).val % 2 :=
    congrArg Fin.val (congrArg Prod.snd he)
  have hm : spatialStep y i ≠ x := by
    intro hy
    apply spatial_parity y i (hR i).1 (hR i).2
    rwa [hy]
  by_cases heq : x = y
  · subst y
    simp [mark,gaugeAction,g,Pi.mul_apply,hm,mul_assoc,halfTrace_centerMinus]
  · simp [mark,gaugeAction,g,Pi.mul_apply,hm,heq,Ne.symm heq]

def matching (R : Box) (c : Shade) := Finset.univ.filter (fun e : Edge R => shade e = c)

theorem matching_bound (hR : ∀ i, 2 ∣ spatialSides R i ∧ 2 ≤ spatialSides R i)
    (u v : Slice R) (b : ℝ) (c : Shade) :
    (∫ g, Real.exp (gaugeScore b (mark u v) (matching R c) g) ∂gaugeHaar R) ≤ 1 := by
  apply gauge_moment b (mark_cont u v) (mark_bounds u v)
  intro i hi
  obtain ⟨g,hg⟩ := mark_flip hR u v i
  exact ⟨g,fun j hj => hg j (((Finset.mem_filter.mp hi).2).trans (Finset.mem_filter.mp hj).2.symm)⟩

#print axioms continuous_gaugeScore
#print axioms gauge_moment
#print axioms mark_cont
#print axioms mark_bounds
#print axioms spatial_parity
#print axioms mark_flip
#print axioms matching_bound
end
end GapChain.Thermal
