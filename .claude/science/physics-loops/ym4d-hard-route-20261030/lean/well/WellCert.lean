import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.FinCases

/-! The fixed-exterior certificate in row 1753, §5.2. Quaternion coordinates
are scalar first. Each link is varied by right multiplication. -/
namespace WellCert
open Filter
open scoped BigOperators Topology

abbrev Link := Fin 12
abbrev Axis := Fin 36
abbrev Vec := Axis → ℝ
def slot (i : Axis) : Link := ⟨i.val / 3, by omega⟩
def axis (l : Link) (k : Fin 3) : Axis := ⟨3*l.val + k.val, by omega⟩

structure Q (R : Type) where
  w : R
  x : R
  y : R
  z : R
  deriving Repr

namespace Q
def mul [Mul R] [Add R] [Sub R] (a b : Q R) : Q R :=
  ⟨a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z, a.w*b.x+a.x*b.w+a.y*b.z-a.z*b.y,
   a.w*b.y-a.x*b.z+a.y*b.w+a.z*b.x, a.w*b.z+a.x*b.y-a.y*b.x+a.z*b.w⟩
def bar [Neg R] (a : Q R) : Q R := ⟨a.w,-a.x,-a.y,-a.z⟩
def dot [Mul R] [Add R] (a b : Q R) : R := a.w*b.w+a.x*b.x+a.y*b.y+a.z*b.z
def map (f : R → S) (a : Q R) : Q S := ⟨f a.w,f a.x,f a.y,f a.z⟩
def scale [Mul R] (b : R) (a : Q R) := a.map (b * ·)
def sub [Sub R] (a b : Q R) : Q R := ⟨a.w-b.w,a.x-b.x,a.y-b.y,a.z-b.z⟩
def e0 : Q ℚ := ⟨1,0,0,0⟩
def e1 : Q ℚ := ⟨0,1,0,0⟩
def e2 : Q ℚ := ⟨0,0,1,0⟩
def e3 : Q ℚ := ⟨0,0,0,1⟩
def unitOf (w : Q ℚ) := (w.mul w).map (· / w.dot w)
end Q

/-- Eight signed words, A₁…A₄, B₁…B₄, S₁…S₄. The last coarse link is −1. -/
def interaction [Add R] [Sub R] [Mul R] [Neg R] (u : Link → Q R) : R :=
  let face (s b a t : Link) := ((((u s).mul (u b)).mul (u a)).mul (u t).bar).w
  let edge (a b : Link) := ((u a).mul (u b)).w
  face 8 4 1 9 + face 9 5 2 10 + face 10 6 3 11 + face 11 7 0 8
    + edge 0 4 + edge 1 5 + edge 2 6 - edge 3 7

def linkSum [Add R] (f : Link → R) : R :=
  f 0 + f 1 + f 2 + f 3 + f 4 + f 5 + f 6 + f 7 + f 8 + f 9 + f 10 + f 11

def block [Add R] [Sub R] [Mul R] [Neg R] (f u : Link → Q R) :=
  interaction u + linkSum (fun l => (f l).dot (u l))

/-- Row 1753 prints w/64. The common scale cancels in w²/|w|². -/
def criticalSeed : Link → Q ℚ := ![
  ⟨56, -25, -7, 18⟩,
  ⟨54, -2, -27, 20⟩,
  ⟨52, 27, -17, 20⟩,
  ⟨47, 34, 16, 21⟩,
  ⟨50, 27, 19, -22⟩,
  ⟨46, -11, 36, -24⟩,
  ⟨42, -40, 9, -26⟩,
  ⟨52, 21, 22, 21⟩,
  ⟨61, -1, -5, 20⟩,
  ⟨63, 6, -2, 7⟩,
  ⟨63, 1, 6, -7⟩,
  ⟨60, -8, 2, -20⟩]
def critical (l : Link) := Q.unitOf (criticalSeed l)

def higherSeed : Link → Q ℚ := ![
  ⟨57, -18, -20, -12⟩,
  ⟨56, 6, -28, -10⟩,
  ⟨54, 25, 7, -22⟩,
  ⟨47, 11, 22, -36⟩,
  ⟨51, 26, 15, 24⟩,
  ⟨47, -6, 36, 23⟩,
  ⟨43, -40, -8, 25⟩,
  ⟨53, 13, 22, -24⟩,
  ⟨60, -20, -4, -7⟩,
  ⟨61, 19, -4, -6⟩,
  ⟨58, -7, 24, 6⟩,
  ⟨62, -7, -5, 14⟩]
def higher (l : Link) := Q.unitOf (higherSeed l)

def strength : Link → ℚ :=
  ![2021/1000,1947/1000,379/200,1843/1000,1873/1000,19/10,242/125,
    1973/1000,1981/1000,497/250,249/125,1983/1000]

/-- Polarize one slot of the multi-affine interaction. Subtracting the
zero-slot value removes all words which do not use that link. -/
def field (l : Link) : Q ℚ :=
  let v (e : Q ℚ) := interaction (Function.update critical l e)
  let z := v ⟨0,0,0,0⟩
  ⟨v Q.e0 - z, v Q.e1 - z, v Q.e2 - z, v Q.e3 - z⟩

def staple (l : Link) := ((critical l).scale (strength l)).sub (field l)

/-- The three imaginary components of a right tangent have index 3*l+k. -/
def radius (l : Link) (x : Vec) : ℝ :=
  ∑ i, if slot i = l then (x i)^2 else 0

noncomputable def rho (l : Link) (x : Vec) : ℝ := (1 + radius l x / 4)⁻¹

theorem radius_nonneg (l : Link) (x : Vec) : 0 ≤ radius l x := by
  apply Finset.sum_nonneg
  intro i _
  split <;> positivity

theorem rho_den_pos (l : Link) (x : Vec) : 0 < 1 + radius l x / 4 := by
  have := radius_nonneg l x
  linarith

/-- Scalar arithmetic circuit for the chart. The reciprocal node has the
single, everywhere positive denominator used in stereographic projection. -/
inductive Expr where
  | lit (q : ℚ) | var (i : Axis) | invRadius (l : Link)
  | add (a b : Expr) | neg (a : Expr) | mul (a b : Expr)
instance : Add Expr := ⟨.add⟩
instance : Neg Expr := ⟨.neg⟩
instance : Sub Expr := ⟨fun a b => .add a (.neg b)⟩
instance : Mul Expr := ⟨.mul⟩

namespace Expr
noncomputable def value (x : Vec) : Expr → ℝ
  | lit q => q | var i => x i | invRadius l => rho l x
  | add a b => value x a + value x b | neg a => -value x a
  | mul a b => value x a * value x b

def base : Expr → ℚ
  | lit q => q | var _ => 0 | invRadius _ => 1
  | add a b => a.base + b.base | neg a => -a.base
  | mul a b => a.base * b.base

def grad (i : Axis) : Expr → ℚ
  | lit _ | invRadius _ => 0
  | var j => if i = j then 1 else 0
  | add a b => grad i a + grad i b | neg a => -grad i a
  | mul a b => grad i a * b.base + a.base * grad i b

def hess (i j : Axis) : Expr → ℚ
  | lit _ | var _ => 0
  | invRadius l => if i = j ∧ slot i = l then -1/2 else 0
  | add a b => hess i j a + hess i j b | neg a => -hess i j a
  | mul a b => hess i j a * b.base + a.base * hess i j b
      + grad i a * grad j b + grad j a * grad i b

end Expr

def chartLinkAt (u : Link → Q ℚ) (l : Link) : Q Expr :=
  let r := Expr.invRadius l
  let v (k : Fin 3) := r * Expr.var (axis l k)
  ((u l).map Expr.lit).mul ⟨Expr.lit 2 * r - Expr.lit 1, v 0, v 1, v 2⟩

def chartLink := chartLinkAt critical

def action : Expr := block (fun l => (staple l).map Expr.lit) chartLink

noncomputable def linear (g : Axis → ℝ) (x : Vec) := ∑ i, g i * x i
noncomputable def form (m : Axis → Axis → ℝ) (x : Vec) := ∑ i, ∑ j, m i j * x i * x j

theorem linear_add (g h : Vec) (x : Vec) :
    linear (fun i => g i + h i) x = linear g x + linear h x := by
  simp [linear, add_mul, Finset.sum_add_distrib]

