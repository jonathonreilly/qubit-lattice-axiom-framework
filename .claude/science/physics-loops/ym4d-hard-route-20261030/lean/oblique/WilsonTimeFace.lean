import WilsonTimePressure
import WilsonLocal

/-!
A configuration bound for all translated source marks.
Each displaced copy of an oriented face occurs at most once.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Pressure
open Fold

variable {G : GaugeModel} {N : ℕ} [NeZero N] (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)
  (U : Field G N)

include tr

omit [NeZero N] in
theorem nonneg (f : Face N) : 0 ≤ energy G U f := by
  rcases f with ⟨⟨x,a,b⟩,h⟩
  simp only [energy]
  exact sub_nonneg.mpr ((le_abs_self _).trans (tr _))

theorem displaced (v : Site N) (a b : Fin 4) (h : a < b) :
    ∑ x : Site N, energy G U ⟨(x-v,a,b),h⟩ ≤ action G U := by
  let f : Site N → Face N := fun x => ⟨(x-v,a,b),h⟩
  have i : Function.Injective f := by
    intro x y e
    exact sub_left_inj.mp (congrArg (fun z : Face N => z.val.1) e)
  have l : ∑ p ∈ univ.image f, energy G U p ≤ action G U :=
    sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun p _ _ => nonneg tr U p)
  rwa [sum_image i.injOn] at l

theorem corners (a b : Fin 4) (h : a < b) :
    ∑ x : Site N, atCorner G x a b h U ≤ action G U := by
  have x := displaced tr U 0 a b h
  simp only [sub_zero] at x
  simp only [atCorner,← sum_div,sum_add_distrib,sub_sub]
  linarith only [x,displaced tr U (Pi.single a 1) a b h,displaced tr U (Pi.single b 1) a b h,
    displaced tr U (Pi.single a 1 + Pi.single b 1) a b h]

theorem total_marks : ∑ x : Site N, |mark G x U| ≤ 4*action G U := by
  have t : ∀ x : Site N, ∀ j, 0 ≤ sides G x j U := by
    intro x j
    have a := (tilt_bounds G tr x j U).2
    rw [tilt] at a
    linarith
  have e (x : Site N) : |mark G x U| ≤ sides G x false U + sides G x true U := by
    simpa only [mark,abs_of_nonneg (t x true),abs_of_nonneg (t x false)] using abs_sub (sides G x false U) (sides G x true U)
  refine (sum_le_sum fun x _ => e x).trans ?_
  simp only [sides,Bool.false_eq_true,↓reduceIte,sum_add_distrib]
  linarith only [corners tr U 0 2 (by decide),corners tr U 0 3 (by decide),
    corners tr U 1 2 (by decide),corners tr U 1 3 (by decide)]

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (β : ℝ)
include ct

theorem activity : count N * (∫ U, |mark G 0 U| ∂law G N β) ≤ 4*mean G N β := by
  let μ := law G N β
  let := probability (N := N) G ct β
  have i (x : Site N) : Integrable (fun U => |mark G x U|) μ :=
    (mark_cont ct x).abs.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have j : Integrable (fun U => action G U) μ :=
    (act_cont ct).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have e (x : Site N) : (∫ U, |mark G x U| ∂μ) = ∫ U, |mark G 0 U| ∂μ := by
    simpa only [translate_mark,add_zero] using translate_int x ct β (fun U => |mark G 0 U|)
  have h := integral_mono (integrable_finsetSum univ fun x _ => i x) (j.const_mul 4) (total_marks tr)
  rw [integral_finsetSum univ (fun x _ => i x),integral_const_mul] at h
  simp only [e,sum_const,card_univ,nsmul_eq_mul] at h
  exact h

theorem all_pairs (y : Site N) :
    count N * |pair G β y| ≤ 16 * mean G N β := by
  let := probability (N := N) G ct β
  let μ := law G N β
  have i : Integrable (fun U => |mark G 0 U|) μ :=
    (mark_cont ct 0).abs.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have j := ((mark_cont ct (0 : Site N)).mul (mark_cont ct y)).abs.integrable_of_hasCompactSupport
    (μ := μ) (HasCompactSupport.of_compactSpace _)
  have b : |pair G β y| ≤ 4 * (∫ U, |mark G 0 U| ∂μ) := by
    rw [← integral_const_mul]
    apply abs_integral_le_integral_abs.trans
    apply integral_mono j (i.const_mul 4)
    intro U
    change |mark G 0 U * mark G y U| ≤ 4 * |mark G 0 U|
    rw [abs_mul,mul_comm]
    exact mul_le_mul_of_nonneg_right (Local.mark_max tr y U) (abs_nonneg _)
  have h := mul_le_mul_of_nonneg_left b (count_pos N).le
  rw [mul_left_comm] at h
  exact h.trans ((mul_le_mul_of_nonneg_left (activity (N := N) tr ct β)
    (by norm_num : (0:ℝ) ≤ 4)).trans_eq (by ring))

#print axioms displaced
#print axioms total_marks
#print axioms activity
#print axioms all_pairs
end ObliqueWilson.Time.Pressure
