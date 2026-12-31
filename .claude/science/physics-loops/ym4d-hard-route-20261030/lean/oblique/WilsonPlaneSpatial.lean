import WilsonPlaneCheap
import WilsonPlaneOptimal
import WilsonSliceAppend

/-! Spatial translations commute with both conditional expectations. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
open Curvature

def localMark (x : Site N) : Obs G N := ⟨mark G x,mark_cont ct _⟩

def lostAt (d : ℕ) (x : Site N) :=
  energyOf β (ahead ct β d (localMark ct x) - planeMean ct β (localMark ct x))

def singleLoss (N : ℕ) [NeZero N] (d a : ℕ) :=
  energyOf β (ahead ct β d (pastMark ct N a) - planeMean ct β (pastMark ct N a))

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem commute (R : Region N) (z : Spatial N)
    (h : ∀ x, R.has x ↔ R.has (z.val+x)) (U V : Field G N) :
    R.join (move z.val U) (move z.val V) = move z.val (R.join U V) := by
  funext x
  have k := h x
  unfold Region.has at k
  simp only [Region.join,sew,k,Fold.move]

theorem predict_move (R : Region N) (z : Spatial N)
    (h : ∀ x, R.has x ↔ R.has (z.val+x)) (U : Field G N) (a : ℕ) :
    R.given ct β (pastMark ct N a) (move z.val U) =
      R.given ct β (localMark ct (loc a z)) U := by
  simp only [Region.given,project,LinearMap.coe_mk,AddHom.coe_mk,
    ContinuousMap.coe_mk,marginal,pastMark,localMark]
  rw [← Transfer.translate_base z.val (fun V => weight β (R.join (move z.val U) V) *
    mark G (-Time.point a) (R.join (move z.val U) V)),
    ← Transfer.translate_base z.val (fun V => weight β (R.join (move z.val U) V))]
  simp only [commute R z h,Fold.weight,translate_action,translate_mark,loc,sub_eq_add_neg]

theorem spatial (d : ℕ) (x : Site N) :
    lostAt ct β d x = singleLoss ct β N d (lag x) := by
  obtain ⟨z,e⟩ := locate x
  have a (y : Site N) : (future N d).has y ↔ (future N d).has (z.val+y) := by
    simp only [in_future,Pi.add_apply,z.property,zero_add]
  have b (y : Site N) : (Strip.one N 0).has y ↔ (Strip.one N 0).has (z.val+y) := by
    simp only [Strip.has,Pi.add_apply,z.property,zero_add]
  unfold singleLoss lostAt energyOf ahead planeMean
  conv_rhs => rw [← translate_int z.val ct β]
  simp only [ContinuousMap.sub_apply,predict_move ct β _ z a,predict_move ct β _ z b,e]

omit [SecondCountableTopology G.Carrier] in
theorem reads_mark (x : Site N) {t : ℕ} (l : 5 ≤ lag x) (h : lag x+2 ≤ t)
    (fit : t+3 ≤ N) : (before N t).reads (localMark ct x) := by
  obtain ⟨z,e⟩ := locate x
  have a (y : Site N) : (before N t).has y ↔ (before N t).has (z.val+y) := by
    simp only [before,at_time,Pi.add_apply,z.property,zero_add]
  intro U V
  have b := mark_before ct l h fit (move z.val U) (move z.val V)
  change pastMark ct N (lag x) ((before N t).join (move z.val U) (move z.val V)) = _ at b
  rw [commute _ _ a] at b
  unfold loc at e
  simp only [pastMark,ContinuousMap.coe_mk,translate_mark,← sub_eq_add_neg,e] at b
  exact b

#print axioms predict_move
#print axioms spatial
#print axioms reads_mark
end ObliqueWilson.Time.SlabEnergy
