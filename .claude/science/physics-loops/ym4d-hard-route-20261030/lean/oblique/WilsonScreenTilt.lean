import WilsonScreenOverlap

/-!
Positive reweighting for an eigenfunction of the six-move sum.
The eigenvalue parameter l is for the average.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (p : Face N)
variable (l : ℝ)

def tiltAt : Obs G N :=
  1 + (l/4) • common β p - (1/24:ℝ) • back β p (common β p)

theorem tilt_nn (hn : 2 ≤ N) (hl : -1 ≤ l) (U : Field G N) :
    0 ≤ tiltAt β p l U := by
  obtain ⟨a,b⟩ := common_bounds β p U
  simp only [tiltAt,ContinuousMap.sub_apply,ContinuousMap.add_apply,
    ContinuousMap.one_apply,ContinuousMap.smul_apply,smul_eq_mul]
  linarith only [mul_le_mul_of_nonneg_right hl a,b,back_le β p hn U]

theorem ordered {f g : Obs G N} (h : ∀ U, f U ≤ g U) :
    test (law G N β) 1 f ≤ test (law G N β) 1 g := by
  apply integral_mono (mul_int _ f 1) (mul_int _ g 1)
  intro U
  exact mul_le_mul_of_nonneg_right (h U) zero_le_one

variable {g f : Obs G N}

theorem average (h : outside p g) (hg : ∀ U, 0 ≤ g U) :
    test (law G N β) 1 g ≤ 7 * test (law G N β) 1 (common β p * g) := by
  have b := ordered β (f := (13:ℝ) • g)
    (g := (49:ℝ) • (common β p * g) + back β p 1 * g) (by
      intro U
      simp only [ContinuousMap.add_apply,ContinuousMap.smul_apply,
        ContinuousMap.mul_apply,smul_eq_mul]
      linarith only [mul_le_mul_of_nonneg_right (tangent β p U) (hg U)])
  rw [map_smul,map_add,map_smul,unchanged_mass β p _ h,one_mul,
      smul_eq_mul,smul_eq_mul] at b
  linarith

def modeAt (f : Obs G N) := forward β p f = (6*l) • f

theorem hold (h : outside p g) (m : modeAt β p l f) :
    test (law G N β) f (tiltAt β p l * g) = test (law G N β) f g := by
  rw [tiltAt,sub_mul,add_mul,one_mul,smul_mul_assoc,smul_mul_assoc,
    map_sub,map_add,map_smul,map_smul,six_pair β p _ _ h,m,map_smul,symmetry _ (_ * g) f]
  simp only [smul_eq_mul]
  ring

def speed (l : ℝ) := 1 - (1-l)/28

theorem contract (hl : l ≤ 1) (h : outside p g) (hg : ∀ U, 0 ≤ g U) :
    test (law G N β) 1 (tiltAt β p l * g) ≤ speed l * test (law G N β) 1 g := by
  rw [tiltAt,sub_mul,add_mul,one_mul,smul_mul_assoc,smul_mul_assoc,
    map_sub,map_add,map_smul,map_smul,unchanged_mass β p _ h]
  simp only [smul_eq_mul,speed]
  linarith only [mul_le_mul_of_nonneg_left (average β p h hg) (sub_nonneg.mpr hl)]

#print axioms tilt_nn
#print axioms average
#print axioms hold
#print axioms contract
end ObliqueWilson.Response.Screen
