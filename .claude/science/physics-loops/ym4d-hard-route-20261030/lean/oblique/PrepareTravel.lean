import PrepareReach
import PrepareArray

/-! Six null directions suffice to reach every spatial displacement
of the array from tests within a fixed small box. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {K : ℝ}

def Covers (T : HermitianScalarTheory H) (K : ℝ) (n : ℕ) (a : Shift) : Prop :=
  ∀ b : Shift, (∀ u, 0 < u → ∀ j, |b u j| ≤ n / (24*u)) → Reach T K (a+b)

theorem starts : Covers T K 6 0 := by
  intro b h
  rw [zero_add]
  apply tiny_test
  intro u hu j
  refine (h u hu j).trans_eq ?_
  norm_num
  ring

theorem short_light {u : ℝ} (hu : 0 < u) (k : Fin 3) {s : ℝ} (hs : |s| = 1)
    (i : Short) (j : Fin 4) :
    |(i.val • ((1/216:ℝ) • light u k s)) j| ≤ 1 / (24*u) := by
  have b : |light u k s j| ≤ u⁻¹ := by
    cases j using Fin.cases with
    | zero => simp [light,abs_of_pos hu]
    | succ j =>
      simp only [light,Fin.cons_succ]
      split <;> simp [abs_div,hs,abs_of_pos hu,hu.le,one_div]
  simp only [Pi.smul_apply,smul_eq_mul,abs_mul,abs_of_pos (by norm_num : (0:ℝ) < 1/216)]
  refine (mul_le_mul i.property.le (mul_le_mul_of_nonneg_left b (by norm_num))
    (by positivity) (by norm_num)).trans_eq ?_
  ring

include hE in
theorem advance {n : ℕ} {a : Shift} (h : Covers T K (n+1) a)
    (k : Fin 3) {s : ℝ} (hs : |s| = 1) (t : ℝ) :
    Covers T K n (a + fun u => t • light u k s) := by
  intro b hb
  let d : Shift := fun u => (1/216:ℝ) • light u k s
  have g (u : ℝ) (hu : 0 < u) : GoodRay u (d u) := by
    intro p hp
    have e : freq (d u) p = 1/216 * freq (light u k s) p := by
      simp only [d,freq,Pi.smul_apply,smul_eq_mul]
      ring
    obtain ⟨m,r⟩ := light_cone hu k hs p hp
    rw [e]
    constructor
    · positivity
    · linarith [mul_nonneg hu.le m]
  have e : a + (fun u => t • light u k s) + b =
      fun u => (a+b) u + (216*t) • d u := by
    funext u
    simp only [Pi.add_apply,d,smul_smul,show (216*t)*(1/216) = t by ring]
    abel
  rw [e]
  apply reach_ray hE (a+b) d g
  intro i
  have f : (fun u => (a+b) u + i.val • d u) = a + (fun u => b u + i.val • d u) := by
    funext u
    simp only [Pi.add_apply,add_assoc]
  rw [f]
  apply h
  intro u hu j
  simp only [Pi.add_apply]
  refine (abs_add_le _ _).trans ((add_le_add (hb u hu j) (short_light hu k hs i j)).trans_eq ?_)
  rw [Nat.cast_succ,add_div]

def crossAxis (k : Fin 3) (t : ℝ) : Shift :=
  fun u => t • light u k 1 + (-t) • light u k (-1)

include hE in
theorem advance_two {n : ℕ} {a : Shift} (h : Covers T K (n+2) a)
    (k : Fin 3) (t : ℝ) : Covers T K n (a + crossAxis k t) := by
  rw [show crossAxis k t =
    (fun u => t • light u k 1) + (fun u => (-t) • light u k (-1)) from rfl,← add_assoc]
  exact advance hE (advance hE h k (by norm_num : |(1:ℝ)| = 1) t) k (by norm_num) (-t)

include hE in
theorem reach_spot (K : ℝ) (i : Site) : Reach T K (fun u => -spot u i) := by
  have a := advance_two hE (K := K) (n := 4) starts 0 (-4*i.1)
  have b := advance_two hE (n := 2) a 1 (-4*i.2.1)
  have c := advance_two hE (n := 0) b 2 (-4*i.2.2)
  have e : (fun u => -spot u i) = (0:Shift) + crossAxis 0 (-4*i.1) +
      crossAxis 1 (-4*i.2.1) + crossAxis 2 (-4*i.2.2) + 0 := by
    funext u
    ext j
    cases j using Fin.cases with
    | zero => simp [crossAxis,spot,light]
    | succ j =>
      simp only [crossAxis,Pi.add_apply,Pi.zero_apply,Pi.neg_apply,Pi.smul_apply,
        smul_eq_mul,spot,light,Fin.cons_succ]
      fin_cases j <;> norm_num [space,Fin.ext_iff] <;> ring
  rw [e]
  exact c 0 (by simp)

#print axioms advance
#print axioms advance_two
#print axioms reach_spot
end StressCharge.Preparation
