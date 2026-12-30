import WilsonStarMass

/-!
At identity exterior data, two incoming plaquettes bound
the loss in the mean trace of the corresponding links. The threshold
on β uses a fixed four-link Haar probability for every period.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N]

def link (i : Site N) (U : Field G N) :=
  (G.normalizedRealTrace (U i 1) + G.normalizedRealTrace (U i 0))/2

def cutoff (G : GaugeModel) := 192 / (ν G).real (good G)

variable (ct : Continuous G.normalizedRealTrace) (unit : G.normalizedRealTrace 1 = 1)
  (symm : SymmTrace G)
  (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)

include tr in
theorem action_right (i : Site N) (size : 2 ≤ N) (V : Field G N) :
    1-G.normalizedRealTrace (V i 1) ≤ action G (put i 1 V) := by
  let e (a : Fin 4) : Site N := Pi.single a 1
  have : Fact (1 < N) := ⟨size⟩
  have a : i-e 0 ≠ i := by
    intro h
    have z : e 0 = 0 := sub_eq_self.mp h
    have t := congrFun z 0
    simp [e] at t
  have b : i-e 0+e 1 ≠ i := by
    intro h
    have z : e 1 = e 0 := by
      calc
        _ = i-e 0+e 1-(i-e 0) := by abel
        _ = _ := by rw [h]; abel
    have t := congrFun z 0
    simp [e] at t
  let p : Face N := ⟨(i-e 0,0,1),show (0:Fin 4)<1 by decide⟩
  have h : energy G (put i 1 V) p = 1 - G.normalizedRealTrace (V i 1) := by
    change 1 - G.normalizedRealTrace (put i 1 V (i-e 0) 0 * put i 1 V (i-e 0+e 0) 1 *
      (put i 1 V (i-e 0+e 1) 0)⁻¹ * (put i 1 V (i-e 0) 1)⁻¹) = _
    simp [put,a,b]
  rw [← h,action]
  apply single_le_sum _ (mem_univ p)
  rintro ⟨⟨x,j,k⟩,l⟩ _
  apply sub_nonneg.mpr
  exact (abs_le.mp (tr _)).2

include tr symm in
theorem action_left (i : Site N) (size : 2 ≤ N) (V : Field G N) :
    1-G.normalizedRealTrace (V i 0) ≤ action G (put i 1 V) := by
  let e (a : Fin 4) : Site N := Pi.single a 1
  have : Fact (1 < N) := ⟨size⟩
  have a : i-e 1 ≠ i := by
    intro h
    have z : e 1 = 0 := sub_eq_self.mp h
    have t := congrFun z 1
    simp [e] at t
  have b : i-e 1+e 0 ≠ i := by
    intro h
    have z : e 0 = e 1 := by
      calc
        _ = i-e 1+e 0-(i-e 1) := by abel
        _ = _ := by rw [h]; abel
    have t := congrFun z 1
    simp [e] at t
  let p : Face N := ⟨(i-e 1,0,1),show (0:Fin 4)<1 by decide⟩
  have h : energy G (put i 1 V) p = 1 - G.normalizedRealTrace (V i 0) := by
    change 1 - G.normalizedRealTrace (put i 1 V (i-e 1) 0 * put i 1 V (i-e 1+e 0) 1 *
      (put i 1 V (i-e 1+e 1) 0)⁻¹ * (put i 1 V (i-e 1) 1)⁻¹) = _
    simp [put,a,b]
    exact symm _
  rw [← h,action]
  apply single_le_sum _ (mem_univ p)
  rintro ⟨⟨x,j,k⟩,l⟩ _
  apply sub_nonneg.mpr
  exact (abs_le.mp (tr _)).2

theorem scalar_pin {β a x : ℝ} (bp : 0 ≤ β) (low : 1-x ≤ a)
    (h : -1 ≤ x) (g : Prop) [Decidable g] (small : g → a ≤ 1/8) :
    β/64 * (if g then (1:ℝ) else 0) - 2 ≤
      Real.exp (β/4) * (Real.exp (-β*a)*x - (3/4)*Real.exp (-β*a)) := by
  rw [show Real.exp (-β*a)*x - (3/4)*Real.exp (-β*a) =
    Real.exp (-β*a)*(x-3/4) by ring,← mul_assoc,← Real.exp_add]
  split
  next yes =>
    have m := small yes
    have u : β/8 ≤ Real.exp (β/4 + -β*a) :=
      le_trans (by linarith only [mul_le_mul_of_nonneg_left m bp])
        (Real.add_one_le_exp _)
    have b : 1/8 ≤ x-3/4 := by linarith only [m,low]
    linarith only [mul_le_mul u b (by norm_num) (Real.exp_pos _).le]
  next =>
    rcases le_total (3/4) x with ok|ok
    · linarith only [mul_nonneg (Real.exp_pos (β/4 + -β*a)).le (sub_nonneg.mpr ok)]
    · have t : Real.exp (β/4 + -β*a) ≤ 1 :=
        Real.exp_le_one_iff.mpr (by nlinarith only [bp,low,ok])
      linarith only [mul_le_mul_of_nonpos_right t (sub_nonpos.mpr ok),h]

