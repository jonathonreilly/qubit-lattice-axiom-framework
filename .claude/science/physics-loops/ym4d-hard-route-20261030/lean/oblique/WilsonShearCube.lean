import WilsonShearTorus

/-! A concrete spatial test. Average over a t by t by t cube
at each end of a separation t in the time direction. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

def cubeSite (N t : ℕ) (p : Fin t × Fin t × Fin t) : Site N :=
  ![(p.1.val:ZMod N),(p.2.1.val:ZMod N),0,(p.2.2.val:ZMod N)]

def cube (N t : ℕ) := univ.image (cubeSite N t)

def average (N t : ℕ) (x : Site N) : ℝ :=
  if x ∈ cube N t then 1 / (t:ℝ)^3 else 0

variable {t B : ℕ}

omit [NeZero N] in
theorem volume (fit : t ≤ N) : (cube N t).card = t^3 := by
  have r (p : Fin t) : (p.val:ZMod N).val = p.val := by
    rw [ZMod.val_natCast,Nat.mod_eq_of_lt (p.isLt.trans_le fit)]
  have a : Function.Injective (cubeSite N t) := by
    intro p q e
    have k (i : Fin 4) := congrArg ZMod.val (congrFun e i)
    exact Prod.ext (Fin.ext ((r p.1).symm.trans ((k 0).trans (r q.1))))
      (Prod.ext (Fin.ext ((r p.2.1).symm.trans ((k 1).trans (r q.2.1))))
        (Fin.ext ((r p.2.2).symm.trans ((k 3).trans (r q.2.2)))))
  rw [cube,card_image_of_injective _ a,card_univ]
  simp [pow_succ,mul_assoc]

omit [NeZero N] in
theorem time_zero : Ward.spatial (average N t) := by
  intro x h
  have p : x ∈ cube N t := by by_contra a; exact h (if_neg a)
  obtain ⟨u,_,rfl⟩ := mem_image.mp p
  rfl

theorem unit_mass (ht : 0 < t) (fit : t ≤ N) :
    ∑ x, average N t x = 1 ∧ (t:ℝ)^3 * norm2 (average N t) = 1 := by
  have p : (t:ℝ) ≠ 0 := by positivity
  simp only [norm2,average,ite_pow,zero_pow (by decide : 2 ≠ 0),← sum_filter,
    show univ.filter (· ∈ cube N t) = cube N t by ext; simp,
    sum_const,nsmul_eq_mul,volume fit,Nat.cast_pow]
  constructor <;> field_simp

theorem cube_pair (per : N = 2*B) (bp : 0 ≤ β) (ht : 14 ≤ t) (fit : t ≤ B) :
    (t:ℝ)^4 * β^2 * |V β (expand (average N t) (clover N)) t| ≤ 5374781568 :=
  inverse_four β per bp time_zero ht fit
    (unit_mass (N:=N) (t:=t) (by omega) (by omega)).2.le

#print axioms volume
#print axioms unit_mass
#print axioms cube_pair
end ObliqueWilson.Time.Shear
