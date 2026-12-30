import WilsonTimeTest

/-!
A single open neighborhood works on every lattice size.
Compute the exact Haar cost of imposing it on all links.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Topology
namespace ObliqueWilson.Time.Pressure
open Fold

variable {G : GaugeModel} (ct : Continuous G.normalizedRealTrace)
  (unit : G.normalizedRealTrace 1 = 1)

def small (G : GaugeModel) (O : Set G.Carrier) (δ : ℝ) : Prop :=
  ∀ x ∈ O, ∀ y ∈ O, ∀ z ∈ O, ∀ w ∈ O, 1-G.normalizedRealTrace (x*y*z⁻¹*w⁻¹) ≤ δ

include ct unit in
theorem patch {δ : ℝ} (p : 0 < δ) :
    ∃ O : Set G.Carrier, IsOpen O ∧ 1 ∈ O ∧ small G O δ := by
  let f : (G.Carrier × G.Carrier) × (G.Carrier × G.Carrier) → ℝ :=
    fun t => 1 - G.normalizedRealTrace (t.1.1*t.1.2*t.2.1⁻¹*t.2.2⁻¹)
  have c : Continuous f := continuous_const.sub (ct.comp (by fun_prop))
  have h : f ((1,1),(1,1)) < δ := by simpa [f,unit]
  obtain ⟨A,ha,B,hb,k⟩ := mem_nhds_prod_iff.mp
    (c.continuousAt.preimage_mem_nhds (gt_mem_nhds h))
  obtain ⟨U,V,u,a,v,b,e⟩ := mem_nhds_prod_iff'.mp ha
  obtain ⟨W,X,w,d,x,g,r⟩ := mem_nhds_prod_iff'.mp hb
  refine ⟨(U ∩ V) ∩ (W ∩ X),(u.inter v).inter (w.inter x),⟨⟨a,b⟩,⟨d,g⟩⟩,?_⟩
  intro l hl m hm n hn t ht
  have low : f ((l,m),(n,t)) < δ :=
    k ⟨e (show (l,m) ∈ U ×ˢ V from ⟨hl.1.1,hm.1.2⟩),
      r (show (n,t) ∈ W ×ˢ X from ⟨hn.2.1,ht.2.2⟩)⟩
  exact low.le

variable (N : ℕ) [NeZero N] (G : GaugeModel) (O : Set G.Carrier)

def box : Set (Field G N) :=
  Set.univ.pi fun _ => Set.univ.pi fun _ => O

theorem box_meas (h : IsOpen O) : MeasurableSet (box N G O) :=
  MeasurableSet.pi Set.countable_univ fun _ _ =>
    MeasurableSet.pi Set.countable_univ fun _ _ => h.measurableSet

theorem volume_eq : (base G N).real (box N G O) =
    ((haar G).real O ^ 4) ^ Fintype.card (Site N) := by
  let := show IsProbabilityMeasure (haar G) from ⟨Measure.haarMeasure_self⟩
  simp [Measure.real,base,box,Measure.pi_pi]

theorem volume_pos (h : IsOpen O) (a : 1 ∈ O) : 0 < (haar G).real O := by
  let := show IsProbabilityMeasure (haar G) from ⟨Measure.haarMeasure_self⟩
  have : Measure.IsOpenPosMeasure (haar G) := by unfold haar; infer_instance
  exact ENNReal.toReal_pos (ne_of_gt (h.measure_pos _ ⟨1,a⟩)) (measure_ne_top _ _)

#print axioms patch
#print axioms box_meas
#print axioms volume_eq
#print axioms volume_pos
end ObliqueWilson.Time.Pressure
