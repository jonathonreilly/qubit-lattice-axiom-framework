import WilsonPlanePlan

/-! Redraw the right region after fixing its intersection
with the retained region. No extra entropy cost per cut. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
variable {ct : Continuous G.normalizedRealTrace} {β : ℝ}
  [IsProbabilityMeasure (law G N β)] (Q : Plan ct N β)

def correct (A : Region N) := ∀ f : Obs G N, A.reads f → Q.val f = expect β f

theorem smaller {A B : Region N} (h : correct Q A) (a : B.sub A) : correct Q B :=
  fun f u => h f (B.reads_mono _ a u)

variable (m : Diagram N) (h : correct Q m.A)
include h

theorem exact_right (f : Obs G N) (hf : m.A.reads f) :
    Q.val (step ct β m f) = expect β f := by
  rw [on_right ct β m hf,h _ (m.E.reads_mono _ m.ea (project_kept _ _ _ _ _)),
    integral_eq,integral_eq,m.E.mean]

def redraw (h : correct Q m.A) : Plan ct N β where
  val := Q.val.comp (step ct β m)
  order e := Q.order (monotone_step ct β m e)
  mass := by simp only [LinearMap.comp_apply,unit_step,Q.mass]
  price f p a := by
    let k := kernel ct β m
    let t := m.D.avg f
    have pt (U) : 0 < t U := marginal_pos _ _ f.continuous p _
    have pk (U) : 0 < k U := kp ct β m U
    have v (U) : 0 < (k*t) U := mul_pos (pk U) (pt U)
    have e : logs (k*t) v = logs k pk + logs t pt := by
      ext U
      exact Real.log_mul (pk U).ne' (pt U).ne'
    have b := Q.price (k*t) v ((preserve ct β m f).trans a)
    have w := Q.order (g:=logs t pt) (jensen ct β m p)
    have r : m.A.reads (logs k pk) := log_kept _ (seen ct β m) pk
    rw [e,map_add,h _ r] at b
    rw [map_sub,map_sub,exact_right Q m h _ r] at w
    rw [LinearMap.comp_apply]
    linarith only [w,b]

theorem right_correct : correct (redraw Q m h) m.A := exact_right Q m h

theorem kept {f : Obs G N} (hf : m.D.reads f) : (redraw Q m h).val f = Q.val f := by
  change Q.val (step ct β m f) = _
  rw [stay ct β m hf]

theorem pair {f g : Obs G N} (hf : m.D.reads f) (hg : m.A.reads g)
    (read : Q.val (f*m.E.given ct β g) =
      expect β (f*m.E.given ct β g)) :
    (redraw Q m h).val (f*g) = trial m ct β (f*g) := by
  change Q.val (step ct β m (f*g)) = _
  rw [separated m ct β hf hg,mul_comm f g,fixed_left ct β m hf,on_right ct β m hg,
    mul_comm _ f,read,integral_eq]
  exact symmetry _ _ _

#print axioms redraw
#print axioms right_correct
#print axioms pair
end ObliqueWilson.Time.Information.Patch
