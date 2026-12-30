import WilsonSliceEndpoints

/-!
For an interval of width t, control the entropy difference
between the two arcs by the squared integral and the bulk term.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (L : Slab N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem low_density :
    L.around.density ct β = path L.depth β ct true * part L.depth ct β false := by
  rw [(ends_low L).decompose ct β]
  congr 1
  ext U
  change (∫ V, piece L.depth β true (L.around.join U V) ∂base G N) =
    ∫ V, piece L.depth β true (sew L.depth wall U V) ∂base G N
  apply integral_congr_ae
  filter_upwards with V
  apply localize
  intro x hx
  have e : 3 ≤ L.depth.r x := hx
  simp only [Slab.around,Region.join,sew,wall,decide_eq_true_eq]
  split_ifs <;> first | rfl | omega

theorem high_density :
    L.closed.density ct β = path L.depth β ct false * part L.depth ct β true := by
  have t : L.closed.reads (part L.depth ct β true) := by
    intro U V
    apply localize
    intro x hx
    have e : 3 ≤ L.depth.r x := hx
    simp [Slab.closed,sew,tailMask,e]
  have e : (⟨weight β,weight_cont ct β⟩ : Obs G N) =
      part L.depth ct β false * part L.depth ct β true := by
    ext U
    rw [mul_comm]
    exact (pieces L.depth β U).symm
  rw [Region.density,e,L.closed.extract _ _ t,(ends_all L).lower_avg ct β]

theorem price_point (U : Field G N) :
    L.around.logD ct β U - L.closed.logD ct β U - Real.log (weight β U) +
        2 * Real.log (piece L.depth β true U) =
      logPath L.depth ct β true U - logPath L.depth ct β false U := by
  have a (up) : 0 < piece L.depth β up U := Real.exp_pos _
  simp only [Region.logD,logPath,ContinuousMap.coe_mk,low_density L ct β,high_density L ct β,
    ContinuousMap.mul_apply,part]
  rw [← pieces L.depth β U,
    Real.log_mul (path_pos L.depth β ct true U).ne' (a false).ne',
    Real.log_mul (path_pos L.depth β ct false U).ne' (a true).ne',
    Real.log_mul (a true).ne' (a false).ne']
  ring

variable [IsProbabilityMeasure (law G N β)]

include ct in
theorem log_int (up : Bool) :
    Integrable (fun U => Real.log (piece L.depth β up U)) (law G N β) :=
  integrable _ ((piece_cont L.depth β ct up).log fun _ => (Real.exp_pos _).ne')

theorem price {t : ℕ} (e : L.b = L.a + t) :
    J ct β N (N-t+1) - J ct β N (t+1) - J ct β N N + 2*bulk L ct β ≤
      Real.log (doubled L.depth ct β) - Real.log (Split.Z G N β) := by
  let μ := law G N β
  have a := jensen L.depth ct β
  have b : Integrable (fun U => L.around.logD ct β U - L.closed.logD ct β U) μ :=
    (integrable μ (L.around.logD ct β).continuous).sub (integrable μ (L.closed.logD ct β).continuous)
  have c : Integrable (fun U => Real.log (weight β U)) μ :=
    integrable μ ((weight_cont ct β).log fun _ => (Real.exp_pos _).ne')
  have v : Integrable (fun U => L.around.logD ct β U - L.closed.logD ct β U -
      Real.log (weight β U)) μ := b.sub c
  simp_rw [← price_point L ct β] at a
  rw [integral_add v ((log_int L ct β true).const_mul _),integral_const_mul,integral_sub b c,
    integral_sub (integrable μ (L.around.logD ct β).continuous)
      (integrable μ (L.closed.logD ct β).continuous),← J_all ct β N] at a
  change L.around.entropy ct β - L.closed.entropy ct β - J ct β N N + 2*bulk L ct β ≤ _ at a
  have := L.right
  rwa [Slab.count_back,Slab.count,show N-L.b+L.a+1=N-t+1 by omega,show L.b-L.a+1=t+1 by omega] at a

#print axioms low_density
#print axioms high_density
#print axioms price_point
#print axioms price
end ObliqueWilson.Time.Information
