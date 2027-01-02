-- FINISH row 2234: exact finite checks used by the hand proofs in cmteg-signedpressure-opus.md.
-- Init only; plain `decide`; no sorry, no native_decide.
namespace R2234

/-- Gaussian integers as pairs (re, im). -/
def gmul (a b : Int × Int) : Int × Int := (a.1 * b.1 - a.2 * b.2, a.1 * b.2 + a.2 * b.1)
def gadd (a b : Int × Int) : Int × Int := (a.1 + b.1, a.2 + b.2)

/-- Pauli matrices: sigma a i j, indices 0/1. -/
def sigma : Nat → Nat → Nat → Int × Int
  | 1, 0, 1 => (1, 0) | 1, 1, 0 => (1, 0)
  | 2, 0, 1 => (0, -1) | 2, 1, 0 => (0, 1)
  | 3, 0, 0 => (1, 0) | 3, 1, 1 => (-1, 0)
  | _, _, _ => (0, 0)

def delta (i j : Nat) : Int := if i = j then 1 else 0

/-- Fierz identity: sum_a sigma_a[i][j] sigma_a[k][l] = 2 d_il d_jk - d_ij d_kl. -/
def fierzAt (i j k l : Nat) : Bool :=
  let lhs := gadd (gmul (sigma 1 i j) (sigma 1 k l))
               (gadd (gmul (sigma 2 i j) (sigma 2 k l)) (gmul (sigma 3 i j) (sigma 3 k l)))
  lhs == (2 * delta i l * delta j k - delta i j * delta k l, 0)

def fierzAll : Bool :=
  [0,1].all fun i => [0,1].all fun j => [0,1].all fun k => [0,1].all fun l => fierzAt i j k l

theorem fierz : fierzAll = true := by decide

/-- Casimir: sum_a (sigma_a sigma_a)[i][k] = 3 d_ik, so sum_a (i sigma_a/2)^2 = -(3/4) Id. -/
def casAt (i k : Nat) : Bool :=
  let sq (a : Nat) := gadd (gmul (sigma a i 0) (sigma a 0 k)) (gmul (sigma a i 1) (sigma a 1 k))
  gadd (sq 1) (gadd (sq 2) (sq 3)) == (3 * delta i k, 0)

theorem casimir : ([0,1].all fun i => [0,1].all fun k => casAt i k) = true := by decide

/-- q = 2 bookkeeping: H = 6 (2N)^4 = 96 N^4; 1/100 = 8 * (1/800); 1/800 = 4 * (1/3200);
    strip split 1/6 + 1/12 = 1/4; tail 32/128 = 1/4. -/
theorem q2_constants :
    6 * 2^4 = 96 ∧ 800 = 8 * 100 ∧ 3200 = 4 * 800 ∧ (2 + 1) * 4 = 12 ∧ 32 * 4 = 128 := by decide

/-- One-cut contraction factor: 2^-4 (four half traces) * 2^-4 (four vertex joins) * 4 = 2^-6;
    two cuts give 2^-12 = 1/4096; derivative of u^4 v^4 is 16 u^3 v^3. -/
theorem contraction_constants : 2^4 * 2^4 = 4 * 2^6 ∧ 2^6 * 2^6 = 4096 ∧ 4 * 4 = 16 := by decide

/-- Late uniform star threshold at q = 2 with debit 1/3200:
    (27/10)^27 >= 3200 * H_32 with H_32 = 6 * 64^4; e >= 65/24 >= 27/10;
    2h(b-1) at h = 23/4, b = 15/4 is 253/8 >= 31 = 27 + 4. -/
theorem star_threshold :
    3200 * (6 * 64^4) * 10^27 ≤ 27^27 ∧ 27 * 24 ≤ 65 * 10 ∧ 31 * 8 ≤ 23 * 11 := by decide

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- J_1(4) < 0: with L = 8! 9!, the scaled terms 2^(2k+1) L/(k!(k+1)!) satisfy
    t0 + t2 + t4 + t6 + t8 < t1 + t3 + t5 + t7 (partial sum to k = 7 plus the first omitted term). -/
def t4 (k : Nat) : Nat := 2^(2*k+1) * (fact 8 * fact 9 / (fact k * fact (k+1)))
theorem t4_exact : (List.range 9).all (fun k => fact 8 * fact 9 % (fact k * fact (k+1)) == 0) = true := by decide
theorem J1_at_4_neg : t4 0 + t4 2 + t4 4 + t4 6 + t4 8 < t4 1 + t4 3 + t4 5 + t4 7 := by decide

/-- J_1(3) > 0: with L = 2^7 3! 4!, scaled terms 3^(2k+1) 2^(6-2k) (3!4!/(k!(k+1)!)), k <= 3,
    satisfy t0 - t1 + t2 - t3 > 0. -/
def t3 (k : Nat) : Nat := 3^(2*k+1) * 2^(6-2*k) * (fact 3 * fact 4 / (fact k * fact (k+1)))
theorem t3_exact : (List.range 4).all (fun k => fact 3 * fact 4 % (fact k * fact (k+1)) == 0) = true := by decide
theorem J1_at_3_pos : t3 1 + t3 3 < t3 0 + t3 2 := by decide

/-- Boundary graph of a cut with k = 2iw+1: E = 4(k-1)(k^3-(k-2)^3), V = k^4-(k-2)^4,
    E - V = 16(k-1)^3 and E <= 25(k-1)^3 (finite replay for 4 <= k < 100; hand proof for all k). -/
def Ecut (k : Nat) : Nat := 4 * (k-1) * (k^3 - (k-2)^3)
def Vcut (k : Nat) : Nat := k^4 - (k-2)^4
set_option maxRecDepth 20000 in
theorem cut_graph_replay :
    ((List.range 96).map (· + 4)).all
      (fun k => Ecut k - Vcut k == 16 * (k-1)^3 && Ecut k ≤ 25 * (k-1)^3 && Vcut k ≤ Ecut k) = true := by decide

/-- Chessboard count: 2^25 * (2^-10)^(8/3) < 1, i.e. 2^75 < 2^80. -/
theorem chess_count : 25 * 3 < 10 * 8 := by decide

end R2234

#print axioms R2234.fierz
#print axioms R2234.casimir
#print axioms R2234.q2_constants
#print axioms R2234.contraction_constants
#print axioms R2234.star_threshold
#print axioms R2234.t4_exact
#print axioms R2234.J1_at_4_neg
#print axioms R2234.t3_exact
#print axioms R2234.J1_at_3_pos
#print axioms R2234.cut_graph_replay
#print axioms R2234.chess_count
