import WilsonScreenGradient
import WilsonScreenLayer
import WilsonChain

/-!
Apply the gradient bound directly to the conditional prediction.
D and I are free choices on each layer.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (d : Depth N)

theorem tower {t z : ℕ} (le : t ≤ z) :
    test (law G N β) (Wave.probe d ct β z) (Wave.probe d ct β t) = powerAt d β G z := by
  have keep : Kept d (tailMask z) (Wave.probe d ct β z) := predict_keep d β z
  have h : Kept d (tailMask t) (Wave.probe d ct β z) := by
    apply Kept.mono d keep
    simp only [tailMask,decide_eq_true_eq]
    exact fun _ k => le.trans k
  change (∫ U, predict d β t U * predict d β z U ∂law G N β) = _
  rw [← test_prediction d ct β t (predict_cont d ct β z) h,
    test_prediction d ct β z (predict_cont d ct β z) keep]
  simp only [powerAt,sq]

theorem drop_norm {t z : ℕ} (le : t ≤ z) :
    let v := Wave.probe d ct β t - Wave.probe d ct β z
    test (law G N β) v v = powerAt d β G t - powerAt d β G z := by
  let μ := law G N β
  let f := Wave.probe d ct β t
  let g := Wave.probe d ct β z
  change test μ (f-g) (f-g) = _
  rw [map_sub,symmetry μ (f-g) f,symmetry μ (f-g) g,map_sub,map_sub,
    symmetry μ f g,tower β d (le_refl t),tower β d le,tower β d (le_refl z)]
  ring

def saving (t : ℕ) (D : Finset (Face N)) (I : Face N → Move) :=
  let f := Wave.probe d ct β t
  firstEnergy β D I f ^ 2 / (expense β D I f + secondEnergy β D I f)

theorem jump_loss {t z : ℕ} (lt : t < z) {D : Finset (Face N)}
    (h : onLayer d t D) (I : Face N → Move) :
    powerAt d β G z + saving β d t D I ≤ powerAt d β G t := by
  let μ := law G N β
  let f := Wave.probe d ct β t
  let g := Wave.probe d ct β z
  have out (p) (hp : p ∈ D) : outside p g :=
    outside_kept p d (tailMask z) (predict_keep d β z)
      (by simp [tailMask,h.2 p hp,not_le.mpr lt])
  have e := gradient β D I f h.1 out
  have a : 0 ≤ expense β D I f + secondEnergy β D I f := by
    rw [← exact_cost β D I f h.1]
    exact (Wave.square _).pos _
  rw [add_comm,← le_sub_iff_add_le,← drop_norm β d lt.le]
  change firstEnergy β D I f ^ 2 / _ ≤ test μ (f-g) (f-g)
  rcases a.eq_or_lt with k|k
  · rw [← k,div_zero]
    exact (Wave.square μ).pos _
  rw [div_le_iff₀ k,mul_comm]
  exact e

#print axioms tower
#print axioms drop_norm
#print axioms jump_loss
end ObliqueWilson.Response.Screen
