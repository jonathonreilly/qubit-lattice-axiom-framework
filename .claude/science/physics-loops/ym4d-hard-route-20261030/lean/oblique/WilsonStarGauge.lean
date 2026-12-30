import WilsonStarPin

/-!
Each endpoint transformation reverses the observed trace.
The star average integrates out all links out of the origin.
For the remaining origins the two changes have disjoint support.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem gauge_put (i : Site N) (h : Site N → G.Carrier) (U V : Field G N) :
    put i (gauge h U) (gauge h V) = gauge h (put i U V) := by
  funext x a
  by_cases e : x=i <;> simp [e,put,Fold.gauge]

theorem avg_gauge (cy : Cyclic G) (i : Site N) (β : ℝ) (h : Site N → G.Carrier)
    (f : Field G N → ℝ) (U : Field G N) :
    avg i β f (gauge h U) = avg i β (fun V => f (gauge h V)) U := by
  have change (g : Field G N → ℝ) : (∫ V, g (gauge h V) ∂base G N) =
      ∫ V, g V ∂base G N := by simpa [vary] using vary_int (1 : Field G N) h g
  have e (V : Field G N) : weight β (gauge h V) = weight β V := by
    simp only [weight,action,gauge_face cy]
  unfold avg
  rw [← change (fun V => weight β (put i (gauge h U) V) * f (put i (gauge h U) V)),
    ← change (fun V => weight β (put i (gauge h U) V))]
  simp only [gauge_put,e]

def contrast (U : Field G N) :=
  (G.normalizedRealTrace (U 0 1) - G.normalizedRealTrace (U 0 0))/2

def tip (N : ℕ) (a : Fin 4) : Site N := Pi.single a 1

def ends (z : G.Carrier) (a : Fin 4) (x : Site N) :=
  if x = tip N a then z⁻¹ else 1

def sourceEnd (z : G.Carrier) (x : Site N) :=
  if x = 0 then z else ends (G := G) z 0 x

omit [NeZero N] in
theorem tip_ne (size : 2 ≤ N) (j : Fin 4) : tip N j ≠ 0 := by
  have : Fact (1 < N) := ⟨size⟩
  intro e
  have t := congrFun e j
  simp [tip] at t

omit [NeZero N] in
theorem tips_ne (size : 2 ≤ N) : tip N 0 ≠ tip N 1 := by
  have : Fact (1 < N) := ⟨size⟩
  intro e
  have t := congrFun e 0
  simp [tip] at t

variable (cy : Cyclic G) (z : G.Carrier)
  (rev : ∀ g, G.normalizedRealTrace (z*g) = -G.normalizedRealTrace g)

include cy rev in
omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem signs (size : 2 ≤ N) (U : Field G N) :
    contrast (gauge (ends (G := G) z 0) U) = link 0 U ∧
    contrast (gauge (sourceEnd (G := G) z) U) = -link 0 U ∧
    contrast (gauge (ends (G := G) z 1) U) = -link 0 U := by
  have r (g : G.Carrier) : G.normalizedRealTrace (g*z) = -G.normalizedRealTrace g :=
    (cy _ _).trans (rev _)
  have e (h : Site N → G.Carrier) (a : Fin 4) :
      gauge h U 0 a = h 0 * U 0 a * (h (tip N a))⁻¹ := by simp [Fold.gauge,tip]
  simp only [contrast,e,link,sourceEnd,ends,ite_true,if_neg (tip_ne size 0),
    if_neg (tip_ne size 1),if_neg (tip_ne size 0).symm,if_neg (tip_ne size 1).symm,
    if_neg (tips_ne size),if_neg (tips_ne size).symm,one_mul,inv_one,mul_one,inv_inv,r,rev]
  constructor
  · ring
  constructor <;> ring

def level (x : Site N) : ZMod N := ∑ a, x a

omit [NeZero N] in
theorem level_step (x : Site N) (a : Fin 4) :
    level (x+Pi.single a 1) = level x + 1 := by
  simp [level,sum_add_distrib,Pi.single_apply]

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem left_support {x : Site N} (ne : x ≠ 0) (off : level x ≠ -1) :
    gauge (sourceEnd (G := G) z) (1 : Field G N) x =
      gauge (ends (G := G) z 0) (1 : Field G N) x := by
  funext a
  have h : x + Pi.single a 1 ≠ 0 := by
    intro h
    apply off
    have e := level_step x a
    rw [h,show level (0 : Site N) = 0 by simp [level]] at e
    exact eq_neg_of_add_eq_zero_left e.symm
  simp [Fold.gauge,sourceEnd,ne,h]

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem right_support (size : 3 ≤ N) {x : Site N} (on : level x = -1) (d : Fin 4) :
    gauge (ends (G := G) z d) (1 : Field G N) x = 1 := by
  have : Fact (1 < N) := ⟨by omega⟩
  have a : level (tip N d) = 1 := by simp [level,tip,Pi.single_apply]
  have ne : x ≠ tip N d := by
    intro h
    rw [h,a] at on
    have b : (2 : ZMod N) = 0 := by rw [show (2 : ZMod N) = 1+1 by ring]; exact eq_neg_iff_add_eq_zero.mp on
    have c := congrArg ZMod.val b
    rw [show (2 : ZMod N) = ↑(2:ℕ) by norm_num,ZMod.val_natCast,Nat.mod_eq_of_lt size] at c
    simp at c
  funext j
  have h : x + Pi.single j 1 ≠ tip N d := by
    intro h
    have e := level_step x j
    rw [h,a,on,neg_add_cancel] at e
    exact one_ne_zero e
  simp [Fold.gauge,ends,ne,h]

#print axioms avg_gauge
#print axioms signs
#print axioms left_support
#print axioms right_support
end ObliqueWilson.Local.Star
