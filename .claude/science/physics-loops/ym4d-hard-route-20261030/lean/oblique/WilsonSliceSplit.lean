import WilsonSliceBalance

/-!
Split every plaquette at a layer of link origins. Faces wholly on
the separator receive half weight on each side. No independence
assumption is made about the boundary links.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Split
open Fold Wave
variable {N : ℕ} (d : Depth N)

def side (up : Bool) (k : ℕ) : Prop := if up then 3 ≤ k else k ≤ 3

def whole (up : Bool) (p : Face N) :=
  let x := p.val.1
  let a := p.val.2.1
  let b := p.val.2.2
  side up (d.r x) ∧ side up (d.r (x + Pi.single a 1)) ∧ side up (d.r (x + Pi.single b 1))

open scoped Classical in
def fraction (up : Bool) (p : Face N) : ℝ :=
  if whole d up p then (if whole d (!up) p then 1/2 else 1) else 0

theorem full (p : Face N) : fraction d true p + fraction d false p = 1 := by
  have h : whole d false p ∨ whole d true p := by
    simpa only [whole,side,↓reduceIte,Bool.false_eq_true] using
      inside_outside d 3 p.val.1 p.val.2.1 p.val.2.2
  by_cases l : whole d true p
  · by_cases r : whole d false p <;> norm_num [fraction,l,r]
  · norm_num [fraction,l,h.resolve_right l]

variable {G : GaugeModel} [NeZero N] (β : ℝ)

def piece (up : Bool) (U : Field G N) :=
  Real.exp (-β * ∑ p : Face N, fraction d up p * energy G U p)

theorem pieces (U : Field G N) :
    piece d β true U * piece d β false U = weight β U := by
  rw [piece,piece,weight,← Real.exp_add,← mul_add,← sum_add_distrib]
  simp only [← add_mul,full,one_mul,action]

theorem localize {up : Bool} {U V : Field G N}
    (h : ∀ x, side up (d.r x) → U x = V x) :
    piece d β up U = piece d β up V := by
  unfold piece
  congr 2
  apply sum_congr rfl
  rintro ⟨⟨x,a,b⟩,e⟩ _
  by_cases hx : whole d up ⟨(x,a,b),e⟩
  · rw [block_same d (side up) h x a b e hx.1 hx.2.1 hx.2.2]
  · simp [fraction,hx]

def wall (k : ℕ) := decide (k = 3)

variable (ct : Continuous G.normalizedRealTrace)

include ct in
theorem piece_cont (up : Bool) : Continuous (piece (G := G) d β up) :=
  Real.continuous_exp.comp (continuous_const.mul (continuous_finsetSum _ fun p _ =>
    continuous_const.mul (face_cont G ct p)))

variable [SecondCountableTopology G.Carrier]

def path (up : Bool) : Obs G N :=
  ⟨marginal d wall (piece d β up),marginal_cont d _ (piece_cont d β ct up)⟩

theorem path_pos (up : Bool) (U : Field G N) : 0 < path d β ct up U :=
  marginal_pos d _ (piece_cont d β ct up) (fun _ => Real.exp_pos _) U

theorem factorize (U : Field G N) :
    path d β ct true U * path d β ct false U = marginal d wall (weight β) U := by
  let X := fun V : Field G N => sew d wall U V
  let ν := base G N
  let K := tailMask 3
  let f := fun p : Field G N × Field G N => weight β (X p.1)
  change (∫ V, piece d β true (X V) ∂ν) * (∫ V, piece d β false (X V) ∂ν) =
    ∫ V, weight β (X V) ∂ν
  have i : (∫ p, f p ∂ν.prod ν) = ∫ V, weight β (X V) ∂ν := by
    simpa [f,ν] using
      integral_fun_fst (μ := ν) (ν := ν) (fun V => weight β (X V))
  rw [← integral_prod_mul,← i,← exchange_int d K f]
  apply integral_congr_ae
  filter_upwards with p
  have a : piece d β true (X p.1) = piece d β true (X (sew d K p.1 p.2)) := by
    apply localize
    intro y hy
    have e : 3 ≤ d.r y := hy
    simp [X,K,sew,tailMask,e]
  have b : piece d β false (X p.2) = piece d β false (X (sew d K p.1 p.2)) := by
    apply localize
    intro y hy
    have e : d.r y ≤ 3 := hy
    rcases e.eq_or_lt with eq|lt
    · simp [X,sew,wall,eq]
    · simp [X,K,sew,tailMask,not_le.mpr lt]
  rw [a,b,pieces]
  rfl

#print axioms full
#print axioms pieces
#print axioms localize
#print axioms factorize
end ObliqueWilson.Time.Split
