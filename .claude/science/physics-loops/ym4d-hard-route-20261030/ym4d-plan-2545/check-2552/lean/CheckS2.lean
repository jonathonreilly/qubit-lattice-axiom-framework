import Std
/-!
Check 3c (row 2552), file 2: the rational content of the scalar steps, by derivations that differ
from the author's files. No `sorry`, no `native_decide`.

* `angleFull`: the whole angle step of (S11) in rational surrogates of the square roots
  (the author's file checks the margin corollary through one polynomial identity; here the
  certificate is a rotation: cos(θ_p + θ_B) ≤ cos θ_s, proved from monotonicity and the
  addition formulas, with a case split).
* `marginFloor`: p + b ≥ 1 + ζ gives ζ ≤ √(pb) − √((1−p)(1−b)) (difference times sum).
* `s17_iff`: (S17) is equivalent to p + b' ≥ 1 + ζ, both directions, b' without positive part.
* `s18_third`, `rootTest`: the consumer algebra of (S18) and of the one-duration test.
* `amgmSum`: the eigenvalue step in both inequalities of (S5), as an inequality on finite lists.
* `s5_grid`: (S5) itself on a grid of 2×2 integer instances (a guide in exact arithmetic).
-/
namespace CheckS2

theorem sq_nonneg' (x : Rat) : 0 ≤ x * x := by
  by_cases hx : 0 ≤ x
  · exact Rat.mul_nonneg hx hx
  · have hn : 0 ≤ -x := by grind
    have hp := Rat.mul_nonneg hn hn
    grind
#print axioms sq_nonneg'

theorem sq_le_sq' (a c : Rat) (ha : 0 ≤ a) (hac : a ≤ c) : a^2 ≤ c^2 := by
  have h := Rat.mul_nonneg (show 0 ≤ c - a by grind) (show 0 ≤ c + a by grind)
  grind
#print axioms sq_le_sq'

theorem le_of_sq_le_sq' (b d : Rat) (hb : 0 ≤ b) (_hd : 0 ≤ d) (h : d^2 ≤ b^2) : d ≤ b := by
  by_cases hdb : d ≤ b
  · exact hdb
  · have h1 : 0 < d - b := by grind
    have h2 : 0 < d + b := by grind
    have h3 := Rat.mul_pos h1 h2
    grind
#print axioms le_of_sq_le_sq'

/-- In the closed first quadrant of the unit circle the second coordinate decreases when the
first increases. -/
theorem sin_antitone (a b c d : Rat) (ha : 0 ≤ a) (hb : 0 ≤ b) (hd : 0 ≤ d)
    (h1 : a^2 + b^2 = 1) (h2 : c^2 + d^2 = 1) (hac : a ≤ c) : d ≤ b := by
  have h := sq_le_sq' a c ha hac
  exact le_of_sq_le_sq' b d hb hd (by grind)
#print axioms sin_antitone

