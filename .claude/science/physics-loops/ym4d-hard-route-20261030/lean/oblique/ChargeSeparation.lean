import ChargeGlue
import ChargeLaplace

/-! Apply the annulus estimate at an arithmetic progression of imaginary
times. The two boundary constants need only be fixed for one pair. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open StressCharge.Annulus
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {a b t c : ℝ} {x y : H} {g : RealVec4 → ℂ}

def Edge (z : ℂ) := ‖z‖ = 8 ∨ ‖z‖ = 1/8

def Joined (v : ℂ) (n : ℕ) (K : ℝ) : Prop :=
  ∃ f g : ℂ → ℂ, DifferentiableOn ℂ f south ∧ DifferentiableOn ℂ g north ∧
    (∀ z ∈ wide, z.im = 0 → f z = g z) ∧ f (-Complex.I) = v ∧
    (∀ z, Edge z → z.im ≤ 0 → ‖f z‖ ≤ K * Real.exp (-4 * n * angle z)) ∧
    (∀ z, Edge z → 0 ≤ z.im → ‖g z‖ ≤ K * Real.exp (-64 * n * angle z))

theorem gain_power (n : ℕ) : Real.exp (-(8*n * (11/20))) ≤ (1/16:ℝ)^n := by
  have e : 2 ≤ Real.exp 1 := by linarith [Real.add_one_le_exp 1]
  have q : Real.exp (-4) ≤ 1/16 := by
    rw [Real.exp_neg,inv_eq_one_div]
    apply one_div_le_one_div_of_le (by norm_num)
    have m := pow_le_pow_left₀ (by norm_num) e 4
    rw [← Real.exp_nat_mul] at m
    norm_num at m
    exact m
  apply le_trans _ (pow_le_pow_left₀ (Real.exp_pos _).le q n)
  rw [← Real.exp_nat_mul,Real.exp_le_exp]
  linarith [Nat.cast_nonneg (α := ℝ) n]

theorem joined_estimate {v : ℂ} {K : ℝ} {n : ℕ} (p : 0 ≤ K) (h : Joined v n K) :
    ‖v‖ ≤ K * (1/16)^n := by
  obtain ⟨f,g,s,d,a,m,l,u⟩ := h
  have e : ∀ z, Edge z → ‖joinOrders f g z‖ ≤ K * Real.exp (8*n * Annulus.rate (angle z)) := by
    intro z hz
    unfold joinOrders
    split
    next h =>
      have v : angle z ≤ 0 := div_nonpos_of_nonpos_of_nonneg h (norm_nonneg _)
      have q : Annulus.rate (angle z) = -angle z/2 := by
        unfold Annulus.rate
        split <;> linarith
      rw [q,show 8*n*(-angle z/2) = -4*n*angle z by ring]
      exact l z hz h
    next h =>
      have v := le_of_not_ge h
      have w : 0 ≤ angle z := div_nonneg v (norm_nonneg _)
      rw [Annulus.rate,if_pos w,show 8*n*(-8*angle z) = -64*n*angle z by ring]
      exact u z hz v
  have r := gain (s := 8*n) p (by positivity) (Annulus.join s d a) e
  rw [joinOrders,if_pos (by simp),m] at r
  exact r.trans (mul_le_mul_of_nonneg_left (gain_power n) p)

def Continuations (E : FourBorelSet → BddOp H) (t : ℝ) (x y : H) : Prop :=
  ∃ K : ℝ, 0 ≤ K ∧ ∀ᶠ n : ℕ in atTop, Joined (momentValue E t x y n) n K

theorem rapid_of_join (h : Continuations E t x y) : Rapid E t x y := by
  obtain ⟨K,p,e⟩ := h
  exact ⟨K,p,e.mono fun _ hn => joined_estimate p hn⟩

include hE in
theorem separation (ht : 0 < t) (h : t*b ≤ 1/2)
    (d : Dense {y | Continuations E t x y}) : E (low b) x = 0 :=
  laplace_zero hE ht h (d.mono fun _ hy => rapid_of_join hy)

#print axioms gain_power
#print axioms joined_estimate
#print axioms rapid_of_join
#print axioms separation
end StressCharge.Wightman
