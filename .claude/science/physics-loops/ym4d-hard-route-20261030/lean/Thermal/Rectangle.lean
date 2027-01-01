import Thermal.BothLinks

/-! Any pair of reference link values gives a possible additive
fit. Its residual is a mixed difference of four log amplitudes. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k : PairFn (Slice R)}

def pin (e : Edge R) (g : SU2) : C(Slice R, Slice R) :=
  ⟨fun x i => if i = e then g else x i, by
    apply continuous_pi
    intro i
    by_cases h : i = e <;> simp only [h, if_true, if_false] <;> fun_prop⟩

theorem pin_put (e : Edge R) (a g : SU2) (x : Slice R) :
    pin e a ((rotateLink e g)⁻¹*x) = pin e a x := by
  funext i
  by_cases h : i = e <;> simp [pin,h,rotateLink]

def atLast (e : Edge R) (b : SU2) (h : PairFn (Slice R)) : PairFn (Slice R) :=
  ⟨fun z => h (z.1,pin e b z.2),by fun_prop⟩

def atFirst (f : Edge R) (a : SU2) (h : PairFn (Slice R)) : PairFn (Slice R) :=
  ⟨fun z => h (pin f a z.1,z.2),by fun_prop⟩

def rectAnchor (f e : Edge R) (a b : SU2) (h : PairFn (Slice R)) :=
  atLast e b h + atFirst f a (h - atLast e b h)

theorem anchor_first (f : Edge R) (a : SU2) (h : PairFn (Slice R)) :
    FirstFixed f (atFirst f a h) := by
  intro g z
  change h (pin f a ((rotateLink f g)⁻¹*z.2),z.1) = h (pin f a z.2,z.1)
  rw [pin_put]

theorem anchor_last (e : Edge R) (b : SU2) (h : PairFn (Slice R)) :
    FixedAt e (atLast e b h) := by
  intro g z
  change h (z.1,pin e b ((rotateLink e g)⁻¹*z.2)) = h (z.1,pin e b z.2)
  rw [pin_put]

theorem rectangle_log (f e : Edge R) (a b : SU2) (hk : StrictAmp k) (x y : Slice R) :
    (ampLog k hk - rectAnchor f e a b (ampLog k hk)) (x,y) =
      Real.log (k (x,y) * k (pin f a x,pin e b y) /
        (k (pin f a x,y) * k (x,pin e b y))) := by
  rw [Real.log_div (mul_pos (hk _) (hk _)).ne' (mul_pos (hk _) (hk _)).ne',
    Real.log_mul (hk _).ne' (hk _).ne',Real.log_mul (hk _).ne' (hk _).ne']
  simp only [ampLog,rectAnchor,atLast,atFirst,ContinuousMap.coe_mk,ContinuousMap.sub_apply,
    ContinuousMap.add_apply]
  ring

theorem anchor_fits {f e : Edge R} {a b : SU2} {d : ℝ} (hk : StrictAmp k)
    (he : errorEnergy k (recoupled f e k hk) hk (rectAnchor f e a b (ampLog k hk)) ≤
      d * costMass k) : FitsPair k f e d :=
  ⟨hk,_,_,anchor_last e b _,anchor_first f a _,he⟩

#print axioms pin_put
#print axioms anchor_first
#print axioms anchor_last
#print axioms rectangle_log
#print axioms anchor_fits
end
end GapChain.Thermal
