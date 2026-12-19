import Init

/-!
Row 2195 (gap-effkp-fable). Closed rational arithmetic used in gap-effkp-fable.md.
Only arithmetic is checked here. The Haar bound, the exploration, the Mayer step,
the Bessel series enclosures, the bounds 2718/1000 < e < 27183/10000 and every
cited walk count are written arguments in the note or in rows 2159/2165/2186.
Nonnegative rationals are pairs (n, d) of naturals, d > 0. `sub` is truncated;
every use is guarded by an explicit order check in the same theorem.
-/
namespace EffKP

set_option maxRecDepth 100000
set_option maxHeartbeats 40000000

structure Q where
  n : Nat
  d : Nat

abbrev q (n d : Nat) : Q := ⟨n, d⟩
abbrev Q.add (a b : Q) : Q := ⟨a.n * b.d + b.n * a.d, a.d * b.d⟩
abbrev Q.mul (a b : Q) : Q := ⟨a.n * b.n, a.d * b.d⟩
abbrev Q.sub (a b : Q) : Q := ⟨a.n * b.d - b.n * a.d, a.d * b.d⟩
abbrev Q.div (a b : Q) : Q := ⟨a.n * b.d, a.d * b.n⟩
abbrev Q.pow (a : Q) (k : Nat) : Q := ⟨a.n ^ k, a.d ^ k⟩
abbrev Q.le (a b : Q) : Prop := a.n * b.d ≤ b.n * a.d
abbrev Q.lt (a b : Q) : Prop := a.n * b.d < b.n * a.d
abbrev Q.dpos (a : Q) : Prop := 0 < a.d
abbrev one : Q := q 1 1
abbrev nat (k : Nat) : Q := q k 1

infixl:65 " +. " => Q.add
infixl:70 " *. " => Q.mul
infixl:65 " -. " => Q.sub
infixl:70 " /. " => Q.div

-- Row 2165's price polynomials (library/gap-inner-astra62.md, "The full rooted price").
abbrev alpha : Q := q 7489 7500
abbrev wOf (x : Q) : Q := nat 25 *. x.pow 2
abbrev tailDen (x : Q) : Q := one -. alpha *. (wOf x).pow 3
abbrev T (x : Q) : Q := (one +. wOf x +. (wOf x).pow 2) /. tailDen x
abbrev S (x : Q) : Q :=
  nat 2 *. (nat 4 *. x.pow 4 +. nat 168 *. x.pow 6 +. nat 1428 *. x.pow 8 +.
    nat 61201 *. x.pow 10 +. nat 1340000 *. x.pow 12 +. nat 30000000 *. x.pow 14 +.
    nat 690000000 *. x.pow 16 +. nat 15800000000 *. x.pow 18 +.
    nat 365000000000 *. x.pow 20 +. nat 8400000000000 *. x.pow 22) +.
  nat 2 *. nat 219315546593750 *. x.pow 24 *. T x
abbrev Z (x : Q) : Q :=
  nat 2 *. (nat 24 *. x.pow 6 +. nat 4 *. x.pow 8 +. nat 360 *. x.pow 10 +.
    nat 5114 *. x.pow 12 +. nat 110000 *. x.pow 14) +.
  nat 2 *. nat 6585990 *. x.pow 16 *. T x
abbrev H (x : Q) : Q :=
  nat 4 *. x.pow 4 +. nat 712 *. x.pow 8 +. nat 24481 *. x.pow 10 +.
  nat 447000 *. x.pow 12 +. nat 4 *. nat 804974 *. x.pow 14 +.
  nat 4 *. nat 6585990 *. x.pow 16 *. T x
