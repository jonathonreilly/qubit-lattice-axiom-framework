import WilsonSliceFlowReverse

/-! Test powers on an arbitrary positive vector on the Haar field. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

def sectionAt (K : PairKernel G N) (x : Field G N) : Obs G N :=
  ⟨fun y => K (x,y),K.continuous.comp (continuous_const.prodMk continuous_id)⟩

theorem ip_sym (g f : Obs G N) : ip g f = ip f g := symmetry _ g f

theorem ip_mono {f : Obs G N} (h : Pos f) : Monotone (ip f) := by
  intro g k e
  exact integral_mono (mul_int (base G N) g f) (mul_int (base G N) k f)
    fun x => mul_le_mul_of_nonneg_right (e x) (h x).le

theorem ip_abs {f : Obs G N} (h : Pos f) (g : Obs G N) : |ip f g| ≤ ip f |g| := by
  rw [abs_le]
  constructor
  · rw [← map_neg]
    apply ip_mono h
    intro x
    exact neg_abs_le (g x)
  · apply ip_mono h
    intro x
    exact le_abs_self (g x)

def orbit (T : PairKernel G N) (f : Obs G N) : ℕ → Obs G N
  | 0 => f
  | i+1 => act T (orbit T f i)

variable {T : PairKernel G N} (s : Sym T) (p : Strict T) (f : Obs G N)

theorem orbit_add (i j : ℕ) : orbit T f (i+j) = orbit T (orbit T f i) j := by
  induction j with
  | zero => rfl
  | succ j ih => rw [← add_assoc,orbit,ih,orbit]

include p in
theorem orbit_pos (pf : Pos f) (i : ℕ) : Pos (orbit T f i) := by
  induction i with
  | zero => exact pf
  | succ i ih => exact act_pos T p ih

include s in
theorem shift_ip (g : Obs G N) (i : ℕ) : ip (orbit T f i) g = ip f (orbit T g i) := by
  induction i generalizing g with
  | zero => rfl
  | succ i ih =>
    rw [orbit,ip_sym,adj T s,ih,show i+1 = 1+i by omega,orbit_add]
    rfl

include p in
theorem abs_diff (g : Obs G N) (i : ℕ) :
    |orbit T f i - orbit T g i| ≤ orbit T |f-g| i := by
  induction i with
  | zero => exact le_rfl
  | succ i ih =>
    intro x
    have t : Pos (sectionAt T x) := fun _ => p _
    rw [orbit,orbit,orbit]
    change |act T (orbit T f i) x - act T (orbit T g i) x| ≤ act T (orbit T |f-g| i) x
    have a (v : Obs G N) : act T v x = ip (sectionAt T x) v := ip_sym v (sectionAt T x)
    rw [a,a,a,← map_sub]
    exact (ip_abs t _).trans (ip_mono t ih)

structure Powers (K : ℕ → PairKernel G N) (m : ℕ) : Prop where
  sym : Sym (K 1)
  pos : Strict (K 1)
  step : ∀ i, 0 < i → i < m → ∀ x,
    act (K 1) (sectionAt (K i) x) = sectionAt (K (i+1)) x

namespace Powers
variable {K : ℕ → PairKernel G N} {m i j : ℕ} (a : Powers K m)
include a

theorem rows (hi : 0 < i) (hm : i+j ≤ m) (x : Field G N) :
    orbit (K 1) (sectionAt (K i) x) j = sectionAt (K (i+j)) x := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [orbit,ih (by omega),a.step _ (by omega) (by omega),add_assoc]

theorem strict (hi : 0 < i) (hm : i ≤ m) : Strict (K i) := by
  rintro ⟨x,y⟩
  have h := orbit_pos a.pos (sectionAt (K 1) x) (fun _ => a.pos _) (i-1)
  rw [a.rows (by decide) (by omega),show 1+(i-1)=i by omega] at h
  exact h y

theorem apply_at (hi : 0 < i) (hm : i ≤ m) : act (K i) f = orbit (K 1) f i := by
  ext x
  have eq := a.rows (i:=1) (j:=i-1) (by decide) (by omega) x
  rw [show 1+(i-1)=i by omega] at eq
  change ip f (sectionAt (K i) x) = _
  rw [← eq,← shift_ip a.sym]
  conv_rhs => rw [← Nat.sub_add_cancel hi,orbit]
  rfl

end Powers
#print axioms shift_ip
#print axioms abs_diff
#print axioms Powers.apply_at
end ObliqueWilson.Time.Flow
