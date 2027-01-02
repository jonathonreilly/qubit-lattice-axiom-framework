/-
Lemma C.6 (b): the torus states converge when all sides go to infinity in whatever way.

ι is the set of directions, a box is a function ι → Nat (the sides). d i N and S i N are the numbers d_i(N), S_i(N) of Section 1,
E N is the expectation of a fixed observable on the torus N, and loc i the number of steps it uses in direction i.

Hypotheses (proved by hand in the text):
  Thy : Lemma 1.2 (a), (b), (c), the identity of Lemma 1.3, and inequality (Cc) of C.2 for N_j <= v <= 2 N_j;
  Loc : Lemma C.6 (a).
Conclusion (limit): let D be a list of at most 4 different directions, B a box, and suppose d_i <= u at the box with the side B_i in
direction i and 2 B_j in the other directions j of D, for every i in D, where 4^f u <= 4/100, f = length of D. If N_i >= 2 B_i and loc i <= B_i
for i in D, and N_l = B_l for l not in D, then |E(N) - E(2B)| <= 25 (4^f - 1) u, where 2B has the sides 2 B_i for i in D and B_l otherwise.

Boxes with a side 0 play no role; the hypotheses hold for them too if one puts d = S = E = 0 there and takes loc i >= 1.
The values lie in an arbitrary linearly ordered field K, so the statement covers the real numbers.
-/
set_option linter.unusedSectionVars false
set_option linter.unusedVariables false
open Lean.Grind Std

variable {K : Type} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]
variable {ι : Type} [DecidableEq ι]

def upd (N : ι → Nat) (i : ι) (v : Nat) : ι → Nat := fun l => if l = i then v else N l

/-- the box with the sides 4 B_l for l in S, 2 B_l for the other l in D, and B_l for l not in D -/
def bS (D S : List ι) (B : ι → Nat) : ι → Nat := fun l => if l ∈ S then 4 * B l else if l ∈ D then 2 * B l else B l

/-- the box N(i,S) of Lemma C.2 -/
def bi (D S : List ι) (i : ι) (B : ι → Nat) : ι → Nat := upd (bS D S B) i (B i)

structure Thy (d S : ι → (ι → Nat) → K) : Prop where
  dnn : ∀ i N, 0 ≤ d i N
  b : ∀ i N, d i N ≤ 1/10 → S i N ≤ 54/100 * d i N
  c : ∀ i N, d i N ≤ 1/10 → d i (upd N i (2 * N i)) ≤ 3/5 * (d i N * d i N)
  x : ∀ i j N, i ≠ j → d i (upd N j (2 * N j)) = 2 * d i N - 2 * d j N + d j (upd N i (2 * N i))
  cc : ∀ i j N v, i ≠ j → N j ≤ v → v ≤ 2 * N j →
        d i (upd N j v) ≤ 2 * (d i N + S j (upd N i (2 * N i))) + 2 * S j N

structure Loc (S : ι → (ι → Nat) → K) (E : (ι → Nat) → K) (loc : ι → Nat) : Prop where
  up : ∀ i N t M, N i = 2 * t → N i ≤ M → loc i ≤ t → E (upd N i M) - E N ≤ 4 * S i (upd N i t)
  lo : ∀ i N t M, N i = 2 * t → N i ≤ M → loc i ≤ t → E N - E (upd N i M) ≤ 4 * S i (upd N i t)

theorem sq_mono {x e : K} (h0 : 0 ≤ x) (h : x ≤ e) : x * x ≤ e * e := by
  have h1 : x * x ≤ x * e := OrderedRing.mul_le_mul_of_nonneg_left h h0
  have h2 : x * e ≤ e * e := OrderedRing.mul_le_mul_of_nonneg_right h (by grind)
  grind
theorem small_sq {e c : K} (h0 : 0 ≤ e) (h : e ≤ c) : e * e ≤ c * e :=
  OrderedRing.mul_le_mul_of_nonneg_right h h0
