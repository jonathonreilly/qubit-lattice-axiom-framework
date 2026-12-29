import WilsonChain

/-!
Boundary and saturation checks. The binary examples are elementary
finite laws, separate from Yang–Mills. They show which uses of a
cut response would be invalid without more dynamical information.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] (d : Depth N)

theorem zero_response (K : ℕ → Bool) (i : ℕ) (U : Field G N) :
    response d K 0 i U = 0 := by
  simp [response,marginal,weight]

theorem constant_response (K : ℕ → Bool) (β : ℝ) (i : ℕ) (x : G.Carrier) :
    response (G := G) d K β i (fun _ _ => x) = 0 := by
  have e : shift d K i (G := G) (fun _ _ => x) = fun _ _ => x := by
    funext y a
    by_cases h : K i <;> by_cases k : d.r y ≤ i <;> simp [shift,flip,turn,h,k]
  simp only [response,e,sub_self,zero_div]

theorem zero_pair [SecondCountableTopology G.Carrier]
    (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G) {y : Site N}
    (far : 4 < d.r y) : pair G 0 y = 0 := by
  let K := fun _ : ℕ => true
  let f := fun U : Field G N => mark G 0 U * mark G y U
  have keepF : Kept d K f := by
    intro U V
    rw [show sew d K U V = U by funext x; simp [sew,K]]
  have odd (i : ℕ) (hi : i ∈ ({2} : Finset ℕ)) (U : Field G N) : f (flip d i U) = -f U := by
    rw [Finset.mem_singleton.mp hi]
    dsimp only [f]
    rw [inner d le_rfl,outer d far,neg_mul]
  rw [pair,fold_int d K ct symm 0 (f := f) ((mark_cont ct 0).mul (mark_cont ct y))
      keepF (by simp [K]) odd]
  simp [factors,zero_response]

#print axioms zero_response
#print axioms constant_response
#print axioms zero_pair
end ObliqueWilson.Fold

namespace ObliqueWilson.Binary

def bond (t x y : ℝ) := 1+t*x*y
def decimate (t x y : ℝ) :=
  (bond t x 1 * bond t 1 y + bond t x (-1) * bond t (-1) y)/2

theorem two_bonds (t x y : ℝ) : decimate t x y = bond (t^2) x y := by
  unfold decimate bond
  ring

/-- When we delete the only separator, the two cuts coincide on
what remains. Their mixed determinant is nonzero. -/
theorem missing (t : ℝ) (h : t ≠ 0) :
    decimate t 1 1 * decimate t 1 1 ≠ decimate t (-1) 1 * decimate t (-1) 1 := by
  rw [two_bonds,two_bonds]
  unfold bond
  nlinarith only [sq_pos_of_ne_zero h]

def q (a b : ℝ) := (a-b)/(a+b)

/-- Direct enumeration over the four sign choices on an orbit. -/
theorem orbit (a b c d : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    a*c - a*d - b*c + b*d = (a*c + a*d + b*c + b*d) * (q a b * q c d) := by
  have x := (add_pos ha hb).ne'
  have y := (add_pos hc hd).ne'
  unfold q
  field_simp
  ring

/-- The inner sign x carries the prediction. A second sign z is
an independent spectator given outer labels y and w. -/
def wt (s t x z y w : ℝ) := bond s x y * bond t z w

theorem predict (s t y w : ℝ) :
    (wt s t 1 1 y w + wt s t 1 (-1) y w - wt s t (-1) 1 y w - wt s t (-1) (-1) y w)/4 =
      s*y := by
  unfold wt bond
  ring

/-- For s=0 the true prediction vanishes, yet turning both signs
costs t². This can be arbitrarily near one at strictly positive weights. -/
theorem spectator (t z w x : ℝ) (hz : z^2 = 1) (hw : w^2 = 1) :
    q (wt 0 t x z 1 w) (wt 0 t (-x) (-z) 1 w) ^ 2 = t^2 := by
  have e : q (wt 0 t x z 1 w) (wt 0 t (-x) (-z) 1 w) = t*z*w := by
    unfold q wt bond
    ring_nf
  rw [e,mul_pow,mul_pow,hz,hw,mul_one,mul_one]

#print axioms missing
#print axioms orbit
#print axioms predict
#print axioms spectator
end ObliqueWilson.Binary
