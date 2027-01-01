import Thermal.OneRatio
import Thermal.GaussianShift
import Thermal.Swap

/-! Marginalize the square of a cylinder amplitude over one link
on the second boundary. The inverse in the translation permits
the use of left invariance in both integrations. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}

def hideAt (e : Edge R) : C((Slice R × Slice R) × SU2,Slice R × Slice R) :=
  ⟨fun z => (z.1.1,(rotateLink e z.2)⁻¹ * z.1.2),by
    have h := rotate_continuous e
    fun_prop⟩

def hidden (e : Edge R) (k : PairFn (Slice R)) : PairFn (Slice R) :=
  let f := average linkHaar (hideAt e) (k^2)
  ⟨fun z => √(f z),f.continuous.sqrt⟩

def put (e : Edge R) (g : SU2) (z : Slice R × Slice R) := hideAt e (z,g)

def FixedAt (e : Edge R) (k : PairFn (Slice R)) :=
  ∀ g z, k (put e g z) = k z

def StrictAmp (k : PairFn (Slice R)) := ∀ z, 0 < k z

theorem hidden_square (e : Edge R) (k : PairFn (Slice R)) (z) :
    hidden e k z ^ 2 = ∫ g, k (put e g z) ^ 2 ∂linkHaar :=
  Real.sq_sqrt (integral_nonneg fun _ => sq_nonneg _)

theorem hidden_pos (e : Edge R) {k : PairFn (Slice R)} (hk : StrictAmp k) :
    StrictAmp (hidden e k) := by
  intro z
  have hc : Continuous (fun g => k (put e g z) ^ 2) := by unfold put; fun_prop
  exact Real.sqrt_pos.mpr (integral_pos_of_integrable_nonneg_nonzero (x := 1) hc
    (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (fun g => sq_nonneg _) (sq_pos_of_pos (hk _)).ne')

theorem rotate_mul (e : Edge R) (h g : SU2) :
    rotateLink e (h*g) = rotateLink e h * rotateLink e g := by
  funext f
  by_cases hf : f = e <;> simp [rotateLink,hf]

theorem hidden_fixed (e : Edge R) (k : PairFn (Slice R)) : FixedAt e (hidden e k) := by
  intro h z
  have he (g) : put e g (put e h z) = put e (h*g) z := by
    simp [put,hideAt,rotate_mul,mul_assoc]
  change √(∫ g, k (put e g (put e h z)) ^ 2 ∂linkHaar) =
    √(∫ g, k (put e g z) ^ 2 ∂linkHaar)
  simp_rw [he]
  rw [integral_mul_left_eq_self (fun g => k (put e g z) ^ 2) h]

theorem hidden_keeps (e f : Edge R) {k : PairFn (Slice R)} (hf : FixedAt f k) :
    FixedAt f (hidden e k) := by
  by_cases hh : e = f
  · subst f
    exact hidden_fixed _ _
  intro h z
  have he (g) : put e g (put f h z) = put f h (put e g z) := by
    have hc : rotateLink f h * rotateLink e g = rotateLink e g * rotateLink f h := by
      funext i
      by_cases hi : i = e
      · subst i; simp [rotateLink,hh]
      · simp [rotateLink,hi]
    simp only [put,hideAt,ContinuousMap.coe_mk,← mul_assoc,← mul_inv_rev,hc]
  change √(∫ g, k (put e g (put f h z)) ^ 2 ∂linkHaar) =
    √(∫ g, k (put e g z) ^ 2 ∂linkHaar)
  simp_rw [he,hf _ _]

#print axioms hidden_square
#print axioms hidden_pos
#print axioms rotate_mul
#print axioms hidden_fixed
#print axioms hidden_keeps
end
end GapChain.Thermal
