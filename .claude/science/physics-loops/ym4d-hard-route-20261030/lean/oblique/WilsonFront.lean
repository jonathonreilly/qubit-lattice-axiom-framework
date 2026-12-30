import WilsonTransported
import WilsonContact
import WilsonStrip

/-!
At the last cut the relevant two-layer test is supported on
the exterior reached by the updates. Its pairing with a density
from the source layer is unchanged. All probabilities are Wilson
probabilities on the original torus.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave.Orbit
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] {b : ℕ}

theorem front {i j : ℕ} {x : Obs G N}
    (le : (4+2*j)*b ≤ i) (k : Kept d (tailMask i) x) (bp : 0 < b) :
    let f := source d ct β b
    test (law G N β) x (transported d ct β b j) = test (law G N β) x (f*f) := by
  classical
  let f := source d ct β b
  let μ := law G N β
  have step {K : ℕ → Bool} {g : Obs G N} {r s : ℕ} (a : inside d r g)
      (rs : r ≤ s) (si : s ≤ i) (w : K s) :
      test μ x (project d K ct β g) = test μ x g := by
    have y : inside d s g := fun U V e => a U V (fun z hz => e z (hz.trans rs))
    have sx : Kept d (extended K s) x := by
      apply Kept.mono d k
      intro t ht
      have p : i ≤ t := of_decide_eq_true ht
      simp [extended,si.trans p]
    rw [trim d K ct β y w,project_test _ _ _ _ _ _ sx]
  induction j with
  | zero =>
    have h : Kept d (walls b 0) (f*f : Obs G N) := by
      intro U V
      simp only [f,ContinuousMap.mul_apply,source_even d ct β bp U V]
    simp only [transported,compress,pow_zero,one_mul]
    rw [fixed d ct β h]
  | succ j ih =>
    have a : walls b 1 ((5+2*j)*b) :=
      decide_eq_true (show ∃ l, (5+2*j)*b = (1+2*l)*b from ⟨j+2,by ring⟩)
    have c : walls b 0 ((4+2*(j+1))*b) :=
      decide_eq_true (show ∃ l, (4+2*(j+1))*b = (0+2*l)*b from ⟨j+3,by ring⟩)
    have p := Nat.mul_le_mul_right b (by omega : 4+2*j ≤ 5+2*j)
    have q := Nat.mul_le_mul_right b (by omega : 5+2*j ≤ 4+2*(j+1))
    have g := transported_inside d ct β bp j
    have u := step g p (q.trans le) a
    have v := step (project_inside d ct β g p a) q le c
    rw [transported,compress,pow_succ',mul_assoc,Module.End.mul_apply]
    exact v.trans (u.trans (ih (p.trans (q.trans le))))

def stripResponse (symm : SymmTrace G) (r s : ℕ) : Obs G N :=
  ⟨response d (screen r s) β r,(model d (screen r s) ct symm β).q_cont r⟩

variable (symm : SymmTrace G)

omit [IsProbabilityMeasure (law G N β)] in
theorem response_kept {r s : ℕ} {K : ℕ → Bool} (kr : K r) (ks : K s) :
    Kept d K (stripResponse d ct β symm r s) := by
  have a := factors_keep (G := G) d (screen r s) β {r}
  have h : Kept d (screen r s) (stripResponse d ct β symm r s) := by
    intro U V
    change response d (screen r s) β r (sew d (screen r s) U V) = response d (screen r s) β r U
    simpa only [factors,prod_singleton] using a U V
  apply Kept.mono d h
  intro t ht
  simp only [screen,decide_eq_true_eq] at ht
  rcases ht with rfl|rfl <;> assumption

omit [IsProbabilityMeasure (law G N β)] in
theorem response_odd (r s : ℕ) (U : Field G N) :
    stripResponse d ct β symm r s (flip d r U) = -stripResponse d ct β symm r s U := by
  have h := (model d (screen r s) ct symm β).q_neg r U
  change response d (screen r s) β r (Fold.shift d (screen r s) r U) =
    -response d (screen r s) β r U at h
  rw [Fold.shift,if_pos (by simp [screen] : screen r s r)] at h
  exact h

def error (g x : Obs G N) := test (law G N β) g ((1-x)*(1-x))

theorem strip_bound {K : ℕ → Bool} (h : Grid K b) (j : ℕ)
    {s : ℕ} (le : (4+2*j)*b ≤ s) (ks : K s) :
    let f := source d ct β b
    exposure d ct β b symm K j ≤ error β (f*f) (stripResponse d ct β symm ((4+2*j)*b) s) := by
  let r := (4+2*j)*b
  let x := stripResponse d ct β symm r s
  let f := source d ct β b
  let g := transported d ct β b j
  let μ := law G N β
  let a := weakest d ct β symm K b (2*(j+2)+1)
  have kg : Kept d K g := Kept.mono d (compress_kept d ct β b j (f*f)) (h.sub 0)
  have l : test μ g (a*a) ≤ error β g x :=
    weighted_test d ct β h symm kg (transported_nn d ct β b j)
      (response_kept d ct β symm (h.keep _) ks) (4+2*j) j (by omega)
      (transported_flip d ct β h.pos symm j) (response_odd d ct β symm r s)
  have kx : Kept d (tailMask r) x :=
    response_kept d ct β symm (by simp [tailMask]) (by simpa [tailMask] using le)
  have k : Kept d (tailMask r) ((1-x)*(1-x) : Obs G N) := by
    intro U V
    simp only [ContinuousMap.mul_apply,ContinuousMap.sub_apply,ContinuousMap.one_apply,kx U V]
  have e : error β g x = error β (f*f) x := by
    rw [error,error,symmetry,symmetry μ (f*f)]
    exact front d ct β le_rfl k h.pos
  change test μ (f*f) (compress d ct β b j (a*a)) ≤ _
  rw [← compress_adj d ct β b j]
  exact l.trans e.le

#print axioms front
#print axioms strip_bound
end ObliqueWilson.Wave.Orbit
