import WilsonPlaneFill

/-! A bound with the full exterior prescribed also holds with any
subset prescribed. Count only the sites that are actually replaced. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem fewer (D R : Region N) (dr : D.sub R) (f : Obs G N) {b : ℝ}
    (h : ∀ U, R.given ct β f U ≤ b) (U : Field G N) :
    D.given ct β f U ≤ b := by
  let w : Obs G N := ⟨weight β,weight_cont ct β⟩
  let g := R.avg (w*f)
  let z := R.avg w
  have k (V : Field G N) : g V ≤ b*z V := (div_le_iff₀ (R.pos ct β V)).mp (h V)
  have c : Continuous (D.join (G:=G) U) :=
    (sew_cont D.d D.k).comp (continuous_const.prodMk continuous_id)
  have a := integral_mono (integrable (base G N) (g.continuous.comp c))
    ((integrable _ (z.continuous.comp c)).const_mul b) (fun V => k (D.join U V))
  rw [integral_const_mul] at a
  change D.avg (R.avg (w*f)) U ≤ b * D.avg (R.avg w) U at a
  rw [D.tower R dr,D.tower R dr] at a
  exact (div_le_iff₀ (D.pos ct β U)).mpr a

def patch (G : GaugeModel) (S : Finset (Site N)) (O : Set G.Carrier) : Set (Field G N) :=
  Set.univ.pi fun x => if x ∈ S then Set.univ.pi fun _ => O else Set.univ

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem inside {S : Finset (Site N)} {O : Set G.Carrier} {V : Field G N}
    (e : V ∈ patch G S O) {x : Site N} (hx : x ∈ S) (a : Fin 4) : V x a ∈ O := by
  have h := e x (Set.mem_univ _)
  simp only [if_pos hx] at h
  exact h a (Set.mem_univ _)

variable (G) (S : Finset (Site N)) (O : Set G.Carrier)
omit [SecondCountableTopology G.Carrier] in
theorem measurable (o : IsOpen O) : MeasurableSet (patch G S O) := by
  apply MeasurableSet.pi Set.countable_univ
  intro x _
  split
  · exact MeasurableSet.pi Set.countable_univ fun _ _ => o.measurableSet
  exact MeasurableSet.univ

omit [SecondCountableTopology G.Carrier] in
theorem volume : (base G N).real (patch G S O) = ((haar G).real O ^ 4)^S.card := by
  let := show IsProbabilityMeasure (haar G) from ⟨Measure.haarMeasure_self⟩
  have b (x : Site N) :
      (Measure.pi fun _ : Fin 4 => haar G)
        (if x ∈ S then Set.univ.pi fun _ => O else Set.univ) =
      if x ∈ S then (haar G O)^4 else 1 := by
    by_cases h : x ∈ S <;> simp [h,Measure.pi_pi]
  simp only [Measure.real,base,patch,Measure.pi_pi,b]
  rw [← prod_filter,show univ.filter (fun x => x ∈ S) = S by ext; simp,prod_const]
  simp

#print axioms fewer
#print axioms inside
#print axioms volume
end ObliqueWilson.Time.SlabEnergy