abbrev cube (x : Q) : Q := nat 48 *. x.pow 6
abbrev U (x : Q) : Q := S x -. cube x
abbrev P (x : Q) : Q := Z x +. (U x *. H x) /. (one -. nat 2 *. U x)
-- 1 + u + u^2/2 + u^3/(6(1-u/4)) >= exp u for 0 <= u < 4.
abbrev Eup (u : Q) : Q :=
  one +. u +. u.pow 2 /. nat 2 +. u.pow 3 /. (nat 6 *. (one -. u /. nat 4))
-- Bessel enclosures, t = beta^2/4 (same series bounds as row 2165, "Bessel check").
abbrev A2hi (t : Q) : Q :=
  one +. t /. nat 3 +. t.pow 2 /. nat 24 +. t.pow 3 /. (nat 360 *. (one -. t /. nat 24))
abbrev A2lo (t : Q) : Q := one +. t /. nat 3 +. t.pow 2 /. nat 24
abbrev A1lo (t : Q) : Q := one +. t /. nat 2 +. t.pow 2 /. nat 12 +. t.pow 3 /. nat 144
abbrev A1hi (t : Q) : Q :=
  one +. t /. nat 2 +. t.pow 2 /. nat 12 +. t.pow 3 /. (nat 144 *. (one -. t /. nat 20))
abbrev tOf (b : Q) : Q := b.pow 2 /. nat 4
abbrev rhi (b : Q) : Q := b /. nat 4 *. A2hi (tOf b) /. A1lo (tOf b)
abbrev rlo (b : Q) : Q := b /. nat 4 *. A2lo (tOf b) /. A1hi (tOf b)

-- Guards shared by the price evaluations at x: tail pole, cube term below S, 2U < 1.
abbrev priceGuards (x : Q) : Prop :=
  (alpha *. (wOf x).pow 3).lt one ∧ (cube x).le (S x) ∧ (nat 2 *. U x).lt one

/-! ## Theorem B constants at beta_0 = 7/10 -/
abbrev beta7 : Q := q 7 10
abbrev RU : Q := q 1715331 10000000
abbrev k65 : Q := q 1147 360
abbrev c1 : Q := q 16 10000
abbrev x1 : Q := q 17241 100000
abbrev P1 : Q := q 1465 1000000
abbrev eta : Q := q 1 5000
abbrev Astar : Q := q 1 1000000
abbrev Pi2 : Q := q 1 1000000
abbrev Pc : Q := q 16 10000
abbrev chi : Q := c1 +. Pc +. Astar +. Pi2
abbrev uc : Q := nat 2 *. chi +. nat 8 *. eta
abbrev xc : Q := q 4323 25000
abbrev Sc : Q := q 27619 1000000
abbrev Pi1 : Q := q 5847 100000
abbrev qo : Q := q 9719 50000
abbrev G : Q := nat 173
abbrev k3 : Q := chi +. nat 2 *. eta +. nat 2 *. G
abbrev Cup : Q := nat (41 * 10 ^ 15)
abbrev eps : Q := q 1 (10 ^ 22)
abbrev kappa : Q := nat 352

theorem bessel7 :
    ((tOf beta7) /. nat 24).lt one ∧ (rhi beta7).le RU := by decide

theorem pure7 :
    ((k65 *. c1) /. nat 4).lt one ∧ (RU *. Eup (k65 *. c1)).le x1 ∧
    priceGuards x1 ∧ (P x1).le P1 ∧ P1.lt c1 := by decide

theorem mixed7fug :
    (uc /. nat 4).lt one ∧ (RU *. Eup uc).le xc ∧ priceGuards xc ∧
    (S xc).le Sc ∧ (P xc).le Pc := by decide

theorem mixed7walk :
    (nat 2 *. Sc +. nat 2 *. Astar).lt one ∧
    ((nat 2 *. Sc) /. (one -. (nat 2 *. Sc +. nat 2 *. Astar))).le Pi1 ∧
    (nat 2 *. Sc).lt one ∧
    ((nat 2 *. Sc *. (nat 2 *. Astar)) /.
      ((one -. (nat 2 *. Sc +. nat 2 *. Astar)) *. (one -. nat 2 *. Sc))).le Pi2 ∧
    ((nat 2 *. Pi1) /. nat 4).lt one ∧ (xc *. Eup (nat 2 *. Pi1)).le qo ∧
    (nat 5 *. qo).lt one ∧ ((nat 25 *. qo) /. (one -. nat 5 *. qo)).le G := by decide