theorem sq_bound {x c e : K} (h0 : 0 ≤ x) (h : x ≤ c * e) : x * x ≤ (c * c) * (e * e) := by
  have := sq_mono h0 h
  grind

/-! ### Identities between boxes -/
theorem dbl_self (D S : List ι) (i : ι) (B : ι → Nat) (hi : i ∈ D) (hS : i ∉ S) :
    upd (bi D S i B) i (2 * bi D S i B i) = bS D S B := by
  funext l
  simp only [bi, upd, bS]
  by_cases h : l = i
  · subst h; simp [hi, hS]
  · simp [h]

theorem dbl_other (D S : List ι) (i j : ι) (B : ι → Nat) (hj : j ∈ D) (hS : j ∉ S) (hij : i ≠ j) :
    upd (bi D S i B) j (2 * bi D S i B j) = bi D (j :: S) i B := by
  funext l
  simp only [bi, upd, bS, List.mem_cons]
  have hji : j ≠ i := fun h => hij h.symm
  by_cases h : l = j
  · subst h; simp [hj, hS, hji]; omega
  · by_cases h2 : l = i
    · simp [h2, hij]
    · simp [h, h2]

/-! ### Lemma C.2 -/
/-- the constants h_0, ..., h_3 -/
def hc : Nat → K
  | 0 => 1
  | 1 => 2006/1000
  | 2 => 404/100
  | _ => 82/10

theorem hstep (s : Nat) (hs : s < 3) (u y z : K) (hu0 : 0 ≤ u) (hu : u ≤ 1/100) (hy : y ≤ hc s * u)
    (hz : z ≤ 3/5 * ((hc s * hc s) * (u * u))) : 2 * y + z ≤ hc (s+1) * u := by
  have huu := small_sq hu0 hu
  have hs' : s = 0 ∨ s = 1 ∨ s = 2 := by omega
  rcases hs' with h | h | h <;> subst h <;> simp only [hc] at * <;> grind

theorem hsmall (s : Nat) (hs : s ≤ 3) (u : K) (hu0 : 0 ≤ u) (hu : u ≤ 1/100) : hc s * u ≤ 1/10 := by
  have hs' : s = 0 ∨ s = 1 ∨ s = 2 ∨ s = 3 := by omega
  rcases hs' with h | h | h | h <;> subst h <;> simp only [hc] <;> grind

