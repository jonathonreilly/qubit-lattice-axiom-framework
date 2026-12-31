import WilsonShearIntegration

/-! The other clover component on the reflecting plane varies
with the rotated link. Its centered difference supplies the
divergence term in integration by parts. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Ward
open Information Information.Junction Overlap.Two
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ} (per : N = 2*B) (d : Step) (j : Fin 3) (i : Fin 4)

def mag (N : ℕ) : Obs G N := ⟨Wall.component j 0 i,Wall.component_cont _ _ _⟩

def slope (N : ℕ) : Obs G N :=
  ⟨fun U => (mag j i N (act unit j i true U) - mag j i N (act unit j i false U))/2,
    (((mag j i N).continuous.comp (change_cont _ _)).sub
      ((mag j i N).continuous.comp (change_cont _ _))).div_const _⟩

theorem sine (w : SU) :
    coord (spin d j true * w) j.succ - coord (spin d j false * w) j.succ =
    d.y * (coord (spin unit j true * w) j.succ - coord (spin unit j false * w) j.succ) := by
  have h (r : Step) (s) :
      coord (spin r j s * w) j.succ = τ (spin r j s * (w*axes j.succ true)) := by
    rw [← mul_assoc,cyc]
    exact (evaluate _ j.succ true).symm
  simp only [h,Response.linear,Bool.false_eq_true,↓reduceIte,show unit.y = 1 from rfl]
  ring

omit [NeZero N] in
theorem moved (hn : 2 ≤ N) (a : i ≠ 0) (s t u : Bool) (U : Field G N) :
    plaquette (act d j i s U) i 0 t u =
    (if t then (show G.Carrier from spin d j s) * plaquette U i 0 t u else plaquette U i 0 t u) := by
  let V := act d j i s U
  have at_zero (x : Site N) : V x 0 = U x 0 := by
    by_cases e : x = 0 <;> simp [V,act,changeLinks,Tangent.moveLeg,Temporal.leg,Ne.symm a,e]
  have at_i (x : Site N) (ne : x ≠ 0) : V x i = U x i := by simp [V,act,changeLinks,ne]
  let r : G.Carrier := spin d j s
  have here : V 0 i = r * U 0 i := by
    simp [V,act,changeLinks,Tangent.moveLeg,Temporal.leg,r]
  have b : (Pi.single i 1 : Site N) ≠ 0 := by simpa using next_ne hn (0:Site N) i
  have c : offset (N:=N) 0 u ≠ 0 := by
    have z : (Pi.single 0 1 : Site N) ≠ 0 := by simpa using next_ne hn (0:Site N) 0
    cases u <;> simp [offset,Pi.single_neg,z]
  have v : (offset 0 u - Pi.single i 1 : Site N) ≠ 0 := by
    intro e
    have z := congrFun (sub_eq_zero.mp e) i
    simp only [offset,Pi.single_eq_of_ne a,Pi.single_eq_same] at z
    apply b
    simp [← z]
  change plaquette V i 0 t u = if t then r * plaquette U i 0 t u else plaquette U i 0 t u
  cases t <;> simp only [plaquette,edge,↓reduceIte,Bool.false_eq_true,zero_sub,at_zero,here,at_i _ c,at_i _ v,
    at_i _ (show -(Pi.single i 1 : Site N) ≠ 0 from neg_ne_zero.mpr b),mul_assoc]

omit [NeZero N] in
theorem response (hn : 2 ≤ N) (a : i ≠ 0) :
    linear_response j i (mag j i N) (slope j i N) := by
  intro u U
  have r (t s : Bool) :
      coord (plaquette (act u j i true U) i 0 t s) j.succ -
      coord (plaquette (act u j i false U) i 0 t s) j.succ =
      u.y * (coord (plaquette (act unit j i true U) i 0 t s) j.succ -
        coord (plaquette (act unit j i false U) i 0 t s) j.succ) := by
    cases t <;> simp only [moved _ j i hn a,↓reduceIte,Bool.false_eq_true,sub_self,mul_zero]
    exact sine u j _
  simp only [slope,mag,ContinuousMap.coe_mk,Wall.component,Wall.impulse]
  linarith only [r true true,r true false,r false true,r false false]

omit [NeZero N] in
theorem mag_le (U : Field G N) : |mag j i N U| ≤ 1 := by
  let f (s t) := coord (plaquette U i 0 t s) j.succ
  exact alt_bound (F:=f) fun _ _ => Response.bound _ _

omit [NeZero N] in
theorem slope_le (U : Field G N) : |slope j i N U| ≤ 1 := by
  change |(mag j i N (act unit j i true U) - mag j i N (act unit j i false U))/2| ≤ 1
  rw [abs_le]
  constructor <;> linarith only [abs_le.mp (mag_le j i (act unit j i true U)),
    abs_le.mp (mag_le j i (act unit j i false U))]

#print axioms response
#print axioms mag_le
#print axioms slope_le
end Ward
end ObliqueWilson.Time.Shear
