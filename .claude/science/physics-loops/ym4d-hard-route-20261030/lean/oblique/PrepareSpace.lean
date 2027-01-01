import PreparePath
import ChargeReal

/-! Geometry of the translated array. Neighboring sites have equal time
and spacing 8/u. Four pairs of null segments join them. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

def space (i : Site) : Fin 3 → ℕ := ![i.1,i.2.1,i.2.2]

def spot (u : ℝ) (i : Site) : RealVec4 :=
  Fin.cons 0 fun k => (space i k : ℝ) * (8/u)

def light (u : ℝ) (k : Fin 3) (s : ℝ) : RealVec4 :=
  Fin.cons (u⁻¹) fun j => if j = k then s/u else 0

def Far (u : ℝ) (a b : RealVec4) : Prop :=
  ∃ k : Fin 3, 4/u + |a 0 - b 0| < |a k.succ - b k.succ|

theorem spot_add (u : ℝ) (i j : Site) : spot u (i+j) = spot u i + spot u j := by
  ext k
  cases k using Fin.cases with
  | zero => simp [spot]
  | succ k =>
    simp only [Pi.add_apply,spot,Fin.cons_succ]
    fin_cases k <;> simp [space,add_mul]

theorem step_light (u : ℝ) (a : Site) (ha : AxisStep a) :
    ∃ k, spot u a = (4:ℕ) • (light u k 1 - light u k (-1)) := by
  rcases ha with rfl|rfl|rfl
    <;> [refine ⟨0,?_⟩; refine ⟨1,?_⟩; refine ⟨2,?_⟩]
  all_goals
    ext j
    cases j using Fin.cases with
    | zero => simp [spot,light]
    | succ j =>
      simp only [Pi.smul_apply,Pi.sub_apply,spot,light,Fin.cons_succ,nsmul_eq_mul]
      fin_cases j <;> norm_num [space,Fin.ext_iff]
      ring

theorem separate_index {i j : Site} (h : i ≠ j) :
    ∃ k, 1 ≤ |(space i k : ℝ) - space j k| := by
  have e : ∃ k, space i k ≠ space j k := by
    by_contra! f
    apply h
    exact Prod.ext (f 0) (Prod.ext (f 1) (f 2))
  obtain ⟨k,hk⟩ := e
  refine ⟨k,?_⟩
  rcases lt_or_gt_of_ne hk with l|l
  · have t : (space i k : ℝ) + 1 ≤ space j k := by exact_mod_cast l
    linarith [neg_le_abs ((space i k : ℝ) - space j k)]
  · have t : (space j k : ℝ) + 1 ≤ space i k := by exact_mod_cast l
    linarith [le_abs_self ((space i k : ℝ) - space j k)]

theorem far_lights {u : ℝ} (hu : 0 < u) {i j : Site} (h : i ≠ j)
    (a : RealVec4) (k : Fin 3) {s : ℝ} (hs : |s| = 1)
    {b c : ℝ} (hb : b ∈ Set.Icc (0:ℝ) 1) (hc : c ∈ Set.Icc (0:ℝ) 1) :
    Far u (b • light u k s + (a + spot u i)) (c • light u k s + (a + spot u j)) := by
  obtain ⟨l,hl⟩ := separate_index h
  have bc : |b-c| ≤ 1 := by rw [abs_le]; constructor <;> linarith [hb.1,hb.2,hc.1,hc.2]
  have f (r : Fin 4) : |light u k s r| ≤ u⁻¹ := by
    cases r using Fin.cases with
    | zero => simp [light,abs_of_pos hu]
    | succ r =>
      simp only [light,Fin.cons_succ]
      split <;> simp [abs_div,hs,abs_of_pos hu,hu.le,one_div]
  have m (r : Fin 4) : |(b-c) * light u k s r| ≤ u⁻¹ := by
    rw [abs_mul]
    exact (mul_le_mul bc (f r) (abs_nonneg _) zero_le_one).trans_eq (one_mul _)
  have z (r : Fin 4) :
      (b • light u k s + (a + spot u i)) r - (c • light u k s + (a + spot u j)) r =
        (b-c) * light u k s r + (spot u i r - spot u j r) := by
    simp only [Pi.add_apply, Pi.smul_apply,smul_eq_mul]
    ring
  have e : 8/u ≤ |spot u i l.succ - spot u j l.succ| := by
    simp only [spot,Fin.cons_succ,← sub_mul,abs_mul,abs_of_pos (show 0 < 8/u by positivity)]
    exact le_mul_of_one_le_left (by positivity) hl
  refine ⟨l,?_⟩
  rw [z,z,show spot u i 0 - spot u j 0 = 0 from sub_self _,add_zero]
  have w := abs_sub_abs_le_abs_sub (spot u i l.succ - spot u j l.succ)
    (-((b-c)*light u k s l.succ))
  rw [abs_neg,sub_neg_eq_add,add_comm (spot u i l.succ - spot u j l.succ)] at w
  simp only [div_eq_mul_inv] at e ⊢
  linarith [m 0,m l.succ,inv_pos.mpr hu]

#print axioms step_light
#print axioms separate_index
#print axioms far_lights
end StressCharge.Preparation