theorem linear_scale (a : ℝ) (g x : Vec) :
    linear (fun i => a * g i) x = a * linear g x := by
  simp [linear, Finset.mul_sum, mul_assoc]

theorem form_add (m n : Axis → Axis → ℝ) (x : Vec) :
    form (fun i j => m i j + n i j) x = form m x + form n x := by
  simp [form, add_mul, Finset.sum_add_distrib]

theorem form_scale (a : ℝ) (m : Axis → Axis → ℝ) (x : Vec) :
    form (fun i j => a * m i j) x = a * form m x := by
  simp [form, Finset.mul_sum, mul_assoc]

theorem form_outer (g h x : Vec) :
    form (fun i j => g i * h j) x = linear g x * linear h x := by
  simp only [form, linear]
  rw [Finset.sum_mul]
  simp only [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem form_slot (l : Link) (x : Vec) :
    form (fun i j => if j = i ∧ slot i = l then 1 else 0) x = radius l x := by
  unfold form radius
  apply Finset.sum_congr rfl
  intro i _
  by_cases h : slot i = l <;> simp [h, ite_mul, sq]

namespace Expr
noncomputable def first (e : Expr) (x : Vec) := linear (fun i => (e.grad i : ℝ)) x

/-- A continuous matrix giving the *exact* second-order remainder at any x.
Its value at zero is the Hessian. The products keep the terms of all degrees. -/
noncomputable def kernel (x : Vec) (i j : Axis) : Expr → ℝ
  | lit _ | var _ => 0
  | invRadius l => (-rho l x / 2) * (if j = i ∧ slot i = l then 1 else 0)
  | add a b => kernel x i j a + kernel x i j b
  | neg a => -kernel x i j a
  | mul a b => ((b.base : ℝ) + b.first x) * kernel x i j a
      + a.value x * kernel x i j b
      + (a.grad i : ℝ) * b.grad j + (b.grad i : ℝ) * a.grad j

theorem value_zero (e : Expr) : e.value 0 = (e.base : ℝ) := by
  induction e <;> simp [value, base, rho, radius, *]

theorem kernel_zero (e : Expr) (i j : Axis) :
    e.kernel 0 i j = (e.hess i j : ℝ) := by
  induction e with
  | invRadius l =>
    by_cases h : i = j <;> by_cases k : slot i = l <;> simp_all [kernel,hess,rho,radius,eq_comm]
  | mul a b ha hb =>
    simp [kernel,hess,value_zero,first,linear,ha,hb]
    ring
  | _ => simp [kernel,hess, *]

theorem first_mul (a b : Expr) (x : Vec) :
    (mul a b).first x = b.base * a.first x + a.base * b.first x := by
  simp only [first,grad,Rat.cast_add,Rat.cast_mul,mul_comm (a.grad _ : ℝ) (b.base : ℝ),
    linear_add,linear_scale]

theorem expansion (e : Expr) (x : Vec) :
    e.value x = (e.base : ℝ) + e.first x + form (e.kernel x) x / 2 := by
  induction e with
  | lit q => simp [value,base,first,grad,linear,kernel,form]
  | var i => simp [value,base,first,grad,linear,kernel,form,apply_ite,ite_mul]
  | invRadius l =>
    simp only [value,base,Rat.cast_one,first,grad,Rat.cast_zero,linear,zero_mul,
      Finset.sum_const_zero,add_zero,kernel,form_scale,form_slot]
    have hp := (rho_den_pos l x).ne'
    unfold rho
    have he := inv_mul_cancel₀ hp
    nlinarith only [he]
  | neg a ha =>
    simp [value,base,first,grad,kernel,linear,form,neg_mul,Finset.sum_neg_distrib] at ha ⊢
    linarith
  | add a b ha hb =>
    simp only [value,base,Rat.cast_add,first,grad,linear_add,kernel,form_add] at *
    linarith
  | mul a b ha hb =>
    simp only [value,base,Rat.cast_mul,first_mul,kernel,form_add,form_scale,form_outer]
    change a.value x * b.value x = _ + _ +
      (_ + _ + a.first x * b.first x + b.first x * a.first x) / 2
    rw [hb]
    rw [ha]
    ring

theorem continuous_radius (l : Link) : Continuous (radius l) := by
  unfold radius
  apply continuous_finsetSum
  intro i _
  split <;> fun_prop

theorem continuous_rho (l : Link) : Continuous (rho l) := by
  exact (continuous_const.add ((continuous_radius l).div_const 4)).inv₀
    (fun x => (rho_den_pos l x).ne')

theorem continuous_value (e : Expr) : Continuous (fun x => e.value x) := by
  induction e <;> dsimp only [value]
  all_goals first | exact continuous_rho _ | fun_prop

theorem continuous_kernel (e : Expr) (i j : Axis) :
    Continuous (fun x => e.kernel x i j) := by
  induction e with
  | invRadius l => have h := continuous_rho l
                   dsimp [kernel]; fun_prop
  | mul a b ha hb =>
    have hv := continuous_value a
    dsimp only [kernel,first,linear]
    fun_prop
  | _ => dsimp only [kernel]; fun_prop
end Expr

/-- A small entrywise error cannot erase a uniform diagonal margin. -/
theorem error_bound (m : Axis → Axis → ℝ) (ε : ℝ)
    (hm : ∀ i j, |m i j| ≤ ε) (x : Vec) :
    form m x ≤ (36*ε) * ∑ i, x i ^ 2 := by
  have he : 0 ≤ ε := (abs_nonneg (m 0 0)).trans (hm 0 0)
  calc
    form m x ≤ ∑ i, ∑ j, (ε/2 * (x i)^2 + ε/2 * (x j)^2) := by
      apply Finset.sum_le_sum
      intro i _
      apply Finset.sum_le_sum
      intro j _
      calc
        m i j * x i * x j ≤ |m i j * x i * x j| := le_abs_self _
        _ = |m i j| * (|x i| * |x j|) := by rw [abs_mul,abs_mul,mul_assoc]
        _ ≤ ε * (|x i| * |x j|) := mul_le_mul_of_nonneg_right (hm i j) (by positivity)
        _ ≤ _ := by
          calc
            _ ≤ ε * (((x i)^2 + (x j)^2)/2) := by
              apply mul_le_mul_of_nonneg_left _ he
              nlinarith [sq_nonneg (|x i| - |x j|), sq_abs (x i), sq_abs (x j)]
            _ = _ := by ring
    _ = _ := by
      simp [Finset.sum_add_distrib,← Finset.mul_sum, nsmul_eq_mul, Finset.sum_const,
        Fintype.card_fin, mul_assoc]
      ring

noncomputable def gram (b : Axis → Axis → ℝ) (i j : Axis) := ∑ k, b i k * b j k

theorem gram_nonneg (b : Axis → Axis → ℝ) (x : Vec) : 0 ≤ form (gram b) x := by
  have eq : form (gram b) x = ∑ k, (linear (fun i => b i k) x)^2 := by
    simp only [form,gram,Finset.sum_mul]
    calc
      _ = ∑ i, ∑ k, ∑ j, b i k * b j k * x i * x j := by
        apply Finset.sum_congr rfl
        intro i _
        rw [Finset.sum_comm]
      _ = _ := by
        rw [Finset.sum_comm]
        apply Finset.sum_congr rfl
        intro k _
        rw [sq, ← form_outer]
        rfl
  rw [eq]
  exact Finset.sum_nonneg fun _ _ => sq_nonneg _

def diag (i j : Axis) : ℝ := if i = j then 1 else 0

theorem form_diag (x : Vec) : form diag x = ∑ i, x i ^ 2 := by
  simp [form,diag,ite_mul,sq]

/-- The strict entry bound persists near zero. Even after summation over
36 axes its contribution is smaller than the diagonal margin of 1/1000. -/
theorem descent_of_gram (e : Expr) (b : Axis → Axis → ℝ)
    (hg : ∀ i, e.grad i = 0)
    (hm : ∀ i j, |(e.hess i j : ℝ) + gram b i j + (1/1000)*diag i j| < 1/100000) :
    (∀ x : Vec, x ≠ 0 → form (fun i j => (e.hess i j : ℝ)) x < 0) ∧
    (∀ᶠ x : Vec in 𝓝 0, x ≠ 0 → e.value x < e.value 0) := by
  let err := fun (x : Vec) i j => e.kernel x i j + gram b i j + (1/1000)*diag i j
  have nh : ∀ᶠ x in 𝓝 (0 : Vec), ∀ i j, |err x i j| < 1/100000 := by
    apply eventually_all.mpr
    intro i
    apply eventually_all.mpr
    intro j
    have hc : Continuous (fun x => |err x i j|) :=
      (((e.continuous_kernel i j).add continuous_const).add continuous_const).abs
    apply hc.continuousAt.eventually_lt continuousAt_const
    simpa [err,Expr.kernel_zero] using hm i j
  have bound (y x : Vec) (hy : ∀ i j, |err y i j| < 1/100000) (hx : x ≠ 0) :
      form (e.kernel y) x < 0 := by
    have major := error_bound (err y) (1/100000) (fun i j => (hy i j).le) x
    have pos : 0 < ∑ i, x i ^ 2 := by
      apply Finset.sum_pos' (fun _ _ => sq_nonneg _)
      by_contra! h
      exact hx (funext fun i => by have := h i (Finset.mem_univ i); simpa using this)
    simp only [err,form_add,form_scale,form_diag] at major
    linarith [gram_nonneg b x]
  constructor
  · intro x hx
    simpa only [Expr.kernel_zero] using bound 0 x (mem_of_mem_nhds nh) hx
  · filter_upwards [nh] with x hy hx
    have h := e.expansion x
    simp [Expr.first,linear,hg] at h
    rw [Expr.value_zero]
    linarith [bound x x hy hx]

/-- Rational tables cache the seed normalization and polarization. Their
equalities below are checked by conversion. They keep these computations
out of the inner matrix loop. -/
def unitTable : Link → Q ℚ := ![
  ⟨(1069/2067),(-1400/2067),(-392/2067),(336/689)⟩,
  ⟨(1783/4049),(-216/4049),(-2916/4049),(2160/4049)⟩,
  ⟨(643/2061),(156/229),(-884/2061),(1040/2061)⟩,
  ⟨(178/2031),(1598/2031),(752/2031),(329/677)⟩,
  ⟨(463/2037),(450/679),(950/2037),(-1100/2037)⟩,
  ⟨(123/4109),(-1012/4109),(3312/4109),(-2208/4109)⟩,
  ⟨(-593/4121),(-3360/4121),(756/4121),(-168/317)⟩,
  ⟨(669/2035),(1092/2035),(104/185),(1092/2035)⟩,
  ⟨(3295/4147),(-122/4147),(-610/4147),(2440/4147)⟩,
  ⟨(1940/2029),(378/2029),(-126/2029),(441/2029)⟩,
  ⟨(3883/4055),(126/4055),(756/4055),(-882/4055)⟩,
  ⟨(87/113),(-80/339),(20/339),(-200/339)⟩]
def fieldTable : Link → Q ℚ := ![
  ⟨(6544934137842959/20590826853597000),(246122950343/7919548789845),(-180679844001/7592487777875),(3330006241062/857951118899875)⟩,
  ⟨(12072557600212988597/40737370173252753000),(-37168408573720943/5092171271656594125),(34666904233225763/3394780847771062750),(663301322500459/35118422563148925)⟩,
  ⟨(3244881800408130307/11485493079643510200),(1337923924747331/319041474434541950),(40314464260488811/2871373269910877550),(607567791422831/22087486691622135)⟩,
  ⟨(44426784237433567/156090419996725500),(2870506155210697/156090419996725500),(-27620927339946/1182503181793375),(-3011238489870539/312180839993451000)⟩,
  ⟨(-989328477616110811/3678161191111407000),(9260709195708961/73563223822228140),(-1197332209825303/73563223822228140),(416845455112837/36781611911114070)⟩,
  ⟨(-29287746228598031/112848244308363438),(192329295478492/31346734530100955),(38055409259772728/282120610770908595),(3222870149910361/282120610770908595)⟩,
  ⟨(-17989715841279751/65868623180436375),(-491680770242578/4391241545362425),(-839773715493158/65868623180436375),(33496468808849/5066817167725875)⟩,
  ⟨(10332263434427061/40438226254855000),(-32718954974059/6998923774878750),(126363269159401/858358576164375),(-601921346663/48943522901250)⟩,
  ⟨(818353699477763720437/9227035164022075600200),(-8702482581845617351/435237507736890358500),(-48132802002595533043/4613517582011037800100),(5995745826049367266/384459798500919816675)⟩,
  ⟨(1841692037887596215444/17194781025468927350925),(2136964652526051404059/218241451477105616377125),(-30727727925257394771239/2837138869202373012902625),(-67907919176774479565227/5674277738404746025805250)⟩,
  ⟨(32458296184764443353933/305087397946461171461875),(-95993021245473525548966/2745786581518150543156875),(4219232220086979057454/2745786581518150543156875),(40173071741150493930262/2745786581518150543156875)⟩,
  ⟨(6142244412557541121397/68614539003000588741000),(15544009534876805486/1715363475075014718525),(134751571665640237657/3430726950150029437050),(-3639334826231137192/343072695015002943705)⟩]

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000

theorem unit_table_eq : critical = unitTable := by
  funext l
  fin_cases l <;> with_unfolding_all rfl

theorem field_table_eq : staple = fieldTable := by
  unfold staple field
  rw [unit_table_eq]
  funext l
  fin_cases l <;> with_unfolding_all rfl

/-- A kernel-reducible finite sum for the *integer* Gram witness. -/
def isum : (n : ℕ) → (Fin n → ℤ) → ℤ
  | 0, _ => 0
  | n+1, f => f 0 + isum n (fun i => f i.succ)

theorem isum_eq (f : Fin n → ℤ) : isum n f = ∑ i, f i := by
  induction n with
  | zero => simp [isum]
  | succ n ih => rw [Fin.sum_univ_succ, isum, ih]

def factors : Axis → Axis → ℤ := ![
  ![14212670,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,14212670,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,14212670,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,13949910,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,13949910,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,0,13949910,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,0,0,13762267,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,0,0,0,13762267,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,0,0,0,0,13762267,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,0,0,0,0,0,13572030,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,0,0,0,0,0,0,13572030,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,0,0,0,0,0,0,0,13572030,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![1510218,361946,-6847759,-3167628,-1551876,-6151499,0,0,0,0,0,0,9360198,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![5851735,-3561792,1174005,5555686,2830958,-3523934,0,0,0,0,0,0,86029,9358796,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![-2847080,-5815550,-1100651,3160279,-6094701,259774,0,0,0,0,0,0,108759,-230677,9838537,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,-6215861,-2773993,-1962594,-107967,-7217302,833146,0,0,0,-3853265,3825478,462320,7564744,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,847494,2294983,-6622567,-2090435,-764233,-6910734,0,0,0,-3685033,-3657082,1279302,-283916,7659848,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,3435295,-5090547,-1917628,6571306,-292950,-1850444,0,0,0,-941694,-1212857,-4224314,868458,-712568,8963881,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,0,0,1194712,-4122963,5645430,3609990,2299869,5996030,0,0,0,-4538310,4839799,979255,6629503,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,0,0,-2775364,-5733510,-3460405,4248723,-5984588,-250272,0,0,0,-5128673,-4641542,1260778,-438534,6114833,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![0,0,0,0,0,0,5580232,-1188305,-2990621,4688522,3290116,-4127838,0,0,0,-724711,-1320676,-4781768,2015376,-960335,8487655,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![3959854,-2848720,-4912523,0,0,0,0,0,0,-556487,5553541,4498428,-4122662,-2905990,-1110103,-562568,-3206219,-1549814,-3507683,3168451,113723,5988035,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![3797234,-3351551,4842944,0,0,0,0,0,0,3892315,-3710915,5036154,3059950,-4285468,-474771,3754821,-355472,-874164,-2428017,-3244666,1719864,24646,5611180,0,0,0,0,0,0,0,0,0,0,0,0,0],
  ![-4355948,-5288106,-35337,0,0,0,0,0,0,5566115,1917530,-2935379,881440,707396,-4383432,359146,1507189,-1792405,-1630955,-413041,-5649648,1164710,-92059,6690746,0,0,0,0,0,0,0,0,0,0,0,0],
  ![-6705537,-1384454,1480804,3263869,5543528,-3062184,0,0,0,0,0,0,-812590,8185314,-3475967,-420532,-587554,620320,49429,-923057,105970,-1317946,-983056,1346968,3483315,0,0,0,0,0,0,0,0,0,0,0],
  ![1384454,-6705537,-656687,-6289321,3020705,-874781,0,0,0,0,0,0,2169637,-3134761,-8406808,-1082943,-54455,-118808,-684039,-974188,-115674,486411,-298019,994348,-569013,3431589,0,0,0,0,0,0,0,0,0,0],
  ![-1480804,656687,-6705537,823701,2777167,6339111,0,0,0,0,0,0,-8687909,-1230594,-2357784,-319138,172280,471862,-413941,-263874,333828,509837,-1624823,-517125,-1079015,-599210,3726351,0,0,0,0,0,0,0,0,0],
  ![0,0,0,-6782811,-1030011,1954338,2913863,6515956,1211810,0,0,0,3539066,-3239705,-3106922,-4771506,-2614217,3127295,675454,1535213,384499,-1174209,-85282,310915,202830,979048,922554,4128787,0,0,0,0,0,0,0,0],
  ![0,0,0,1030011,-6782811,707513,-6178805,3116987,-863280,0,0,0,2001817,-2531433,4008803,-3560835,1201974,-6150231,1380475,-1077436,162865,985816,-1264943,1121559,-1193033,-113240,-818782,576516,3833548,0,0,0,0,0,0,0],
  ![0,0,0,-1954338,-707513,-6782811,-946256,-765530,7047183,0,0,0,3931521,4036715,51424,1237066,-5359728,-3124655,-1085465,376349,809625,262678,-1212153,-227282,477947,313312,-525475,-81315,-295970,4603468,0,0,0,0,0,0],
  ![0,0,0,0,0,0,-6826628,-960099,197444,3224446,6225842,-1012045,0,0,0,-838760,1944047,-4839244,2481003,-3664081,5630426,-1719347,-43842,-1168462,-300081,-228513,-106865,612591,1243456,216311,3965473,0,0,0,0,0],
  ![0,0,0,0,0,0,960099,-6826628,2287942,-6327938,3584944,1115124,0,0,0,6378811,3254618,-364149,-867772,-3369276,-2603092,-1179041,119762,1142311,-271431,636362,735953,-1670124,571131,436158,40535,3856171,0,0,0,0],
  ![0,0,0,0,0,0,-197444,-2287942,-6826628,1620516,562687,7126452,0,0,0,-2949537,5865870,2253779,3786185,429364,-2739814,-235162,-1724256,-288976,-88460,-22789,-901802,-80590,381800,-1070952,-54759,-89601,4246991,0,0,0],
  ![-3990855,-5247182,2201340,0,0,0,0,0,0,-7033626,-1111196,-1535990,2457267,199627,-4032696,1397169,2002765,-1591446,-2056247,-2820693,-4224593,1112,-217236,4434223,84164,34308,-1123414,783209,-390239,-852636,-583274,1683598,-1488685,2845484,0,0],
  ![2118573,-3539717,-5441064,0,0,0,0,0,0,1111196,-7033626,1105847,-4185533,-1950801,-2087419,-1017901,-2634076,-1798150,-2381758,3019082,-3213200,4547712,-2232546,202255,-437984,477146,-414541,-196692,-227881,161632,-1080037,406241,-198486,-1245685,2882363,0],
  ![5353358,-2692519,3624523,0,0,0,0,0,0,1535990,-1105847,-7033626,1892018,-4844063,228602,3399404,-1314686,-782787,-2963896,-79846,3099467,1218930,4418501,-750543,157061,333167,-150778,-894291,326479,-577815,394490,-1505994,-604350,1748024,1813438,2145923]]

def gramRat (i j : Axis) : ℚ :=
  (isum 36 (fun k => factors i k * factors j k) : ℤ) / (10000000 : ℚ)^2

noncomputable def gramFactor (i k : Axis) : ℝ := Int.cast (factors i k) / (10000000 : ℝ)

theorem gram_cast (i j : Axis) : (gramRat i j : ℝ) = gram gramFactor i j := by
  unfold gramRat gram gramFactor
  rw [isum_eq]
  change (((((∑ k, factors i k * factors j k : ℤ) : ℚ) / (10000000 : ℚ)^2) : ℚ) : ℝ) = _
  rw [Rat.cast_div, Rat.cast_pow, Rat.cast_intCast]
  simp only [Rat.cast_ofNat, Int.cast_sum, Int.cast_mul, div_eq_mul_inv, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro k _
  ring

/-- One pattern match on the exact numerator, with a proof of its meaning. -/
def positive (q : ℚ) : Bool :=
  match q.num with
  | .ofNat (_+1) => true
  | _ => false

theorem positive_sound {q : ℚ} (h : positive q = true) : 0 < q := by
  apply Rat.num_pos.mp
  unfold positive at h
  split at h <;> simp_all

def cachedAction : Expr :=
  block (fun l => (fieldTable l).map Expr.lit) (chartLinkAt unitTable)

theorem action_eq : action = cachedAction := by
  unfold action cachedAction chartLink
  rw [field_table_eq,unit_table_eq]

/- Sparse evaluation of the very same derivatives. An absent coefficient
is exactly zero, so most quaternion words require no rational arithmetic. -/
namespace Sparse
abbrev Coeff := Option ℚ
def val (a : Coeff) := a.getD 0
def plus : Coeff → Coeff → Coeff
  | none, b => b | a, none => a | some a, some b => some (a+b)
def scale (a : Coeff) (b : ℚ) : Coeff := a.map (· * b)
def times (a b : Coeff) : Coeff := a.bind (fun r => b.map (r * ·))
def neg (a : Coeff) : Coeff := a.map Neg.neg

theorem val_plus (a b : Coeff) : val (plus a b) = val a + val b := by
  cases a <;> cases b <;> simp [val,plus]
theorem val_scale (a : Coeff) (b : ℚ) : val (scale a b) = val a * b := by
  cases a <;> simp [val,scale]
theorem val_times (a b : Coeff) : val (times a b) = val a * val b := by
  cases a <;> cases b <;> simp [val,times]
theorem val_neg (a : Coeff) : val (neg a) = -val a := by
  cases a <;> simp [val,neg]

def d (i : Axis) : Expr → Coeff
  | .lit _ | .invRadius _ => none
  | .var k => if i = k then some 1 else none
  | .add a b => plus (d i a) (d i b) | .neg a => neg (d i a)
  | .mul a b => plus (scale (d i a) b.base) (scale (d i b) a.base)

def dd (i j : Axis) : Expr → Coeff
  | .lit _ | .var _ => none
  | .invRadius l => if i = j ∧ slot i = l then some (-1/2) else none
  | .add a b => plus (dd i j a) (dd i j b) | .neg a => neg (dd i j a)
  | .mul a b => plus (plus (scale (dd i j a) b.base) (scale (dd i j b) a.base))
      (plus (times (d i a) (d j b)) (times (d j a) (d i b)))

theorem d_eq (e : Expr) (i : Axis) : val (d i e) = e.grad i := by
  induction e with
  | var k => by_cases h : i = k <;> simp [d,Expr.grad,h,val]
  | lit _ | invRadius _ => rfl
  | add a b ha hb => simp only [d,Expr.grad,val_plus,ha,hb]
  | neg a ha => simp only [d,Expr.grad,val_neg,ha]
  | mul a b ha hb => simp only [d,Expr.grad,val_plus,val_scale,ha,hb]; ring
theorem dd_eq (e : Expr) (i j : Axis) : val (dd i j e) = e.hess i j := by
  induction e with
  | invRadius l =>
    simp only [dd,Expr.hess]
    split <;> rfl
  | lit _ | var _ => rfl
  | add a b ha hb => simp only [dd,Expr.hess,val_plus,ha,hb]
  | neg a ha => simp only [dd,Expr.hess,val_neg,ha]
  | mul a b ha hb => simp only [dd,Expr.hess,val_plus,val_scale,val_times,d_eq,ha,hb]; ring
end Sparse

def residual (i j : Axis) : ℚ :=
  Sparse.val (Sparse.dd i j cachedAction) + gramRat i j + (if i = j then 1/1000 else 0)

/-- Physical configurations in scalar-first Cartesian coordinates. The topology
is the product topology; admissibility cuts out the twelve unit spheres. -/
abbrev State := Link → Fin 4 → ℝ

def readQ (v : Fin 4 → ℝ) : Q ℝ := ⟨v 0, v 1, v 2, v 3⟩
def writeQ (v : Q ℝ) : Fin 4 → ℝ := ![v.w, v.x, v.y, v.z]
def point (u : Link → Q ℚ) : State := fun l => writeQ ((u l).map (↑))
def unitState (u : State) := ∀ l, (readQ (u l)).dot (readQ (u l)) = 1
noncomputable def physical (u : State) : ℝ :=
  block (fun l => (staple l).map (↑)) (fun l => readQ (u l))

theorem read_write (v : Q ℝ) : readQ (writeQ v) = v := rfl

theorem write_read (v : Fin 4 → ℝ) : writeQ (readQ v) = v := by
  funext k
  fin_cases k <;> rfl

theorem one_slot (i : Axis) (l : Link) :
    slot i = l ↔ i = axis l 0 ∨ i = axis l 1 ∨ i = axis l 2 := by
  simp only [Fin.ext_iff,slot,axis]
  change i.val / 3 = l.val ↔ i.val = 3*l.val+0 ∨ i.val = 3*l.val+1 ∨ i.val = 3*l.val+2
  omega

theorem radius_three (l : Link) (x : Vec) :
    radius l x = (x (axis l 0))^2 + (x (axis l 1))^2 + (x (axis l 2))^2 := by
  have h (i : Axis) : (if slot i = l then (x i)^2 else 0) =
      (if i = axis l 0 then (x i)^2 else 0) + (if i = axis l 1 then (x i)^2 else 0)
        + (if i = axis l 2 then (x i)^2 else 0) := by
    simp only [one_slot]
    have h01 : axis l 0 ≠ axis l 1 := fun h => by have := congrArg Fin.val h; simp [axis] at this
    have h02 : axis l 0 ≠ axis l 2 := fun h => by have := congrArg Fin.val h; simp [axis] at this
    have h12 : axis l 1 ≠ axis l 2 := fun h => by have := congrArg Fin.val h; simp [axis] at this
    by_cases a : i = axis l 0 <;> by_cases b : i = axis l 1 <;> by_cases c : i = axis l 2 <;>
      simp_all
  simp [radius,h,Finset.sum_add_distrib]


/-- First and second derivatives at zero, with the first derivative represented
by a function along the whole line. -/
def LineJet (f : ℝ → ℝ) (g h : ℝ) : Prop :=
  ∃ d : ℝ → ℝ, (∀ t, HasDerivAt f (d t) t) ∧ d 0 = g ∧ HasDerivAt d h 0

theorem LineJet.add {f p : ℝ → ℝ} (a : LineJet f g h) (b : LineJet p k m) :
    LineJet (fun t => f t + p t) (g+k) (h+m) := by
  obtain ⟨d,hd,h0,hd'⟩ := a
  obtain ⟨e,he,e0,he'⟩ := b
  exact ⟨fun t => d t + e t,fun t => (hd t).add (he t),by simp [h0,e0],hd'.add he'⟩

theorem LineJet.neg {f : ℝ → ℝ} (a : LineJet f g h) :
    LineJet (fun t => -f t) (-g) (-h) := by
  obtain ⟨d,hd,h0,hd'⟩ := a
  exact ⟨fun t => -d t,fun t => (hd t).neg,by simp [h0],hd'.neg⟩

theorem LineJet.mul {f p : ℝ → ℝ} (a : LineJet f g h) (b : LineJet p k m) :
    LineJet (fun t => f t * p t) (g*p 0+f 0*k) (h*p 0+f 0*m+2*g*k) := by
  obtain ⟨d,hd,h0,hd'⟩ := a
  obtain ⟨e,he,e0,he'⟩ := b
  refine ⟨fun t => d t*p t+f t*e t,fun t => (hd t).mul (he t),by simp [h0,e0],?_⟩
  apply ((hd'.mul (he 0)).add ((hd 0).mul he')).congr_deriv
  simp [h0,e0]; ring

def ray (v : Vec) (t : ℝ) : Vec := fun i => t * v i

theorem ray_zero (v : Vec) : ray v 0 = 0 := by funext i; simp [ray]

theorem radius_ray (l : Link) (v : Vec) (t : ℝ) :
    radius l (ray v t) = t^2 * radius l v := by
  rw [radius_three,radius_three]
  simp only [ray]
  ring

theorem rho_jet (l : Link) (v : Vec) :
    LineJet (fun t => rho l (ray v t)) 0 (-radius l v / 2) := by
  let s := radius l v
  let den (t : ℝ) := 1+t*t*s/4
  have hd (t : ℝ) : HasDerivAt den (t*s/2) t := by
    have h := (hasDerivAt_const t (1 : ℝ)).add
      ((((hasDerivAt_id t).mul (hasDerivAt_id t)).mul_const s).div_const 4)
    apply h.congr_deriv
    simp; ring
  have hn (t : ℝ) : den t ≠ 0 := by
    have h := (rho_den_pos l (ray v t)).ne'
    rwa [radius_ray,sq] at h
  have he : (fun t => rho l (ray v t)) = fun t => (den t)⁻¹ := by
    funext t
    rw [rho,radius_ray,sq]
  rw [he]
  refine ⟨fun t => -(t*s/2)/(den t)^2, fun t => (hd t).inv (hn t),by simp,?_⟩
  have hnum := (((hasDerivAt_id (0:ℝ)).mul_const s).div_const 2).neg
  have hh := hnum.div ((hd 0).mul (hd 0)) (mul_ne_zero (hn 0) (hn 0))
  simp only [sq]
  apply hh.congr_deriv
  simp [den,s]; ring

theorem line_derivatives (e : Expr) (v : Vec) :
    LineJet (fun t => e.value (ray v t)) (e.first v)
      (form (fun i j => (e.hess i j : ℝ)) v) := by
  induction e with
  | lit q =>
    simp [Expr.value,Expr.first,Expr.grad,Expr.hess,linear,form]
    exact ⟨0,fun t => hasDerivAt_const t _,rfl,hasDerivAt_const _ _⟩
  | var i =>
    simp [Expr.value,Expr.first,Expr.grad,linear,Expr.hess,form,apply_ite,ite_mul,ray]
    exact ⟨fun _ => v i,fun t => by simpa using (hasDerivAt_id t).mul_const (v i),
      rfl,hasDerivAt_const _ _⟩
  | invRadius l =>
    have h (i j : Axis) : (Expr.hess i j (.invRadius l) : ℝ) =
        (-1/2 : ℝ)*(if j = i ∧ slot i = l then 1 else 0) := by
      by_cases a : i = j <;> by_cases b : slot i = l <;>
        simp_all [Expr.hess,eq_comm]
    simp only [h,form_scale,form_slot,Expr.first,Expr.grad,Rat.cast_zero,linear,zero_mul,
      Finset.sum_const_zero]
    convert rho_jet l v using 1 <;> first | rfl | ring
  | neg a ha =>
    simpa [Expr.value,Expr.first,Expr.grad,Expr.hess,linear,form,neg_mul,Finset.sum_neg_distrib]
      using ha.neg
  | add a b ha hb =>
    simpa only [Expr.value,Expr.first,Expr.grad,Expr.hess,Rat.cast_add,linear_add,form_add]
      using ha.add hb
  | mul a b ha hb =>
    have h (i j : Axis) : (Expr.hess i j (.mul a b) : ℝ) =
        b.base * (a.hess i j : ℝ) + a.base * (b.hess i j : ℝ)
          + (a.grad i : ℝ)*b.grad j + (b.grad i : ℝ)*a.grad j := by
      simp [Expr.hess]; ring
    simp only [Expr.value,Expr.first_mul,h,form_add,form_scale,form_outer]
    convert ha.mul hb using 1 <;> simp [ray_zero,Expr.value_zero,Expr.first] <;> ring

noncomputable def stereo (l : Link) (x : Vec) : Q ℝ :=
  ⟨2*rho l x-1, rho l x*x (axis l 0), rho l x*x (axis l 1), rho l x*x (axis l 2)⟩

noncomputable def chart (x : Vec) : State := fun l =>
  writeQ (((critical l).map (↑)).mul (stereo l x))

theorem chart_zero : chart 0 = point critical := by
  funext l
  norm_num [chart,stereo,rho,radius,Q.mul,point]

/-- Evaluation of the scalar circuit commutes with each operation in the
Hamilton words. This identifies its value with the original block action. -/
theorem value_chart (x : Vec) : action.value x = physical (chart x) := by
  have add (a b : Expr) : (a+b).value x = a.value x + b.value x := rfl
  have sub (a b : Expr) : (a-b).value x = a.value x - b.value x := by
    change a.value x + -b.value x = _
    rw [sub_eq_add_neg]
  have mul (a b : Expr) : (a*b).value x = a.value x * b.value x := rfl
  have neg (a : Expr) : (-a).value x = -a.value x := rfl
  have word (a b : Q Expr) : (a.mul b).map (Expr.value x) =
      (a.map (Expr.value x)).mul (b.map (Expr.value x)) := by
    simp only [Q.map,Q.mul,add,sub,mul]
  have con (a : Q Expr) : a.bar.map (Expr.value x) = (a.map (Expr.value x)).bar := by
    simp only [Q.map,Q.bar,neg]
  have prodScalar (a b : Q Expr) : (a.mul b).w.value x = ((a.map (Expr.value x)).mul (b.map (Expr.value x))).w :=
    congrArg Q.w (word a b)
  have dot (a b : Q Expr) : (a.dot b).value x = (a.map (Expr.value x)).dot (b.map (Expr.value x)) := by
    simp only [Q.dot,Q.map,add,mul]
  have link (l : Link) : (chartLink l).map (Expr.value x) = readQ (chart x l) := by
    unfold chartLink chartLinkAt chart
    rw [read_write,word]
    simp only [Q.map,Expr.value,stereo,sub,Rat.cast_ofNat,Rat.cast_one]
  unfold action physical block interaction linkSum
  simp only [add,sub,dot,prodScalar,word,con,link]
  rfl

theorem norm_mul (p q : Q ℝ) : (p.mul q).dot (p.mul q) = p.dot p * q.dot q := by
  simp only [Q.mul,Q.dot]
  ring

theorem norm_stereo (l : Link) (x : Vec) : (stereo l x).dot (stereo l x) = 1 := by
  unfold stereo rho Q.dot
  rw [radius_three]
  have hp := (rho_den_pos l x).ne'
  rw [radius_three] at hp
  field_simp [hp]
  ring

theorem unit_points (l : Link) :
    (critical l).dot (critical l) = 1 ∧ (higher l).dot (higher l) = 1 := by
  fin_cases l <;> constructor <;> with_unfolding_all rfl

theorem dot_cast (a b : Q ℚ) : (a.map ((↑) : ℚ → ℝ)).dot (b.map (↑)) = (a.dot b : ℚ) := by
  simp [Q.map,Q.dot]

theorem admissible_points : unitState (point critical) ∧ unitState (point higher) := by
  constructor <;> intro l <;>
    simp only [point,read_write,dot_cast,(unit_points l).1,(unit_points l).2,Rat.cast_one]

theorem admissible_chart (x : Vec) : unitState (chart x) := by
  intro l
  simp [chart,read_write,norm_mul,dot_cast,(unit_points l).1,norm_stereo]

def relative (u : State) (l : Link) : Q ℝ :=
  ((critical l).map (↑)).bar.mul (readQ (u l))

def imag (a : Q ℝ) (k : Fin 3) : ℝ := ![a.x,a.y,a.z] k

noncomputable def inverseChart (u : State) : Vec := fun i =>
  let q := relative u (slot i)
  2 * imag q ⟨i.val % 3, Nat.mod_lt _ (by norm_num)⟩ / (1+q.w)

theorem inverse_axis (u : State) (l : Link) (k : Fin 3) :
    inverseChart u (axis l k) = 2 * imag (relative u l) k / (1+(relative u l).w) := by
  have hs : slot (axis l k) = l := by apply Fin.ext; simp [slot,axis]; omega
  have hk : (3*l.val+k.val)%3 = k.val := by omega
  simp only [inverseChart,hs]
  simp [axis,hk]

theorem relative_center (l : Link) : relative (point critical) l = ⟨1,0,0,0⟩ := by
  let p := (critical l).map ((↑) : ℚ → ℝ)
  have h : p.dot p = 1 := by simp [p,dot_cast,(unit_points l).1]
  change p.bar.mul (readQ (writeQ p)) = _
  rw [read_write]
  simp only [Q.mul,Q.bar,Q.dot] at *
  congr 1 <;> nlinarith

theorem inverse_center : inverseChart (point critical) = 0 := by
  funext i
  unfold inverseChart
  rw [relative_center]
  have hz (k : Fin 3) : imag ⟨1,0,0,0⟩ k = 0 := by fin_cases k <;> rfl
  simp [hz]

theorem relative_unit (u : State) (hu : unitState u) (l : Link) :
    (relative u l).dot (relative u l) = 1 := by
  have h := (admissible_points.1 l)
  unfold relative
  rw [norm_mul,hu l,mul_one]
  simpa [point,Q.bar,Q.dot,read_write] using h

theorem reconstruct (u : State) (hu : unitState u) (hden : ∀ l, 0 < 1+(relative u l).w) :
    chart (inverseChart u) = u := by
  funext l
  let q := relative u l
  have hq : q.dot q = 1 := relative_unit u hu l
  have hd : 1+q.w ≠ 0 := (hden l).ne'
  have hr : rho l (inverseChart u) = (1+q.w)/2 := by
    unfold rho
    rw [radius_three]
    simp only [inverse_axis]
    change (1 + ((2*q.x/(1+q.w))^2 + (2*q.y/(1+q.w))^2 + (2*q.z/(1+q.w))^2)/4)⁻¹ = _
    apply inv_eq_of_mul_eq_one_right
    field_simp [hd]
    simp only [Q.dot] at hq
    nlinarith only [hq]
  have hrec : stereo l (inverseChart u) = q := by
    unfold stereo
    rw [hr,inverse_axis,inverse_axis,inverse_axis]
    change Q.mk (2*((1+q.w)/2)-1) (((1+q.w)/2)*(2*q.x/(1+q.w)))
      (((1+q.w)/2)*(2*q.y/(1+q.w))) (((1+q.w)/2)*(2*q.z/(1+q.w))) = ⟨q.w,q.x,q.y,q.z⟩
    congr 1 <;> field_simp [hd]
    ring
  let p := (critical l).map ((↑) : ℚ → ℝ)
  have hp : p.dot p = 1 := by simp [p,dot_cast,(unit_points l).1]
  have hcancel (v : Q ℝ) : p.mul (p.bar.mul v) = v := by
    have aux : p.mul (p.bar.mul v) = v.scale (p.dot p) := by
      simp only [Q.mul,Q.dot,Q.bar,Q.scale,Q.map]
      congr 1 <;> ring
    rw [aux,hp]
    simp [Q.scale,Q.map]
  change writeQ (p.mul (stereo l (inverseChart u))) = _
  rw [hrec,show q = p.bar.mul (readQ (u l)) from rfl,hcancel,write_read]

theorem hess_symmetric (e : Expr) (i j : Axis) : e.hess i j = e.hess j i := by
  induction e with
  | invRadius l => by_cases h : i = j <;> simp_all [Expr.hess,Ne.symm]
  | mul a b ha hb => simp only [Expr.hess,ha,hb]; ring
  | _ => simp [Expr.hess, *]

theorem residual_symmetric (i j : Axis) : residual i j = residual j i := by
  simp only [residual,Sparse.dd_eq,gramRat,isum_eq,hess_symmetric cachedAction i j,mul_comm (factors i _) (factors j _),
    eq_comm (a := i) (b := j)]

/-- Test the upper triangle. The comparison checks the distance to zero
of the error in the exact rational Gram approximation. -/
def upperEntry (i j : Axis) : Bool :=
  if j < i then true else positive (1/100000 - |residual i j|)

-- Separate declarations bound the working set of the kernel conversions.
namespace Rows
theorem r00 (j : Axis) : upperEntry 0 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r01 (j : Axis) : upperEntry 1 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r02 (j : Axis) : upperEntry 2 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r03 (j : Axis) : upperEntry 3 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r04 (j : Axis) : upperEntry 4 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r05 (j : Axis) : upperEntry 5 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r06 (j : Axis) : upperEntry 6 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r07 (j : Axis) : upperEntry 7 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r08 (j : Axis) : upperEntry 8 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r09 (j : Axis) : upperEntry 9 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r10 (j : Axis) : upperEntry 10 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r11 (j : Axis) : upperEntry 11 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r12 (j : Axis) : upperEntry 12 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r13 (j : Axis) : upperEntry 13 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r14 (j : Axis) : upperEntry 14 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r15 (j : Axis) : upperEntry 15 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r16 (j : Axis) : upperEntry 16 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r17 (j : Axis) : upperEntry 17 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r18 (j : Axis) : upperEntry 18 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r19 (j : Axis) : upperEntry 19 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r20 (j : Axis) : upperEntry 20 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r21 (j : Axis) : upperEntry 21 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r22 (j : Axis) : upperEntry 22 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r23 (j : Axis) : upperEntry 23 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r24 (j : Axis) : upperEntry 24 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r25 (j : Axis) : upperEntry 25 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r26 (j : Axis) : upperEntry 26 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r27 (j : Axis) : upperEntry 27 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r28 (j : Axis) : upperEntry 28 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r29 (j : Axis) : upperEntry 29 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r30 (j : Axis) : upperEntry 30 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r31 (j : Axis) : upperEntry 31 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r32 (j : Axis) : upperEntry 32 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r33 (j : Axis) : upperEntry 33 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r34 (j : Axis) : upperEntry 34 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
theorem r35 (j : Axis) : upperEntry 35 j = true := by
  fin_cases j <;> as_aux_lemma => with_unfolding_all rfl
end Rows

theorem checked_triangle (i j : Axis) : upperEntry i j = true := by
  fin_cases i
  · exact Rows.r00 j
  · exact Rows.r01 j
  · exact Rows.r02 j
  · exact Rows.r03 j
  · exact Rows.r04 j
  · exact Rows.r05 j
  · exact Rows.r06 j
  · exact Rows.r07 j
  · exact Rows.r08 j
  · exact Rows.r09 j
  · exact Rows.r10 j
  · exact Rows.r11 j
  · exact Rows.r12 j
  · exact Rows.r13 j
  · exact Rows.r14 j
  · exact Rows.r15 j
  · exact Rows.r16 j
  · exact Rows.r17 j
  · exact Rows.r18 j
  · exact Rows.r19 j
  · exact Rows.r20 j
  · exact Rows.r21 j
  · exact Rows.r22 j
  · exact Rows.r23 j
  · exact Rows.r24 j
  · exact Rows.r25 j
  · exact Rows.r26 j
  · exact Rows.r27 j
  · exact Rows.r28 j
  · exact Rows.r29 j
  · exact Rows.r30 j
  · exact Rows.r31 j
  · exact Rows.r32 j
  · exact Rows.r33 j
  · exact Rows.r34 j
  · exact Rows.r35 j

theorem gram_error (i j : Axis) :
    |(action.hess i j : ℝ) + gram gramFactor i j + (1/1000) * diag i j| < 1/100000 := by
  have upper (i j : Axis) (h : i ≤ j) : |residual i j| < 1/100000 := by
    have he := checked_triangle i j
    simp [upperEntry,not_lt_of_ge h] at he
    linarith [positive_sound he]
  have he : |residual i j| < 1/100000 := by
    rcases le_total i j with h | h
    · exact upper i j h
    · rw [residual_symmetric]; exact upper j i h
  have hreal := (Rat.cast_lt (K := ℝ)).mpr he
  rw [action_eq,← gram_cast]
  by_cases h : i = j <;> simpa [residual,Sparse.dd_eq,diag,h] using hreal

theorem gradient_zero (i : Axis) : action.grad i = 0 := by
  rw [action_eq,← Sparse.d_eq]
  fin_cases i <;> as_aux_lemma => with_unfolding_all rfl

theorem negative_hessian (v : Vec) (hv : v ≠ 0) :
    form (fun i j => (action.hess i j : ℝ)) v < 0 :=
  (descent_of_gram action gramFactor gradient_zero gram_error).1 v hv

theorem chart_strict : ∀ᶠ x : Vec in 𝓝 0, x ≠ 0 → action.value x < action.value 0 :=
  (descent_of_gram action gramFactor gradient_zero gram_error).2

theorem local_field_identity (l : Link) :
    (staple l).w + (field l).w = strength l * (critical l).w ∧
    (staple l).x + (field l).x = strength l * (critical l).x ∧
    (staple l).y + (field l).y = strength l * (critical l).y ∧
    (staple l).z + (field l).z = strength l * (critical l).z := by
  simp [staple,Q.scale,Q.sub,Q.map]

theorem strength_pos (l : Link) : 0 < strength l := by
  apply positive_sound
  fin_cases l <;> with_unfolding_all rfl

theorem staple_cap (l : Link) : (staple l).dot (staple l) <
    (if l.val < 8 then (33/100 : ℚ) else 12/100)^2 := by
  rw [field_table_eq,← sub_pos]
  apply positive_sound
  fin_cases l <;> with_unfolding_all rfl

theorem central_holonomy :
    (((Q.e0.mul Q.e0).mul Q.e0).mul (Q.e0.scale (-1))) = Q.e0.scale (-1) := by
  with_unfolding_all rfl

/-- Exact comparison at the second printed point with the *same* staples. -/
theorem height_margin : (212853 / 10000000 : ℚ) <
    block staple higher - block staple critical := by
  rw [← sub_pos,field_table_eq,unit_table_eq]
  apply positive_sound
  with_unfolding_all rfl

theorem physical_point (v : Link → Q ℚ) :
    physical (point v) = (block staple v : ℚ) := by
  simp only [physical,point,read_write,block,interaction,linkSum,Q.dot,Q.mul,Q.bar,Q.map,
    Rat.cast_add,Rat.cast_mul,Rat.cast_sub,Rat.cast_neg]

theorem continuous_relative_scalar (l : Link) :
    Continuous (fun u : State => (relative u l).w) := by
  unfold relative readQ Q.mul
  fun_prop

theorem inverse_continuousAt : ContinuousAt inverseChart (point critical) := by
  apply continuousAt_pi.mpr
  intro i
  have hn (k : Fin 3) : Continuous (fun u : State => imag (relative u (slot i)) k) := by
    fin_cases k <;> unfold imag relative readQ Q.mul <;> dsimp <;> fun_prop
  let k : Fin 3 := ⟨i.val % 3, Nat.mod_lt _ (by norm_num)⟩
  change ContinuousAt (fun u => 2 * imag (relative u (slot i)) k / (1+(relative u (slot i)).w)) _
  apply ContinuousAt.div
  · exact continuousAt_const.mul (hn k).continuousAt
  · exact continuousAt_const.add (continuous_relative_scalar _).continuousAt
  · change 1 + (relative (point critical) (slot i)).w ≠ 0
    rw [relative_center]
    norm_num

theorem well_of_chart
    (hs : ∀ᶠ x : Vec in 𝓝 0, x ≠ 0 → action.value x < action.value 0) :
    ∀ᶠ u : State in 𝓝 (point critical), unitState u → u ≠ point critical →
      physical u < physical (point critical) := by
  have neighborhood : ∀ᶠ u : State in 𝓝 (point critical), ∀ l, 0 < 1+(relative u l).w := by
    apply eventually_all.mpr
    intro l
    apply continuousAt_const.eventually_lt
      (continuousAt_const.add (continuous_relative_scalar l).continuousAt)
    change 0 < 1 + (relative (point critical) l).w
    rw [relative_center]
    norm_num
  have ht := inverse_continuousAt.tendsto
  rw [inverse_center] at ht
  filter_upwards [neighborhood,ht hs] with u hden h hu hne
  have hc := reconstruct u hu hden
  have hx : inverseChart u ≠ 0 := by
    intro he
    rw [he,chart_zero] at hc
    exact hne hc.symm
  simpa only [value_chart,hc,chart_zero] using h hx

/-- The strict local comparison is on the whole product of twelve real unit
quaternions. The rational competitor uses exactly the same exterior. -/
theorem WELL :
    unitState (point critical) ∧ unitState (point higher) ∧
    (∀ᶠ u : State in 𝓝 (point critical), unitState u → u ≠ point critical →
      physical u < physical (point critical)) ∧
    physical (point critical) + 212853/10000000 < physical (point higher) := by
  refine ⟨admissible_points.1,admissible_points.2,well_of_chart chart_strict,?_⟩
  rw [physical_point,physical_point]
  have hm : (212853/10000000 : ℝ) < (block staple higher : ℚ) - (block staple critical : ℚ) := by
    have h := (Rat.cast_lt (K := ℝ)).mpr height_margin
    simpa only [Rat.cast_div,Rat.cast_ofNat,Rat.cast_sub] using h
  linarith

/-- The matrix test controls the ordinary second derivative of the physical
action along every nonzero tangent direction in the right chart. -/
theorem physical_variations (v : Vec) (hv : v ≠ 0) :
    let F := fun t => physical (chart (ray v t))
    HasDerivAt F 0 0 ∧
    HasDerivAt (deriv F) (form (fun i j => (action.hess i j : ℝ)) v) 0 ∧
    deriv (deriv F) 0 < 0 := by
  change HasDerivAt (fun t => physical (chart (ray v t))) 0 0 ∧ _
  simp only [← value_chart]
  obtain ⟨d,hd,h0,hd'⟩ := line_derivatives action v
  have hz : d 0 = 0 := by simpa [Expr.first,linear,gradient_zero] using h0
  have he : deriv (fun t => action.value (ray v t)) = d := funext fun t => (hd t).deriv
  rw [he,hd'.deriv]
  exact ⟨by simpa only [hz] using hd 0,hd',negative_hessian v hv⟩

/-- The matrix is rational. Positive definiteness gives every leading minor
requested in the independent replay, including the full determinant. -/
def minusH : Matrix Axis Axis ℚ := fun i j => -action.hess i j

theorem rational_posDef
    (hn : ∀ v : Vec, v ≠ 0 → form (fun i j => (action.hess i j : ℝ)) v < 0) :
    minusH.PosDef := by
  apply Matrix.PosDef.of_dotProduct_mulVec_pos
  · apply Matrix.IsHermitian.ext
    intro i j
    simp [minusH,hess_symmetric action j i]
  · intro x hx
    let v : Vec := fun i => (x i : ℝ)
    have hv : v ≠ 0 := by
      intro he
      apply hx
      funext i
      have h := congrFun he i
      change (x i : ℝ) = 0 at h
      exact_mod_cast h
    have he : ((star x ⬝ᵥ minusH.mulVec x : ℚ) : ℝ) = -form (fun i j => (action.hess i j : ℝ)) v := by
      simp only [Matrix.mulVec,dotProduct,Pi.star_apply,star_trivial,minusH,Finset.mul_sum,
        Rat.cast_sum,Rat.cast_mul,Rat.cast_neg,form,← Finset.sum_neg_distrib]
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro j _
      dsimp [v]
      ring
    apply (Rat.cast_pos (K := ℝ)).mp
    rw [he]
    exact neg_pos.mpr (hn v hv)

theorem positive_leading_minors (n : ℕ) (hn : n ≤ 36) :
    0 < (minusH.submatrix (Fin.castLE hn) (Fin.castLE hn)).det := by
  let M := (Rat.castHom ℝ).mapMatrix minusH
  have hp : M.PosDef := by
    apply Matrix.PosDef.of_dotProduct_mulVec_pos
    · apply Matrix.IsHermitian.ext
      intro i j
      change star ((-action.hess j i : ℚ) : ℝ) = ((-action.hess i j : ℚ) : ℝ)
      rw [star_trivial,hess_symmetric]
    · intro v hv
      have he : star v ⬝ᵥ M.mulVec v = -form (fun i j => (action.hess i j : ℝ)) v := by
        simp only [Matrix.mulVec,dotProduct,Pi.star_apply,star_trivial,Finset.mul_sum,
          form,← Finset.sum_neg_distrib]
        apply Finset.sum_congr rfl
        intro i _
        apply Finset.sum_congr rfl
        intro j _
        change v i * (((-action.hess i j : ℚ) : ℝ) * v j) = _
        rw [Rat.cast_neg]
        ring
      rw [he]
      exact neg_pos.mpr (negative_hessian v hv)
  apply (Rat.cast_pos (K := ℝ)).mp
  change 0 < (Rat.castHom ℝ) _
  rw [RingHom.map_det]
  exact (hp.submatrix (Fin.castLE_injective hn)).det_pos

end WellCert

#print axioms WellCert.radius_nonneg
#print axioms WellCert.rho_den_pos
#print axioms WellCert.linear_add
#print axioms WellCert.linear_scale
#print axioms WellCert.form_add
#print axioms WellCert.form_scale
#print axioms WellCert.form_outer
#print axioms WellCert.form_slot
#print axioms WellCert.Expr.value_zero
#print axioms WellCert.Expr.kernel_zero
#print axioms WellCert.Expr.first_mul
#print axioms WellCert.Expr.expansion
#print axioms WellCert.Expr.continuous_radius
#print axioms WellCert.Expr.continuous_rho
#print axioms WellCert.Expr.continuous_value
#print axioms WellCert.Expr.continuous_kernel
#print axioms WellCert.error_bound
#print axioms WellCert.gram_nonneg
#print axioms WellCert.form_diag
#print axioms WellCert.descent_of_gram
#print axioms WellCert.unit_table_eq
#print axioms WellCert.field_table_eq
#print axioms WellCert.isum_eq
#print axioms WellCert.gram_cast
#print axioms WellCert.positive_sound
#print axioms WellCert.action_eq
#print axioms WellCert.Sparse.val_plus
#print axioms WellCert.Sparse.val_scale
#print axioms WellCert.Sparse.val_times
#print axioms WellCert.Sparse.val_neg
#print axioms WellCert.Sparse.d_eq
#print axioms WellCert.Sparse.dd_eq
#print axioms WellCert.read_write
#print axioms WellCert.write_read
#print axioms WellCert.one_slot
#print axioms WellCert.radius_three
#print axioms WellCert.LineJet.add
#print axioms WellCert.LineJet.neg
#print axioms WellCert.LineJet.mul
#print axioms WellCert.ray_zero
#print axioms WellCert.radius_ray
#print axioms WellCert.rho_jet
#print axioms WellCert.line_derivatives
#print axioms WellCert.chart_zero
#print axioms WellCert.value_chart
#print axioms WellCert.norm_mul
#print axioms WellCert.norm_stereo
#print axioms WellCert.unit_points
#print axioms WellCert.dot_cast
#print axioms WellCert.admissible_points
#print axioms WellCert.admissible_chart
#print axioms WellCert.inverse_axis
#print axioms WellCert.relative_center
#print axioms WellCert.inverse_center
#print axioms WellCert.relative_unit
#print axioms WellCert.reconstruct
#print axioms WellCert.hess_symmetric
#print axioms WellCert.residual_symmetric
#print axioms WellCert.Rows.r00
#print axioms WellCert.Rows.r01
#print axioms WellCert.Rows.r02
#print axioms WellCert.Rows.r03
#print axioms WellCert.Rows.r04
#print axioms WellCert.Rows.r05
#print axioms WellCert.Rows.r06
#print axioms WellCert.Rows.r07
#print axioms WellCert.Rows.r08
#print axioms WellCert.Rows.r09
#print axioms WellCert.Rows.r10
#print axioms WellCert.Rows.r11
#print axioms WellCert.Rows.r12
#print axioms WellCert.Rows.r13
#print axioms WellCert.Rows.r14
#print axioms WellCert.Rows.r15
#print axioms WellCert.Rows.r16
#print axioms WellCert.Rows.r17
#print axioms WellCert.Rows.r18
#print axioms WellCert.Rows.r19
#print axioms WellCert.Rows.r20
#print axioms WellCert.Rows.r21
#print axioms WellCert.Rows.r22
#print axioms WellCert.Rows.r23
#print axioms WellCert.Rows.r24
#print axioms WellCert.Rows.r25
#print axioms WellCert.Rows.r26
#print axioms WellCert.Rows.r27
#print axioms WellCert.Rows.r28
#print axioms WellCert.Rows.r29
#print axioms WellCert.Rows.r30
#print axioms WellCert.Rows.r31
#print axioms WellCert.Rows.r32
#print axioms WellCert.Rows.r33
#print axioms WellCert.Rows.r34
#print axioms WellCert.Rows.r35
#print axioms WellCert.checked_triangle
#print axioms WellCert.gram_error
#print axioms WellCert.gradient_zero
#print axioms WellCert.negative_hessian
#print axioms WellCert.chart_strict
#print axioms WellCert.local_field_identity
#print axioms WellCert.strength_pos
#print axioms WellCert.staple_cap
#print axioms WellCert.central_holonomy
#print axioms WellCert.height_margin
#print axioms WellCert.physical_point
#print axioms WellCert.continuous_relative_scalar
#print axioms WellCert.inverse_continuousAt
#print axioms WellCert.well_of_chart
#print axioms WellCert.WELL
#print axioms WellCert.physical_variations
#print axioms WellCert.rational_posDef
#print axioms WellCert.positive_leading_minors
