import WilsonTimePower

/-!
Pairing against a slab prediction in either orientation. The
bilinear identities here use the original probability law.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  (cy : Cyclic G) (β : ℝ) [IsProbabilityMeasure (law G N β)]

def pred (L : Slab N) := probe L.depth ct β 3
def src (N : ℕ) : Obs G N := ⟨mark G 0,mark_cont ct _⟩

theorem pred_test (L : Slab N) (f : Obs G N) (hf : Kept L.depth (tailMask 3) f) :
    test (law G N β) f (pred ct β L) = test (law G N β) f (src ct N) :=
  project_test L.depth _ ct β (src ct N) f hf

theorem pred_power (L : Slab N) :
    test (law G N β) (pred ct β L) (pred ct β L) = powerAt L.depth β G 3 := by
  change (∫ U, predict L.depth β 3 U * predict L.depth β 3 U ∂law G N β) = _
  simp only [powerAt,sq]

def Within (L K : Slab N) := K.a ≤ L.a ∧ L.b ≤ K.b

omit [IsProbabilityMeasure (law G N β)] in
theorem pred_kept {L K : Slab N} (h : Within L K) :
    Kept K.depth (tailMask 3) (pred ct β L) := by
  intro U V
  apply predict_layer L.depth ct β (by decide)
  intro x hx
  have a := (L.exterior x).mp hx.ge
  have b := (K.exterior x).mpr ⟨h.1.trans a.1,a.2.trans h.2⟩
  simp [sew,tailMask,b]

theorem nested {L K : Slab N} (h : Within L K) :
    test (law G N β) (pred ct β L) (pred ct β K) = powerAt L.depth β G 3 := by
  rw [pred_test ct β K _ (pred_kept ct β h),
    ← pred_test ct β L _ (predict_keep _ _ _),pred_power]

theorem excess {L K : Slab N} (h : Within L K) :
    let u := pred ct β L
    let f := pred ct β K
    test (law G N β) (f-u) (f-u) = powerAt K.depth β G 3 - powerAt L.depth β G 3 := by
  let μ := law G N β
  let u := pred ct β L
  let f := pred ct β K
  change test μ (f-u) (f-u) = _
  rw [map_sub,symmetry μ (f-u) f,symmetry μ (f-u) u,map_sub,map_sub,symmetry μ f u]
  rw [show test μ u f = _ from nested ct β h,pred_power,pred_power]
  ring

variable (r : ZMod N)

def theta (f : Obs G N) : Obs G N :=
  ⟨fun U => f (Time.reflect r U),by
    apply f.continuous.comp
    unfold Time.reflect invert perm
    apply continuous_pi
    intro x
    apply continuous_pi
    intro i
    by_cases e : i = 2 <;> simp only [e,↓reduceIte] <;> fun_prop⟩

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem theta_sub (f g : Obs G N) : theta r (f-g) = theta r f - theta r g := rfl

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem theta_theta (f : Obs G N) : theta r (theta r f) = f := by
  ext U
  simp only [theta,ContinuousMap.coe_mk,invol]

include ct s cy

theorem isometry (f g : Obs G N) :
    test (law G N β) (theta r f) (theta r g) = test (law G N β) f g :=
  integral_rev r ct s cy β (fun U => g U * f U)

theorem adjoint (f g : Obs G N) :
    test (law G N β) f (theta r g) = test (law G N β) g (theta r f) := by
  rw [← isometry ct s cy β r f,theta_theta,symmetry]

theorem bound (f : Obs G N) :
    |test (law G N β) f (theta r f)| ≤ test (law G N β) f f := by
  let μ := law G N β
  have a := Orbit.cs β f (theta r f)
  rw [isometry ct s cy β r,← sq] at a
  exact le_of_sq_le_sq (by rwa [sq_abs]) ((square μ).pos f)

#print axioms nested
#print axioms excess
#print axioms isometry
#print axioms bound
end ObliqueWilson.Time
