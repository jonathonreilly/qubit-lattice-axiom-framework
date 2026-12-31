import WilsonPlaneTrial

/-!
The endpoint-normalized positive weight can integrate out an
arbitrary perturbation on the interior. Only the two original
block entropies enter the variational comparison.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (m : Diagram N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def wager (R : Region N) (f : Obs G N) (p : ∀ U, 0 < f U) : Obs G N :=
  let a := R.density ct β
  let g := R.avg f
  let h : ∀ U, 0 < g U := marginal_pos _ _ f.continuous p
  ⟨fun U => f U * (a U / g U) / joint m ct β U,
    (f.continuous.mul (a.continuous.div g.continuous (fun U => (h U).ne'))).div
      (joint m ct β).continuous (fun U => (joint_pos _ _ _ U).ne')⟩

theorem fair (R : Region N) (f : Obs G N) (p : ∀ U, 0 < f U) :
    trial m ct β (wager m ct β R f p) = 1 := by
  let a := R.density ct β
  let g := R.avg f
  have h : ∀ U, 0 < g U := marginal_pos _ _ f.continuous p
  have ka : R.reads a := marginal_kept _ _ _
  have kg : R.reads g := R.reads_avg _
  let t : Obs G N :=
    ⟨fun U => a U / g U,a.continuous.div g.continuous (fun U => (h U).ne')⟩
  have kt : R.reads t := fun U V => congrArg₂ (· / ·) (ka U V) (kg U V)
  have r (U) : joint m ct β U * wager m ct β R f p U = f U * t U :=
    mul_div_cancel₀ _ (joint_pos _ _ _ U).ne'
  have e (U) : marginal R.d R.k f U * t U = a U :=
    mul_div_cancel₀ _ (h U).ne'
  have v := marginal_int R.d R.k (weight_cont ct β)
    (f := fun _ => (1:ℝ)) continuous_const (fun _ _ => rfl)
  simp only [mul_one] at v
  rw [value]
  simp_rw [r]
  rw [← marginal_int R.d R.k f.continuous t.continuous kt]
  simp_rw [e]
  exact (div_eq_iff (Z_pos G ct N β).ne').mpr (by rw [one_mul]; exact v)

variable [IsProbabilityMeasure (law G N β)]

theorem pay (R : Region N) (sub : R.sub m.D)
    (f h : Obs G N) (p : ∀ U, 0 < f U) (v : ∀ U, h U ≤ Real.log (f U)) :
    trial m ct β h - meanLog β (R.avg f) ≤
      m.D.entropy ct β + m.A.entropy ct β - m.E.entropy ct β - R.entropy ct β := by
  have s : ∀ U, 0 < R.avg f U := marginal_pos _ _ f.continuous p
  let u : Obs G N := ⟨fun U => Real.log (R.avg f U),
    (R.avg f).continuous.log (fun U => (s U).ne')⟩
  have k : R.reads u := fun U V => congrArg Real.log (R.reads_avg f U V)
  have b := ordered m ct β (f := h + R.logD ct β - u -
      (m.D.logD ct β + m.A.logD ct β - m.E.logD ct β))
      (g := wager m ct β R f p - 1) (fun U => by
    have a := R.pos ct β U
    have d := m.D.pos ct β U
    have y := m.A.pos ct β U
    have z := m.E.pos ct β U
    have j := Real.log_le_sub_one_of_pos
      (div_pos (mul_pos (p U) (div_pos a (s U))) (mul_pos d (div_pos y z)))
    rw [Real.log_div (mul_pos (p U) (div_pos a (s U))).ne' (mul_pos d (div_pos y z)).ne',
      Real.log_mul (p U).ne' (div_pos a (s U)).ne',Real.log_div a.ne' (s U).ne',
      Real.log_mul d.ne' (div_pos y z).ne',Real.log_div y.ne' z.ne'] at j
    refine le_trans ?_ j
    change h U + Real.log (R.density ct β U) - Real.log (R.avg f U) -
      (Real.log (m.D.density ct β U) + Real.log (m.A.density ct β U) -
        Real.log (m.E.density ct β U)) ≤ _
    linarith only [v U])
  rw [map_sub,map_sub,map_add,map_sub,map_add,map_sub,fair,mass,
    left m ct β (R.reads_mono _ sub (R.log_reads ct β)),
    left m ct β (R.reads_mono _ sub k),left m ct β (m.D.log_reads ct β),
    right m ct β (m.A.log_reads ct β),
    right m ct β (m.E.reads_mono _ m.ea (m.E.log_reads ct β))] at b
  change trial m ct β h + R.entropy ct β - meanLog β (R.avg f) -
    (m.D.entropy ct β + m.A.entropy ct β - m.E.entropy ct β) ≤ 1 - 1 at b
  linarith only [b]

#print axioms fair
#print axioms pay
end ObliqueWilson.Time.Information.Junction