/-- The angle step of (S11). (r,z) = (√s, √(1−s)), (c,d) = (√B, √(1−B)), (pc,ps) = (√p, √(1−p)),
(bc,bs) = (√b, √(1−b)); hypotheses: √p ≤ √(sB) + √((1−s)(1−B)) and b ≤ B.
Conclusion: √(pb) − √((1−p)(1−b)) ≤ √s. -/
theorem angleFull (r z c d pc ps bc bs : Rat)
    (hr : 0 ≤ r) (hz : 0 ≤ z) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hpc : 0 ≤ pc) (hps : 0 ≤ ps) (hbc : 0 ≤ bc) (hbs : 0 ≤ bs)
    (u1 : r^2 + z^2 = 1) (u2 : c^2 + d^2 = 1) (u3 : pc^2 + ps^2 = 1) (u4 : bc^2 + bs^2 = 1)
    (overlap : pc ≤ r*c + z*d) (hb : bc ≤ c) :
    pc*bc - ps*bs ≤ r := by
  have hbs' : d ≤ bs := sin_antitone bc bs c d hbc hbs hd u4 u2 hb
  have s2a := Rat.mul_nonneg hpc (show 0 ≤ c - bc by grind)
  have s2b := Rat.mul_nonneg hps (show 0 ≤ bs - d by grind)
  have step2 : pc*bc - ps*bs ≤ pc*c - ps*d := by grind
  by_cases hrc : c ≤ r
  · have hq := sq_nonneg' ps
    have hpc1 : pc ≤ 1 := le_of_sq_le_sq' 1 pc (by grind) hpc (by grind)
    have t1 := Rat.mul_nonneg (show 0 ≤ 1 - pc by grind) hc
    have t2 := Rat.mul_nonneg hps hd
    grind
  · have hrc' : r ≤ c := by grind
    have hzd : d ≤ z := sin_antitone r z c d hr hz hd u1 u2 hrc'
    have e1 := Rat.mul_nonneg (show 0 ≤ z - d by grind) hc
    have e2 := Rat.mul_nonneg hd (show 0 ≤ c - r by grind)
    have hS : 0 ≤ z*c - r*d := by grind
    have hunit : (r*c + z*d)^2 + (z*c - r*d)^2 = 1 := by grind
    have hps' : z*c - r*d ≤ ps :=
      sin_antitone pc ps (r*c + z*d) (z*c - r*d) hpc hps hS u3 hunit overlap
    have f1 := Rat.mul_nonneg (show 0 ≤ (r*c + z*d) - pc by grind) hc
    have f2 := Rat.mul_nonneg (show 0 ≤ ps - (z*c - r*d) by grind) hd
    have hfin : (r*c + z*d)*c - (z*c - r*d)*d = r := by grind
    grind
#print axioms angleFull

/-- Hence the bound (S11) itself: [√(pb) − √((1−p)(1−b))]₊² ≤ s, with s = r². -/
theorem s11 (r z c d pc ps bc bs : Rat)
    (hr : 0 ≤ r) (hz : 0 ≤ z) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hpc : 0 ≤ pc) (hps : 0 ≤ ps) (hbc : 0 ≤ bc) (hbs : 0 ≤ bs)
    (u1 : r^2 + z^2 = 1) (u2 : c^2 + d^2 = 1) (u3 : pc^2 + ps^2 = 1) (u4 : bc^2 + bs^2 = 1)
    (overlap : pc ≤ r*c + z*d) (hb : bc ≤ c) (hpos : 0 ≤ pc*bc - ps*bs) :
    (pc*bc - ps*bs)^2 ≤ r^2 :=
  sq_le_sq' _ _ hpos
    (angleFull r z c d pc ps bc bs hr hz hc hd hpc hps hbc hbs u1 u2 u3 u4 overlap hb)
#print axioms s11

/-- The margin remark after (S12): p + b ≥ 1 + ζ gives √(pb) − √((1−p)(1−b)) ≥ ζ. -/
theorem marginFloor (pc ps bc bs zeta : Rat)
    (hpc : 0 ≤ pc) (hps : 0 ≤ ps) (hbc : 0 ≤ bc) (hbs : 0 ≤ bs)
    (u3 : pc^2 + ps^2 = 1) (u4 : bc^2 + bs^2 = 1)
    (hz : 0 ≤ zeta) (margin : 1 + zeta ≤ pc^2 + bc^2) :
    zeta ≤ pc*bc - ps*bs := by
  have n1 := Rat.mul_nonneg hpc hbc
  have n2 := Rat.mul_nonneg hps hbs
  have q1 := sq_nonneg' (pc - bc)
  have q2 := sq_nonneg' (ps - bs)
  have hS1 : pc*bc + ps*bs ≤ 1 := by grind
  have hprod : (pc*bc - ps*bs) * (pc*bc + ps*bs) = pc^2 + bc^2 - 1 := by grind
  have hD : 0 ≤ pc*bc - ps*bs := by
    by_cases h : 0 ≤ pc*bc - ps*bs
    · exact h
    · by_cases hs : pc*bc + ps*bs ≤ 0
      · grind
      · have a1 : 0 < -(pc*bc - ps*bs) := by grind
        have a2 : 0 < pc*bc + ps*bs := by grind
        have a3 := Rat.mul_pos a1 a2
        grind
  have k := Rat.mul_nonneg hD (show 0 ≤ 1 - (pc*bc + ps*bs) by grind)
  grind