theorem c2 {d S : ι → (ι → Nat) → K} (T : Thy d S) (D : List ι) (B : ι → Nat) (u : K) (hu0 : 0 ≤ u) (hu : u ≤ 1/100)
    (hU : ∀ i, i ∈ D → d i (bi D [] i B) ≤ u) :
    ∀ R : List ι, R.Nodup → R.length ≤ 3 → (∀ l, l ∈ R → l ∈ D) → ∀ i, i ∈ D → i ∉ R → d i (bi D R i B) ≤ hc R.length * u
  | [], _, _, _, i, hi, _ => by
    have := hU i hi
    simp only [List.length_nil, hc]
    grind
  | j :: R, hn, hl, hsub, i, hi, hni => by
    have hn' := List.nodup_cons.mp hn
    have hl' : R.length < 3 := by simp only [List.length_cons] at hl; omega
    have hsub' : ∀ l, l ∈ R → l ∈ D := fun l h => hsub l (List.mem_cons_of_mem _ h)
    have hjD : j ∈ D := hsub j List.mem_cons_self
    have hij : i ≠ j := fun h => hni (h ▸ List.mem_cons_self)
    have hiR : i ∉ R := fun h => hni (List.mem_cons_of_mem _ h)
    have y := c2 T D B u hu0 hu hU R hn'.2 (by omega) hsub' i hi hiR
    have yj := c2 T D B u hu0 hu hU R hn'.2 (by omega) hsub' j hjD hn'.1
    have sm := hsmall R.length (by omega) u hu0 hu
    have e := T.x i j (bi D R i B) hij
    rw [dbl_other D R i j B hjD hn'.1 hij, dbl_self D R i B hi hiR] at e
    have z := T.c j (bi D R j B) (by grind)
    rw [dbl_self D R j B hjD hn'.1] at z
    have z2 := sq_bound (T.dnn j (bi D R j B)) yj
    have p := T.dnn j (bi D R i B)
    have fin := hstep R.length hl' u (d i (bi D R i B)) (d j (bS D R B)) hu0 hu y (by grind)
    simp only [List.length_cons]
    grind

/-- the box 2B: the new base box -/
theorem base_step {d S : ι → (ι → Nat) → K} (T : Thy d S) (D : List ι) (hD : D.Nodup) (hf : D.length ≤ 4) (B : ι → Nat) (u : K)
    (hu0 : 0 ≤ u) (hu : u ≤ 1/100) (hU : ∀ i, i ∈ D → d i (bi D [] i B) ≤ u) :
    ∀ i, i ∈ D → d i (bi D [] i (bS D [] B)) ≤ 1/2 * u := by
  intro i hi
  have hl : (D.erase i).length = D.length - 1 := List.length_erase_of_mem hi
  have hmem : ∀ l, l ∈ D.erase i ↔ l ≠ i ∧ l ∈ D := fun l => hD.mem_erase_iff
  have hni : i ∉ D.erase i := fun h => ((hmem i).mp h).1 rfl
  have y := c2 T D B u hu0 hu hU (D.erase i) (hD.erase i) (by omega) (fun l h => ((hmem l).mp h).2) i hi hni
  have sm := hsmall (D.erase i).length (by omega) u hu0 hu
  have z := T.c i (bi D (D.erase i) i B) (by grind)
  rw [dbl_self D (D.erase i) i B hi hni] at z
  have e : bi D [] i (bS D [] B) = bS D (D.erase i) B := by
    funext l
    simp only [bi, upd, bS, hmem]
    by_cases h : l = i
    · subst h; simp [hi]
    · by_cases h2 : l ∈ D <;> simp [h, h2] ; omega
  rw [e]
  have hb : hc (K := K) (D.erase i).length ≤ 82/10 := by
    have hs' : (D.erase i).length = 0 ∨ (D.erase i).length = 1 ∨ (D.erase i).length = 2 ∨ (D.erase i).length = 3 := by omega
    rcases hs' with h | h | h | h <;> rw [h] <;> simp only [hc] <;> grind
  have hb2 := OrderedRing.mul_le_mul_of_nonneg_right hb hu0
  have y2 : d i (bi D (D.erase i) i B) ≤ 82/10 * u := by grind
  have z2 := sq_bound (T.dnn i (bi D (D.erase i) i B)) y2
  have huu := small_sq hu0 hu
  grind

/-! ### The doubling of all directions of D, one after the other: cost at most 33 u -/
def Hc : Nat → K
  | 0 => 0
  | 1 => 216/100
  | 2 => 65/10
  | 3 => 1523/100
  | _ => 33

theorem path {d S : ι → (ι → Nat) → K} (T : Thy d S) {E : (ι → Nat) → K} {loc : ι → Nat} (L : Loc S E loc)
    (D : List ι) (B : ι → Nat) (hloc : ∀ i, i ∈ D → loc i ≤ B i) (u : K) (hu0 : 0 ≤ u) (hu : u ≤ 1/100)
    (hU : ∀ i, i ∈ D → d i (bi D [] i B) ≤ u) :
    ∀ R : List ι, R.Nodup → R.length ≤ 4 → (∀ l, l ∈ R → l ∈ D) →
      E (bS D R B) - E (bS D [] B) ≤ Hc R.length * u ∧ E (bS D [] B) - E (bS D R B) ≤ Hc R.length * u
  | [], _, _, _ => by simp only [List.length_nil, Hc]; grind
  | i :: R, hn, hl, hsub => by
    have hn' := List.nodup_cons.mp hn
    have hl' : R.length ≤ 3 := by simp only [List.length_cons] at hl; omega
    have hsub' : ∀ l, l ∈ R → l ∈ D := fun l h => hsub l (List.mem_cons_of_mem _ h)
    have hi : i ∈ D := hsub i List.mem_cons_self
    have ih := path T L D B hloc u hu0 hu hU R hn'.2 (by omega) hsub'
    have y := c2 T D B u hu0 hu hU R hn'.2 hl' hsub' i hi hn'.1
    have sm := hsmall R.length hl' u hu0 hu
    have sb := T.b i (bi D R i B) (by grind)
    have ev : bS D R B i = 2 * B i := by simp [bS, hn'.1, hi]
    have up := L.up i (bS D R B) (B i) (4 * B i) ev (by omega) (hloc i hi)
    have lo := L.lo i (bS D R B) (B i) (4 * B i) ev (by omega) (hloc i hi)
    have e : upd (bS D R B) i (4 * B i) = bS D (i :: R) B := by
      funext l
      simp only [upd, bS, List.mem_cons]
      by_cases h : l = i
      · subst h; simp
      · simp [h]
    rw [e] at up lo
    have up' : E (bS D (i :: R) B) - E (bS D R B) ≤ 4 * S i (bi D R i B) := up
    have lo' : E (bS D R B) - E (bS D (i :: R) B) ≤ 4 * S i (bi D R i B) := lo
    simp only [List.length_cons]
    have hs' : R.length = 0 ∨ R.length = 1 ∨ R.length = 2 ∨ R.length = 3 := by omega
    rcases hs' with h | h | h | h <;> rw [h] at y ih ⊢ <;> simp only [hc, Hc] at * <;> constructor <;> grind

def F4 : Nat → K
  | 0 => 1
  | n+1 => 4 * F4 n
theorem F4_pos : ∀ n, (1 : K) ≤ F4 n
  | 0 => by simp only [F4]; grind
  | n+1 => by have := F4_pos n; simp only [F4]; grind

/-! ### Lemma C.6 (b) -/
theorem limit {d S : ι → (ι → Nat) → K} (T : Thy d S) {E : (ι → Nat) → K} {loc : ι → Nat} (L : Loc S E loc) :
    ∀ f : Nat, f ≤ 4 → ∀ n : Nat, ∀ D : List ι, D.Nodup → D.length = f → ∀ (B N : ι → Nat) (u : K), 0 ≤ u → F4 f * u ≤ 4/100 →
      (∀ i, i ∈ D → d i (bi D [] i B) ≤ u) → (∀ i, i ∈ D → loc i ≤ B i) → (∀ i, i ∈ D → 1 ≤ B i) → (∀ i, i ∈ D → 2 * B i ≤ N i) → (∀ l, l ∉ D → N l = B l) →
      (∀ i, i ∈ D → ∃ j, j ∈ D ∧ N j < 2 ^ (n+1) * B j) →
      E N - E (bS D [] B) ≤ 25 * (F4 f - 1) * u ∧ E (bS D [] B) - E N ≤ 25 * (F4 f - 1) * u
  | 0 => by
    intro _ n D hD hl B N u hu0 hu hU hloc hpos h2 hout hfuel
    have hnil : D = [] := List.length_eq_zero_iff.mp hl
    subst hnil
    have e : N = bS [] [] B := by
      funext l
      simp [bS, hout l (by simp)]
    rw [← e]
    simp only [F4]
    grind
  | f+1 => by
    intro hf n
    induction n with
    | zero =>
      intro D hD hl B N u hu0 hu hU hloc hpos h2 hout hfuel
      exfalso
      cases D with
      | nil => simp at hl
      | cons i D =>
        obtain ⟨j, hj, hlt⟩ := hfuel i List.mem_cons_self
        have := h2 j hj
        omega
    | succ n ihn =>
      intro D hD hl B N u hu0 hu hU hloc hpos h2 hout hfuel
      have F1 := F4_pos (K := K) f
      have F2 := OrderedRing.mul_le_mul_of_nonneg_right F1 hu0
      have eF : (F4 (f+1) : K) = 4 * F4 f := rfl
      have hu1 : u ≤ 1/100 := by rw [eF] at hu; grind
      have huu := small_sq hu0 hu1
      by_cases hA : ∀ i, i ∈ D → 4 * B i ≤ N i
      · -- all sides are at least 4 B_i: take 2B as the new base box
        have b1 := base_step T D hD (by omega) B u hu0 hu1 hU
        have v1 : ∀ i, i ∈ D → bS D [] B i = 2 * B i := fun i hi => by simp [bS, hi]
        have v2 : ∀ l, l ∉ D → bS D [] B l = B l := fun l h => by simp [bS, h]
        have ih := ihn D hD hl (bS D [] B) N (1/2 * u) (by grind) (by rw [eF] at hu ⊢; grind) b1
          (fun i hi => by rw [v1 i hi]; have := hloc i hi; omega)
          (fun i hi => by rw [v1 i hi]; have := hpos i hi; omega)
          (fun i hi => by rw [v1 i hi]; have := hA i hi; omega)
          (fun l h => by rw [v2 l h]; exact hout l h)
          (fun i hi => by
            obtain ⟨j, hj, hlt⟩ := hfuel i hi
            refine ⟨j, hj, ?_⟩
            rw [v1 j hj]
            have e : 2 ^ (n+1+1) * B j = 2 ^ (n+1) * (2 * B j) := by rw [Nat.pow_succ 2 (n+1), Nat.mul_assoc]
            omega)
        have p := path T L D B hloc u hu0 hu1 hU D hD (by omega) (fun l h => h)
        have e : bS D [] (bS D [] B) = bS D D B := by
          funext l
          by_cases h : l ∈ D
          · simp [bS, h]; omega
          · simp [bS, h]
        rw [e] at ih
        have hb : Hc (K := K) D.length ≤ 33 := by
          have hs' : D.length = 0 ∨ D.length = 1 ∨ D.length = 2 ∨ D.length = 3 ∨ D.length = 4 := by omega
          rcases hs' with h | h | h | h | h <;> rw [h] <;> simp only [Hc] <;> grind
        have hb2 := OrderedRing.mul_le_mul_of_nonneg_right hb hu0
        rw [eF] at ih ⊢
        constructor <;> grind
      · -- a side with 2 B_j <= N_j < 4 B_j: fix it
        have hex : ∃ j, j ∈ D ∧ N j < 4 * B j := by
          apply Classical.byContradiction
          intro h
          apply hA
          intro i hi
          apply Classical.byContradiction
          intro h3
          exact h ⟨i, hi, by omega⟩
        obtain ⟨j, hj, hlt⟩ := hex
        have h2j := h2 j hj
        have hmem : ∀ l, l ∈ D.erase j ↔ l ≠ j ∧ l ∈ D := fun l => hD.mem_erase_iff
        have hlen : (D.erase j).length = f := by rw [List.length_erase_of_mem hj]; omega
        -- the step from 2B to the box N* with the side N_j
        have evj : bS D [] B j = 2 * B j := by simp [bS, hj]
        have up := L.up j (bS D [] B) (B j) (N j) evj (by omega) (hloc j hj)
        have lo := L.lo j (bS D [] B) (B j) (N j) evj (by omega) (hloc j hj)
        have sj := T.b j (bi D [] j B) (by have := hU j hj; grind)
        have uj := hU j hj
        have up' : E (upd (bS D [] B) j (N j)) - E (bS D [] B) ≤ 4 * S j (bi D [] j B) := up
        have lo' : E (bS D [] B) - E (upd (bS D [] B) j (N j)) ≤ 4 * S j (bi D [] j B) := lo
        -- the new base box
        have e1 : bS (D.erase j) [] (upd B j (N j)) = upd (bS D [] B) j (N j) := by
          funext l
          simp only [bS, upd, hmem]
          by_cases h : l = j
          · subst h; simp
          · simp [h]
        have key : ∀ i, i ∈ D.erase j → d i (bi (D.erase j) [] i (upd B j (N j))) ≤ 4 * u := by
          intro i hi
          have hi' := (hmem i).mp hi
          have hij := hi'.1
          have hji : ¬ j = i := fun h => hij h.symm
          have e2 : bi (D.erase j) [] i (upd B j (N j)) = upd (bi D [] i B) j (N j) := by
            funext l
            simp only [bi, bS, upd, hmem]
            by_cases h : l = j
            · subst h; simp [hji]
            · by_cases h3 : l = i
              · subst h3; simp [h]
              · simp [h, h3]
          have evi : bi D [] i B j = 2 * B j := by simp [bi, bS, upd, hj, hji]
          rw [e2]
          have c := T.cc i j (bi D [] i B) (N j) hij (by omega) (by omega)
          rw [dbl_self D [] i B hi'.2 (by simp)] at c
          -- d_j at the box M = bi D [] i B
          have x := T.x i j (bi D [] i B) hij
          rw [dbl_self D [] i B hi'.2 (by simp)] at x
          have p := T.dnn i (upd (bi D [] i B) j (2 * bi D [] i B j))
          have q := T.c j (bi D [] j B) (by grind)
          rw [dbl_self D [] j B hj (by simp)] at q
          have q2 := sq_mono (T.dnn j (bi D [] j B)) uj
          have ui := hU i hi'.2
          have s1 := T.b j (bi D [] i B) (by grind)
          have s2 := T.b j (bS D [] B) (by grind)
          grind
        have fuel : ∃ m, ∀ i, i ∈ D.erase j → ∃ l, l ∈ D.erase j ∧ N l < 2 ^ (m+1) * upd B j (N j) l := by
          cases hc : D.erase j with
          | nil => exact ⟨0, fun i hi => by simp at hi⟩
          | cons a A =>
            have ha : a ∈ D.erase j := by rw [hc]; exact List.mem_cons_self
            have ha' := (hmem a).mp ha
            refine ⟨N a, fun i _ => ⟨a, List.mem_cons_self, ?_⟩⟩
            have e : upd B j (N j) a = B a := by simp [upd, ha'.1]
            rw [e]
            have q1 : N a < 2 ^ N a := Nat.lt_two_pow_self
            have q2 := hpos a ha'.2
            have q3 : 2 ^ (N a + 1) * 1 ≤ 2 ^ (N a + 1) * B a := Nat.mul_le_mul_left _ q2
            have q4 : 2 ^ (N a + 1) = 2 ^ N a * 2 := Nat.pow_succ 2 (N a)
            omega
        obtain ⟨m, hm⟩ := fuel
        have ih := limit T L f (by omega) m (D.erase j) (hD.erase j) hlen (upd B j (N j)) N (4 * u) (by grind)
          (by rw [eF] at hu; grind) key
          (fun i hi => by have h := (hmem i).mp hi; simp only [upd, h.1, ite_false]; exact hloc i h.2)
          (fun i hi => by have h := (hmem i).mp hi; simp only [upd, h.1, ite_false]; exact hpos i h.2)
          (fun i hi => by have h := (hmem i).mp hi; simp only [upd, h.1, ite_false]; exact h2 i h.2)
          (fun l h => by
            by_cases h3 : l = j
            · subst h3; simp [upd]
            · have h4 : l ∉ D := fun h5 => h ((hmem l).mpr ⟨h3, h5⟩)
              simp [upd, h3]; exact hout l h4)
          hm
        rw [e1] at ih
        rw [eF]
        constructor <;> grind

#print axioms limit
