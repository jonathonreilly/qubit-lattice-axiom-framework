import WilsonWall

/-!
Conditioning preserves oddness across a strip between retained
walls, provided the observable avoids the open strip. The proof
uses a pair of auxiliary Haar fields.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable {r s : ℕ} (K : ℕ → Bool)

def avoids (r s : ℕ) (x : Obs G N) : Prop :=
  ∀ U V, (∀ y, d.r y ≤ r ∨ s ≤ d.r y → U y = V y) → x U = x V

private def mix (s : ℕ) (V W : Field G N) := sew d (fun k => decide (k < s)) V W

private def swapStrip (r s : ℕ) (V W : Field G N) :=
  recouple d r (mix d s V W) (mix d s W V)

omit [SecondCountableTopology G.Carrier] in
private theorem strip_int (r s : ℕ) (f : Field G N × Field G N → ℝ) :
    (∫ p, f (swapStrip d r s p.1 p.2, swapStrip d r s p.2 p.1)
      ∂(base G N).prod (base G N)) = ∫ p, f p ∂(base G N).prod (base G N) := by
  rw [← recouple_int d r f,← exchange_int d (fun k => decide (k < s))
    (fun p => f (recouple d r p.1 p.2,recouple d r p.2 p.1))]
  rfl

omit [SecondCountableTopology G.Carrier] [NeZero N] in
private theorem strip_val (rs : r < s) (U V W : Field G N) (y : Site N)
    (hy : d.r y ≤ r ∨ s ≤ d.r y) :
    sew d K (flip d r U) (swapStrip d r s V W) y = flip d r (sew d K U V) y := by
  funext a
  cases k : K (d.r y)
  all_goals
    rcases hy with h|h
    · simp [sew,swapStrip,recouple,mix,Fold.flip,turn,d.stable,k,h,h.trans_lt rs]
    · simp [sew,swapStrip,recouple,mix,Fold.flip,k,not_lt.mpr h,not_le.mpr (rs.trans_le h)]

omit [SecondCountableTopology G.Carrier] in
private theorem first_swap (rs : r < s) (hs : K s) (U V W : Field G N) :
    action G (sew d K U (mix d s V W)) + action G (sew d K (flip d r U) (mix d s W V)) =
    action G (sew d K U V) + action G (sew d K (flip d r U) W) := by
  let A := sew d K U V
  let B := sew d K (flip d r U) W
  have same (x : Site N) (hx : d.r x = s) : A x = B x := by
    simp [A,B,sew,Fold.flip,hx,hs,not_le.mpr rs]
  have a : sew d K U (mix d s V W) = sew d (tailMask s) B A := by
    funext x
    rcases lt_or_ge (d.r x) s with p|p
    · simp [A,sew,tailMask,mix,p,not_le.mpr p]
    · simp [B,sew,tailMask,mix,Fold.flip,p,not_lt.mpr p,not_le.mpr (rs.trans_le p)]
  have b : sew d K (flip d r U) (mix d s W V) = sew d (tailMask s) A B := by
    funext x
    rcases lt_or_ge (d.r x) s with p|p
    · simp [B,sew,tailMask,mix,p,not_le.mpr p]
    · simp [A,sew,tailMask,mix,Fold.flip,p,not_lt.mpr p,not_le.mpr (rs.trans_le p)]
  have eq (X : Field G N) : sew d (tailMask s) X X = X := by
    funext x
    simp [sew]
  rw [a,b,← additive d same A B,eq,eq]

omit [SecondCountableTopology G.Carrier] in
private theorem two_swaps (symm : SymmTrace G) (rs : r < s) (hr : K r) (hs : K s)
    (U V W : Field G N) :
    action G (sew d K (flip d r U) (swapStrip d r s V W)) +
      action G (sew d K U (swapStrip d r s W V)) =
    action G (sew d K U V) + action G (sew d K (flip d r U) W) := by
  rw [← first_swap d K rs hs U V W]
  apply splice d symm r
  · intro y hy
    funext a
    cases b : K (d.r y) <;> simp [sew,swapStrip,recouple,Fold.flip,turn,d.stable,hy,b]
  · intro y hy
    funext a
    cases b : K (d.r y) <;> simp [sew,swapStrip,recouple,Fold.flip,turn,d.stable,hy,b]
  · intro y hy
    rcases hy.eq_or_lt with e|e
    · simp [sew,← e,hr]
    · simp [sew,swapStrip,recouple,not_le.mpr e]
  · intro y hy
    rcases hy.eq_or_lt with e|e
    · simp [sew,← e,hr]
    · simp [sew,swapStrip,recouple,not_le.mpr e]

theorem strip_odd (symm : SymmTrace G) (rs : r < s) (hr : K r) (hs : K s)
    {x : Obs G N} (locality : avoids d r s x) (odd : ∀ U, x (flip d r U) = - x U)
    (U : Field G N) :
    project d K ct β x (flip d r U) = -project d K ct β x U := by
  let Y := flip d r U
  let w := fun (L V : Field G N) => weight β (sew d K L V)
  let v := fun (L V : Field G N) => w L V * x (sew d K L V)
  have p (L : Field G N) : 0 < ∫ V, w L V ∂base G N :=
    marginal_pos d K (weight_cont ct β) (fun _ => Real.exp_pos _) L
  change (∫ V, v Y V ∂base G N) / (∫ V, w Y V ∂base G N) =
    -((∫ V, v U V ∂base G N) / (∫ V, w U V ∂base G N))
  rw [← neg_div,div_eq_div_iff (p Y).ne' (p U).ne',neg_mul,
    ← integral_prod_mul (v Y) (w U),← integral_prod_mul (v U) (w Y),← integral_neg,
    ← strip_int d r s (fun p => v Y p.1 * w U p.2)]
  apply integral_congr_ae
  filter_upwards with p
  have a : x (sew d K Y (swapStrip d r s p.1 p.2)) = - x (sew d K U p.1) :=
    (locality _ _ (strip_val d K rs U p.1 p.2)).trans (odd _)
  have b : w Y (swapStrip d r s p.1 p.2) * w U (swapStrip d r s p.2 p.1) =
      w U p.1 * w Y p.2 := by
    simp only [w,Y,weight,← Real.exp_add,← mul_add,two_swaps d K symm rs hr hs]
  simp only [v,a]
  linarith only [congrArg (fun t : ℝ => t * x (sew d K U p.1)) b]

#print axioms strip_odd
end Orbit
end ObliqueWilson.Wave