#print axioms marginFloor

/-- (S17) is the test p + b' ≥ 1 + ζ, where b' = (ℓ/m_{g²})(m_w²/J − m_{w²}) (no positive part),
written with denominators cleared: gm² = p·g2 and b'·g2·J = ℓ(wm² − J·w2). -/
theorem s17_iff (J ell g2 gm w2 wm zeta p bq : Rat)
    (hJ : 0 < J) (hg : 0 < g2)
    (hp : gm^2 = p*g2)
    (hb : bq*(g2*J) = ell*(wm^2 - J*w2)) :
    (J*(ell*w2 + (1+zeta)*g2 - gm^2) ≤ ell*wm^2) ↔ (1 + zeta ≤ p + bq) := by
  have hpos := Rat.mul_pos hJ hg
  have hb' : J*g2*bq = ell*wm^2 - J*ell*w2 := by grind
  constructor
  · intro h
    rw [hp] at h
    have h' : (J*g2)*(1+zeta) ≤ (J*g2)*(p+bq) := by grind
    exact Rat.le_of_mul_le_mul_left h' hpos
  · intro h
    have h' := Rat.mul_nonneg (show 0 ≤ (p + bq) - (1 + zeta) by grind) (Rat.le_of_lt hpos)
    rw [hp]
    grind
#print axioms s17_iff

/-- With the positive part: if b' < 0 and p ≤ 1 and ζ > 0, both tests fail together. -/
theorem s17_pospart (p bq zeta : Rat) (hp : p ≤ 1) (hz : 0 < zeta) (hb : bq < 0) :
    ¬ (1 + zeta ≤ p + 0) ∧ ¬ (1 + zeta ≤ p + bq) := by
  constructor <;> grind
#print axioms s17_pospart

/-- Third line of (S18) from (5): x = S_n/S_0, y = s_f·Y_n/S_0 ≤ x, bracket ≥ 0. -/
theorem s18_third (lhs x y br : Rat) (hbr : 0 ≤ br) (hxy : y ≤ x) (h5 : lhs ≤ (1 - x)*br) :
    lhs ≤ (1 - y)*br := by
  have h := Rat.mul_nonneg (show 0 ≤ x - y by grind) hbr
  grind
#print axioms s18_third

/-- One-duration test: for the positive root x of v²x² − (1−x)(k + v·x·w), w = 1/(ρT),
the condition of P (24)–(25) at s is the same as s > x. -/
theorem rootTest (v k w s x : Rat) (hv : 0 < v) (hk : 0 ≤ k) (hw : 0 < w)
    (hx : 0 < x) (hs : 0 < s)
    (root : v^2*x^2 - (1 - x)*(k + v*x*w) = 0) :
    (0 < v^2*s^2 - (1 - s)*(k + v*s*w)) ↔ x < s := by
  have hfac : x*(v^2*s^2 - (1 - s)*(k + v*s*w)) = (s - x)*((v^2 + v*w)*s*x + k) := by grind
  have hvv := Rat.mul_pos hv hv
  have hvw := Rat.mul_pos hv hw
  have hsx := Rat.mul_pos hs hx
  have hM : 0 < (v^2 + v*w)*s*x + k := by
    have h1 := Rat.mul_pos (show 0 < v*v + v*w by grind) hsx
    grind
  constructor
  · intro h
    have h1 := Rat.mul_pos hx h
    by_cases hxs : x < s
    · exact hxs
    · have h2 := Rat.mul_nonneg (show 0 ≤ x - s by grind) (Rat.le_of_lt hM)
      grind
  · intro h
    have h1 := Rat.mul_pos (show 0 < s - x by grind) hM
    by_cases hP : 0 < v^2*s^2 - (1 - s)*(k + v*s*w)
    · exact hP
    · have h2 := Rat.mul_nonneg (Rat.le_of_lt hx)
        (show 0 ≤ -(v^2*s^2 - (1 - s)*(k + v*s*w)) by grind)
      grind
