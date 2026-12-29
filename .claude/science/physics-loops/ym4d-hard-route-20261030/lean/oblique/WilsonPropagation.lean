import WilsonWall
import WilsonBridge

/-!
Each reflection can reach the next wall only. Before reaching a
test on the exterior it cannot change the pairing with the test.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Wave
open Fold
variable {N : ℕ} {G : GaugeModel} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)]

def walls (b a r : ℕ) : Bool := by
  classical
  exact decide (∃ j : ℕ, r = (a+2*j)*b)

def walk (b : ℕ) : Module.End ℝ (Obs G N) :=
  reflect d (walls b 0) ct β * reflect d (walls b 1) ct β

theorem walk_iso (b : ℕ) (f : Obs G N) :
    (square (law G N β)).q (walk d ct β b f) = (square (law G N β)).q f := by
  rw [walk,Module.End.mul_apply,reflect_iso,reflect_iso]

theorem advance {i r : ℕ} {f g : Obs G N} (hf : inside d r f)
    (hg : Kept d (tailMask i) g) (hi : r ≤ i) {K : ℕ → Bool} (wall : K r) :
    inside d r (reflect d K ct β f) ∧
    test (law G N β) g (reflect d K ct β f) = test (law G N β) g f := by
  have a := trim d K ct β hf wall
  constructor
  · intro U V same
    have e : project d K ct β f U = project d K ct β f V := by
      rw [a]
      exact near d K ct β hf (fun x hx _ => same x hx) wall
    change (2:ℝ) * project d K ct β f U - f U = 2 * project d K ct β f V - f V
    rw [e,hf U V same]
  have h : Kept d (extended K r) g := by
    apply Kept.mono d hg
    intro k hk
    have v : i ≤ k := of_decide_eq_true hk
    simp [extended,hi.trans v]
  rw [reflect,LinearMap.sub_apply,LinearMap.smul_apply,Module.End.one_apply,map_sub,map_smul,
    a,project_test _ _ _ _ _ _ h,smul_eq_mul]
  ring

def source (b : ℕ) : Obs G N := ⟨predict d β (4*b),predict_cont d ct β _⟩
def probe (i : ℕ) : Obs G N := ⟨predict d β i,predict_cont d ct β i⟩

theorem propagate {b : ℕ} (bp : 0 < b) (i j : ℕ) (le : (4+2*j)*b ≤ i) :
    inside d ((4+2*j)*b) (((walk d ct β b)^j) (source d ct β b)) ∧
    test (law G N β) (probe d ct β i) (((walk d ct β b)^j) (source d ct β b)) =
      powerAt d β G i := by
  have keep : Kept d (tailMask i) (probe d ct β i) := predict_keep d β i
  induction j with
  | zero =>
    simp only [pow_zero,Module.End.one_apply,mul_zero,add_zero] at le ⊢
    constructor
    · exact fun _ _ same => predict_layer d ct β (by omega : 2 < 4*b) (fun x hx => same x hx.le)
    have a : Kept d (tailMask (4*b)) (probe d ct β i) := by
      apply Kept.mono d keep
      simp only [tailMask,decide_eq_true_eq]
      exact fun _ h => le.trans h
    change (∫ U, predict d β (4*b) U * predict d β i U ∂law G N β) = _
    rw [← test_prediction d ct β (4*b) (predict_cont d ct β i) a,
      test_prediction d ct β i (predict_cont d ct β i) keep]
    simp only [powerAt,sq]
  | succ j ih =>
    let t := (5+2*j)*b
    have a : (4+2*j)*b ≤ t := Nat.mul_le_mul_right _ (by omega)
    have h : t ≤ (4+2*(j+1))*b := Nat.mul_le_mul_right _ (by omega)
    obtain ⟨x,y⟩ := ih (a.trans (h.trans le))
    have u : walls b 1 t := by
      classical
      exact decide_eq_true (show ∃ l, t = (1+2*l)*b from ⟨j+2,by unfold t; ring⟩)
    have v : walls b 0 ((4+2*(j+1))*b) := by
      classical
      exact decide_eq_true (show ∃ l, (4+2*(j+1))*b = (0+2*l)*b from ⟨j+3,by ring⟩)
    obtain ⟨x₁,y₁⟩ := advance d ct β
      (fun U V eq => x U V (fun z hz => eq z (hz.trans a))) keep (h.trans le) u
    obtain ⟨x₂,y₂⟩ := advance d ct β
      (fun U V eq => x₁ U V (fun z hz => eq z (hz.trans h))) keep le v
    rw [pow_succ',Module.End.mul_apply]
    exact ⟨x₂,y₂.trans (y₁.trans y)⟩

#print axioms walk_iso
#print axioms advance
#print axioms propagate
end ObliqueWilson.Wave