theorem final7 :
    ((nat 2 *. eta) /. nat 4).lt one ∧
    (nat 4 *. Eup (nat 2 *. eta) *. (nat 10000 +. q 1 30000).pow 4).le Cup ∧
    (Cup *. (eps /. nat 8)).le Astar ∧ P1.lt c1 ∧
    (Cup *. (eps /. nat 8)).le (c1 -. P1) ∧
    (k3 +. nat 4 +. eps /. nat 8).le kappa ∧
    -- N(4) <= 1/16 from e >= 2718/1000 and e <= 27183/10000
    (nat 16 +. nat 14 *. q 27183 10000).le ((q 2718 1000).pow 4) := by decide

/-! ## The crude open-walk criterion fails at 4/5 (K3 for that pricing) -/
abbrev x45 : Q := q 15 77
theorem crude45 :
    one.lt (nat 5 *. x45 *.
      (one +. nat 2 *. (nat 4 *. (nat 4 *. x45.pow 4 +. nat 168 *. x45.pow 6)))) := by decide

/-! ## Proposition A constants at beta_1 = 4/5 against the endpoint of rows 2186/2187 -/
abbrev b0 : Q := q 816009490 1000000000
abbrev b1 : Q := q 4 5
abbrev SG : Q := q 245349 250000
abbrev SGlo : Q := q 98 100
abbrev c86 : Q := q 45458565 10000000000
abbrev bb : Q := (q 20065024 100000000).pow 14
abbrev t86 : Q := one +. b0.pow 2 /. nat 24
abbrev R86 : Q := (b0 /. nat 4) /. t86
abbrev h86 : Q := nat 4 *. R86.pow 6
abbrev rate86 : Q := c86 -. bb -. nat 12 *. h86
abbrev delta : Q := q 10 17 *. (one -. SG)
abbrev RBB : Q := nat 12 *. (c86 -. bb)
abbrev Aa : Q := q 2 100000

theorem sigma45 :
    ((tOf b1) /. nat 24).lt one ∧ ((tOf b0) /. nat 24).lt one ∧
    ((tOf b1) /. nat 20).lt one ∧ ((tOf b0) /. nat 20).lt one ∧
    (rhi b1 /. rlo b0).le SG ∧ SGlo.le (rlo b1 /. rhi b0) ∧ SG.lt one := by decide

theorem propA45 :
    bb.le c86 ∧ (nat 12 *. h86).le (c86 -. bb) ∧ SG.le one ∧ (SG.pow 6).le one ∧
    (Aa *. (one +. (nat 2 *. RBB) /. (q 2718 1000 *. (bb +. delta)))).le
      ((one -. SG.pow 6) *. rate86) ∧
    (nat 2 *. Aa).le (bb +. delta) ∧
    -- kappa = 11/2 leaves kappa' >= 5: 52(c-b) + (1-sigma)/sigma <= 1/2
    (nat 52 *. (c86 -. bb) +. (one -. SGlo) /. SGlo).le (q 1 2) ∧
    -- N_pl(5) <= 1/15 from e bounds, and eps/15 <= Aa at eps = 3/10^4
    (nat 90 +. nat 20 *. q 27183 10000).le ((q 2718 1000).pow 5) ∧
    ((q 3 10000) /. nat 15).le Aa := by decide

#print axioms bessel7
#print axioms pure7
#print axioms mixed7fug
#print axioms mixed7walk
#print axioms final7
#print axioms crude45
#print axioms sigma45
#print axioms propA45

end EffKP