#print axioms rootTest

/-! ### (S5): the eigenvalue step on finite lists, and a grid of exact 2×2 instances -/

structure Ent where
  x : Rat
  y : Rat
  a : Rat

/-- Σ 2·x·y·a ≤ Σ (x² + y²)·a for weights a ≥ 0: with x = λ_i^L, y = λ_j^L, a = |E_ij|² it is the
first display under (S5); with x = λ_i^q, y = λ_j^q, a = |X_ij|² it is the second inequality. -/
theorem amgmSum (l : List Ent) (h : ∀ e ∈ l, 0 ≤ e.a) :
    (l.map (fun e => 2*(e.x*e.y)*e.a)).sum ≤ (l.map (fun e => (e.x^2 + e.y^2)*e.a)).sum := by
  induction l with
  | nil => simp only [List.map_nil, List.sum_nil]; grind
  | cons e l ih =>
    have h1 := h e (by simp)
    have h2 := ih (fun r hr => h r (by simp [hr]))
    have q := sq_nonneg' (e.x - e.y)
    have t := Rat.mul_nonneg q h1
    simp only [List.map_cons, List.sum_cons]
    grind
#print axioms amgmSum

/-- 2×2 instances in the eigenbasis of U = diag(u1,u2), X symmetric with entries x11, x12, x22,
L = 4, d = 1, q = L − 2d = 2. W = U³XU³. For a real symmetric 2×2 matrix the squared trace norm is
tr² when det ≥ 0 and tr² − 4·det when det < 0. -/
def s5ok (u1 u2 : Int) (x11 x12 x22 : Int) : Bool :=
  let w11 := u1^3 * x11 * u1^3
  let w12 := u1^3 * x12 * u2^3
  let w22 := u2^3 * x22 * u2^3
  let tr := w11 + w22
  let det := w11 * w22 - w12 * w12
  let tn2 := if det < 0 then tr^2 - 4*det else tr^2
  let Z := u1^8 + u2^8
  let mid := x11^2 * u1^2 * u1^2 + 2 * (x12^2 * u1^2 * u2^2) + x22^2 * u2^2 * u2^2
  let last := x11^2 * u1^4 + x12^2 * u2^4 + x12^2 * u1^4 + x22^2 * u2^4
  decide (tn2 ≤ Z * mid) && decide (mid ≤ last)

def us : List Int := [1, 2, 3, 5]
def xs : List Int := [-3, -2, -1, 0, 1, 2, 3]

theorem s5_grid :
    (us.all fun u1 => us.all fun u2 => xs.all fun x11 => xs.all fun x12 => xs.all fun x22 =>
      s5ok u1 u2 x11 x12 x22) = true := by decide +kernel
#print axioms s5_grid

/-- The bound is attained (so the constant in the first inequality of (S5) cannot be lowered):
U = identity, X = identity gives ‖W‖₁² = 4 = Z·mid. -/
theorem s5_equality : (1^3*1*1^3 + 1^3*1*1^3 : Int)^2 = (1^8 + 1^8) * (1 + 0 + 1) := by decide
#print axioms s5_equality

/-- The flip-loss numerator of (S16) by factoring, in the stochastic variables
(pp, qp) = (p_{l+v}, q_{l+v}), (pm, qm) = (p_{l−v}, q_{l−v}); no use of the exponential form. -/
theorem flipFactor (pp qp pm qm : Rat) :
    (pp*pm + qp*qm)*(pp*qp) - (qm*pp^3 + pm*qp^3) = (pp - qp)*(pp + qp)*(pm*qp - qm*pp) := by grind
#print axioms flipFactor

theorem flipGap (pp qp pm qm : Rat) (h1 : pp + qp = 1) (h2 : pm + qm = 1) :
    2*(pm*qp - qm*pp) = (pm - qm) - (pp - qp) := by grind
#print axioms flipGap

end CheckS2