variable [SecondCountableTopology G.Carrier]

def avg (i : Site N) (β : ℝ) (f : Field G N → ℝ) (U : Field G N) :=
  (∫ V, weight β (put i U V) * f (put i U V) ∂base G N) /
  (∫ V, weight β (put i U V) ∂base G N)

include ct in
theorem partition_pos (i : Site N) (β : ℝ) (U : Field G N) :
    0 < ∫ V, weight β (put i U V) ∂base G N := by
  have h : Continuous (fun V => weight β (put i U V)) :=
    (weight_cont ct β).comp ((put_cont i).comp (continuous_const.prodMk continuous_id))
  apply (integral_pos_iff_support_of_nonneg (fun V => (Real.exp_pos _).le)
    (h.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))).mpr
  rw [show Function.support (fun V => Real.exp (-β * action G (put i U V))) = Set.univ from
    Set.eq_univ_of_forall (fun V => (Real.exp_pos _).ne'),measure_univ]
  exact zero_lt_one

include ct tr unit symm in
theorem pinned (i : Site N) (size : 2 ≤ N) {β : ℝ} (large : cutoff G ≤ β) :
    3/4 < avg i β (link (G := G) i) 1 := by
  classical
  have p := good_pos ct unit
  have bp : 0 ≤ β := (div_nonneg (by norm_num) p.le).trans large
  let μ := base G N
  let S := {V : Field G N | V i ∈ good G}
  have ms : MeasurableSet S := (open_good ct).measurableSet.preimage (measurable_pi_apply i)
  have a : Continuous (fun V : Field G N => put i 1 V) :=
    (put_cont i).comp (continuous_const.prodMk continuous_id)
  have cw := (weight_cont ct β).comp a
  have b : Continuous (link (G := G) i) := by unfold link; fun_prop
  have iw := cw.integrable_of_hasCompactSupport (μ := μ) (HasCompactSupport.of_compactSpace _)
  have il := (cw.mul (b.comp a)).integrable_of_hasCompactSupport (μ := μ)
    (HasCompactSupport.of_compactSpace _)
  have l := (integrable_const (μ := μ) (1:ℝ)).indicator ms
  have j := integral_mono (((l.const_mul (β/64)).sub (integrable_const (2:ℝ))))
    ((il.sub (iw.const_mul (3/4:ℝ))).const_mul (Real.exp (β/4))) fun V => by
      have e : link i (put i 1 V) = link i V := by simp [link,put]
      have low : 1-link i V ≤ action G (put i 1 V) := by
        unfold link
        linarith only [action_left symm tr i size V,action_right tr i size V]
      have bd : -1 ≤ link i V := by
        unfold link
        linarith only [(abs_le.mp (tr (V i 0))).1,(abs_le.mp (tr (V i 1))).1]
      have k := scalar_pin bp low bd (V ∈ S) (low_action unit i V)
      rw [← e] at k
      exact k
  have area : (∫ V, S.indicator (fun _ => (1:ℝ)) V ∂μ) = μ.real S := integral_indicator_one ms
  rw [integral_sub' (l.const_mul (β/64)) (integrable_const _),integral_const_mul,
    area,integral_const,show μ.real Set.univ = 1 by simp [μ],one_smul,
    integral_const_mul,integral_sub' il (iw.const_mul _),integral_const_mul] at j
  rw [avg,lt_div_iff₀ (partition_pos ct i β 1),← sub_pos]
  apply pos_of_mul_pos_right _ (Real.exp_pos (β/4)).le
  refine lt_of_lt_of_le ?_ j
  rw [show μ.real S = (ν G).real (good G) from good_mass i (open_good ct).measurableSet]
  linarith only [(div_le_iff₀ p).mp large]

#print axioms action_left
#print axioms action_right
#print axioms scalar_pin
#print axioms pinned
end ObliqueWilson.Local.Star
