import WilsonScreenDegree

/-!
A cost for a fixed number of active sites. Neither the number of
summands nor the sum of their separate norms enters.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

theorem delta : 0 < gapStep β ∧ gapStep β ≤ 1 := by
  constructor
  · have e : gapStep β = 1/scale β := by change 1-(1-1/scale β) = _; ring
    rw [e]
    exact one_div_pos.mpr (scale_pos _)
  exact sub_le_self _ (choose β).pos

theorem lower {x : ℝ} (h : 0 ≤ x) (l : x ≤ 1) : Real.exp x ≤ (1+x)^2 := by
  have p : 0 < Real.exp (-(x/2)) := Real.exp_pos _
  have a : 1 ≤ (1+x)*Real.exp (-(x/2)) := by
    have b := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (-(x/2)))
      (show 0 ≤ 1+x by positivity)
    nlinarith only [b,mul_nonneg h (sub_nonneg.mpr l)]
  rw [Real.exp_neg,← div_eq_mul_inv,le_div_iff₀ (Real.exp_pos _),one_mul] at a
  calc
    _ = Real.exp (x/2) ^ 2 := by rw [sq,← Real.exp_add]; ring_nf
    _ ≤ _ := pow_le_pow_left₀ (Real.exp_pos _).le a _

def rate (β : ℝ) (k n : ℕ) := (gapStep β * k)^2 / (8*(n : ℝ))

theorem optimize {k n : ℕ} (kn : k ≤ n) (hn : 0 < n) :
    ∃ t : ℝ, 0 ≤ t ∧ (1+2*t^2)^n ≤
      Real.exp (-rate β k n) * ((1+t*gapStep β)^k)^2 := by
  let d := gapStep β
  have dp : 0 < d := (delta β).1
  have db : d ≤ 1 := (delta β).2
  have b : (k : ℝ) ≤ n := by exact_mod_cast kn
  have np : 0 < (n : ℝ) := by exact_mod_cast hn
  let t := d*k / (4*n)
  have tp : 0 ≤ t := by unfold t; positivity
  have tl : t ≤ 1 := by
    unfold t
    rw [div_le_iff₀ (by positivity)]
    nlinarith only [b,mul_le_mul_of_nonneg_right db (Nat.cast_nonneg (α := ℝ) k),np]
  refine ⟨t,tp,?_⟩
  have hi : 1+2*t^2 ≤ Real.exp (2*t^2) := by rw [add_comm]; exact Real.add_one_le_exp _
  have lo := lower (mul_nonneg tp dp.le) (mul_le_one₀ tl dp.le db)
  have e : (n : ℝ) * (2*t^2) = -rate β k n + k*(t*d) := by
    change (n : ℝ) * (2*(d*k/(4*n))^2) = -((d*k)^2/(8*n)) + k*(d*k/(4*n)*d)
    field_simp
    ring
  calc
    _ ≤ Real.exp (2*t^2)^n := pow_le_pow_left₀ (by positivity) hi n
    _ = Real.exp (-rate β k n) * Real.exp (t*d)^k := by
      rw [← Real.exp_nat_mul,e,Real.exp_add,Real.exp_nat_mul]
    _ ≤ Real.exp (-rate β k n) * ((1+t*d)^2)^k :=
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (Real.exp_pos _).le lo k)
        (Real.exp_pos _).le
    _ = _ := by rw [← pow_mul,mul_comm 2 k,pow_mul]

variable {β} {D : Finset (Face N)} {g : Obs G N}
  {ι : Type*} (I : Finset ι) (a : ι → ℝ) (u : ι → Obs G N)
  (sites : ι → Finset (Face N))

theorem homogeneous (hn : 2 ≤ N) (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (m : ∀ i ∈ I, Mode β D (sites i) (u i)) (k : ℕ)
    (size : ∀ i ∈ I, (sites i).card = k) (kn : k ≤ D.card) :
    let μ := law G N β
    let F := combine I a u
    test μ g F ^ 2 ≤ Real.exp (-rate β k D.card) * test μ g g * test μ F F := by
  let μ := law G N β
  let F := combine I a u
  by_cases hz : D.card = 0
  · simpa [rate,hz] using Orbit.cs β g F
  obtain ⟨t,tp,bd⟩ := optimize β kn (Nat.pos_of_ne_zero hz)
  let r := (1+t*gapStep β)^k
  have rp : 0 < r := by have := (delta β).1; unfold r; positivity
  have h := level I a u sites hn sep out m (coeff t) r (fun i hi => by rw [value,size i hi])
  change (r * test μ g F)^2 ≤ bill D (coeff t) * test μ g g * test μ F F at h
  rw [product_bill,mul_pow] at h
  have b := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right bd
    (show 0 ≤ test μ g g from (Wave.square μ).pos _))
    (show 0 ≤ test μ F F from (Wave.square μ).pos _)
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos rp)
  exact (h.trans b).trans_eq (by dsimp only [r,F,μ]; ring)

#print axioms lower
#print axioms optimize
#print axioms homogeneous
end ObliqueWilson.Response.Screen
