import WilsonSliceReverse

/-!
Use one reference time y to hold the right boundary data for
each lower path, even when the actual endpoint moves.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information
variable {G : GaugeModel} {N : ℕ} [NeZero N]

def atY (y : ℕ) (x : Site N) : Site N := Function.update x 2 (y : ZMod N)

theorem here (y : ℕ) {x : Site N} (hx : (x 2).val = y) : atY y x = x := by
  rw [atY,← hx,ZMod.natCast_zmod_val,Function.update_eq_self]

omit [NeZero N] in
theorem there (y : ℕ) (hy : y < N) (x : Site N) : (atY y x 2).val = y := by
  simp [atY,ZMod.val_natCast,Nat.mod_eq_of_lt hy]

def setEnd (z y : ℕ) (U : Field G N) : Field G N :=
  fun x => if (x 2).val = z then U (atY y x) else U x

def two (I : Slab N) (y : ℕ) (U V : Field G N) : Field G N :=
  fun x => if (x 2).val = I.a then U (atY y x) else V (atY y x)

omit [NeZero N] in
theorem set_cont (z y : ℕ) : Continuous (setEnd (G:=G) (N:=N) z y) := by
  apply continuous_pi
  intro x
  by_cases h : (x 2).val = z <;> simp only [setEnd,h,↓reduceIte] <;> fun_prop

omit [NeZero N] in
theorem two_cont (I : Slab N) (y : ℕ) :
    Continuous (Function.uncurry (two (G:=G) I y)) := by
  apply continuous_pi
  intro x
  by_cases h : (x 2).val = I.a <;> simp only [Function.uncurry,two,h,↓reduceIte] <;> fun_prop

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
    (β : ℝ) (y : ℕ) (I : Slab N)

def lowerPath (q : Bool) : Obs G N :=
  ⟨fun U => insertAt ct β I q (setEnd I.b y U),
    (insertAt ct β I q).continuous.comp (set_cont _ _)⟩

def kernel : C(Field G N × Field G N,ℝ) :=
  ⟨fun p => path I.depth β ct true (two I y p.1 p.2),
    (path I.depth β ct true).continuous.comp (two_cont I y)⟩

theorem lower_here (q : Bool) : lowerPath ct β I.b I q = insertAt ct β I q := by
  ext U
  have e : setEnd I.b I.b U = U := by
    funext x
    by_cases h : (x 2).val = I.b <;> simp only [setEnd,h,↓reduceIte]
    rw [here I.b h]
  simp only [lowerPath,ContinuousMap.coe_mk,e]

theorem lower_pos : 0 ≤ lowerPath ct β y I false := by
  intro U
  simp only [lowerPath,insert_one]
  exact (path_pos I.depth β ct false _).le

theorem lower_abs (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (U : Field G N) :
    |lowerPath ct β y I true U| ≤ 4*lowerPath ct β y I false U := by
  simp only [lowerPath,ContinuousMap.coe_mk,insert_one,insert_mark,ContinuousMap.mul_apply,
    abs_mul,abs_of_pos (path_pos I.depth β ct false _)]
  rw [mul_comm 4]
  exact mul_le_mul_of_nonneg_left (predict_abs ct β tr I.depth 3 _) (path_pos I.depth β ct false _).le

#print axioms kernel
#print axioms lower_abs
end ObliqueWilson.Time.Transfer
