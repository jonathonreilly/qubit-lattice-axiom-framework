import WilsonSliceTiltGap

/-!
The same transfer acting on one field argument. Use pure tensors
to integrate pointwise inequalities over a pair of endpoints.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N]

def tensor (f g : Obs G N) : PairKernel G N :=
  ⟨fun p => f p.1 * g p.2,(f.continuous.comp continuous_fst).mul
    (g.continuous.comp continuous_snd)⟩

def Sym (T : PairKernel G N) := ∀ x y, T (x,y) = T (y,x)
def Pos (f : Obs G N) := ∀ x, 0 < f x
def Strict (T : PairKernel G N) := ∀ p, 0 < T p

variable [SecondCountableTopology G.Carrier] (T : PairKernel G N)

def act (f : Obs G N) : Obs G N :=
  ⟨fun x => ∫ y, T (x,y)*f y ∂base G N,by
    simpa only [Measure.restrict_univ] using
      continuous_parametric_integral_of_continuous (μ:=base G N)
        (f:=fun x y => T (x,y)*f y)
        (T.continuous.mul (f.continuous.comp continuous_snd)) isCompact_univ⟩

abbrev ip := test (base G N)

theorem tensor_pair (f g : Obs G N) : bracket T (tensor f g) = ip f (act T g) := by
  change (∫ p, tensor f g p*T p ∂(base G N).prod (base G N)) =
    ∫ x, (∫ y, T (x,y)*g y ∂base G N) * f x ∂base G N
  rw [integral_prod _ (bil_int T (tensor f g))]
  apply integral_congr_ae
  filter_upwards with x
  rw [← integral_mul_const]
  apply integral_congr_ae
  filter_upwards with y
  change f x * g y * T (x,y) = _
  ring

theorem transpose (s : Sym T) (V : PairKernel G N) :
    bracket T V = ∫ p, V (p.2,p.1)*T p ∂(base G N).prod (base G N) := by
  change (∫ p, V p * T p ∂(base G N).prod (base G N)) = _
  rw [integral_prod_symm _ (bil_int T V),
    integral_prod (fun p => V (p.2,p.1)*T p)
      (Information.integrable _ ((V.continuous.comp continuous_swap).mul T.continuous))]
  apply integral_congr_ae
  filter_upwards with x
  apply integral_congr_ae
  filter_upwards with y
  exact congrArg (V (y,x) * ·) (s y x)

theorem tensor_flip (s : Sym T) (f g : Obs G N) :
    bracket T (tensor f g) = ip g (act T f) := by
  rw [← tensor_pair,transpose T s]
  apply integral_congr_ae
  filter_upwards with p
  exact congrArg (· * T p) (mul_comm _ _)

theorem adj (s : Sym T) (f g : Obs G N) :
    ip f (act T g) = ip g (act T f) := by rw [← tensor_pair,tensor_flip T s]

theorem mono (pos : 0 ≤ T) : Monotone (bracket T) := by
  intro X Y h
  exact integral_mono (bil_int _ _) (bil_int _ _) fun p => mul_le_mul_of_nonneg_right (h p) (pos p)

theorem act_pos (p : Strict T) {f : Obs G N} (q : Pos f) : Pos (act T f) := by
  intro x
  have a (y) : 0 < T (x,y) * f y := mul_pos (p _) (q y)
  apply (integral_pos_iff_support_of_nonneg (fun y => (a y).le)
    (Information.integrable (base G N) ((T.continuous.comp
      (continuous_const.prodMk continuous_id)).mul f.continuous))).mpr
  rw [show Function.support (fun y => T (x,y) * f y) = Set.univ from
    Set.eq_univ_of_forall (fun y => (a y).ne'),measure_univ]
  exact zero_lt_one

#print axioms tensor_pair
#print axioms adj
#print axioms act_pos
end ObliqueWilson.Time.Flow
