import WilsonMarks

/-!
Finite oscillation comparison. One update need only lower the weighted
sum of coordinate oscillations. No convergence or stationary coupling
of an infinite dynamics is used.
-/
noncomputable section
open YangMills.Wilson Finset
namespace ObliqueWilson.Local
variable {N : ℕ} {G : GaugeModel}

def agreeOff (i : Site N) (U V : Field G N) := ∀ j, j ≠ i → U j = V j

structure Osc (f : Field G N → ℝ) (c : Site N → ℝ) : Prop where
  pos : ∀ i, 0 ≤ c i
  change : ∀ i U V, agreeOff i U V → |f U - f V| ≤ c i

def put (i : Site N) (U V : Field G N) : Field G N := fun j => if j = i then V j else U j

theorem put_off (i : Site N) (U V : Field G N) : agreeOff i U (put i U V) :=
  fun _ h => (if_neg h).symm

variable [NeZero N]

theorem Osc.total {f : Field G N → ℝ} {c : Site N → ℝ} (h : Osc f c)
    (U V : Field G N) : |f U - f V| ≤ ∑ i, c i := by
  suffices ∀ s : Finset (Site N), ∀ W, (∀ i ∉ s, W i = V i) → |f W - f V| ≤ ∑ i ∈ s, c i by
    exact this univ U (by simp)
  intro s
  induction s using Finset.induction_on with
  | empty =>
    intro W e
    have a : W = V := funext fun i => e i (notMem_empty _)
    simp [a]
  | @insert i s hi ih =>
    intro W e
    rw [sum_insert hi]
    refine (abs_sub_le _ (f (put i W V)) _).trans
      (add_le_add (h.change _ _ _ (put_off _ _ _)) (ih _ ?_))
    intro j hj
    by_cases a : j = i
    · simp [put,a]
    · rw [put,if_neg a]
      exact e j (by simp [a,hj])

def cost (w c : Site N → ℝ) := ∑ i, w i * c i

/-- Near the infimum, all interior oscillations have to be small.
On the exterior w already dominates one. -/
theorem comparison (A : (Field G N → ℝ) → Prop) (w : Site N → ℝ) (wp : ∀ i, 0 < w i)
    (v : ℝ) (coarse : ∀ f c, A f → Osc f c → v ≤ ∑ i, c i)
    (drop : ∀ f c, A f → Osc f c → ∀ i, w i < 1 →
      ∃ g b, A g ∧ Osc g b ∧ cost w b ≤ cost w c - w i * c i / 2)
    {f : Field G N → ℝ} {c : Site N → ℝ} (a : A f) (o : Osc f c) : v ≤ cost w c := by
  let S := {x : ℝ | ∃ g b, A g ∧ Osc g b ∧ cost w b = x}
  have h : cost w c ∈ S := ⟨f,c,a,o,rfl⟩
  have low : BddBelow S := by
    refine ⟨0,?_⟩
    rintro _ ⟨g,b,_,hb,rfl⟩
    exact sum_nonneg fun i _ => mul_nonneg (wp i).le (hb.pos i)
  suffices v ≤ sInf S from this.trans (csInf_le low h)
  by_contra! bad
  let L := ∑ i, 2 / w i
  have l : 0 ≤ L := sum_nonneg fun i _ => div_nonneg (by norm_num) (wp i).le
  let ε := (v - sInf S)/(1+L)
  have ep : 0 < ε := div_pos (by linarith) (by positivity)
  obtain ⟨_,⟨g,b,ag,og,rfl⟩,close⟩ := exists_lt_of_csInf_lt (Set.nonempty_of_mem h)
    (show sInf S < sInf S + ε by linarith)
  have estimate (i : Site N) : b i ≤ w i * b i + (2 / w i) * ε := by
    have p := wp i
    rcases lt_or_ge (w i) 1 with u|u
    · obtain ⟨g',b',a',o',e⟩ := drop g b ag og i u
      have s := csInf_le low (show cost w b' ∈ S from ⟨g',b',a',o',rfl⟩)
      refine le_trans ?_ (le_add_of_nonneg_left (mul_nonneg p.le (og.pos i)))
      rw [div_mul_eq_mul_div,le_div_iff₀ p]
      linarith only [s,e,close]
    · exact (le_mul_of_one_le_left (og.pos i) u).trans
        (le_add_of_nonneg_right (by positivity))
  have tot := (coarse g b ag og).trans (sum_le_sum fun i _ => estimate i)
  rw [sum_add_distrib,← sum_mul] at tot
  change v ≤ cost w b + L*ε at tot
  have r : ε*(1+L) = v-sInf S := div_mul_cancel₀ _ (by positivity)
  linarith only [tot,close,r]

/-- One site is erased and at most 25 sites incur a small new
oscillation, including the site being updated. -/
def raised (s : Finset (Site N)) (i : Site N) (c : Site N → ℝ) (j : Site N) :=
  (if i = j then 0 else c j) + if j ∈ s then c i / 200 else 0

theorem reduction {w c : Site N → ℝ} (wp : ∀ i, 0 < w i) (cp : ∀ i, 0 ≤ c i)
    {s : Finset (Site N)} (size : s.card ≤ 25) (i : Site N)
    (close : ∀ j ∈ s, w j ≤ 4*w i) :
    cost w (raised s i c) ≤ cost w c - w i * c i / 2 := by
  have e (j : Site N) : w j * raised s i c j =
      w j * c j - (if j = i then w i * c i else 0) +
      (if j ∈ s then w j * (c i / 200) else 0) := by
    by_cases h : i = j
    · subst j
      simp [raised,mul_ite]
    · simp [raised,h,Ne.symm h,mul_add,mul_ite]
  unfold cost
  simp_rw [e]
  rw [sum_add_distrib,sum_sub_distrib,sum_ite_eq' _ i,if_pos (mem_univ i),← sum_filter]
  have h := sum_le_sum (s := s) fun j hj =>
    mul_le_mul_of_nonneg_right (close j hj) (div_nonneg (cp i) (by norm_num : (0:ℝ) ≤ 200))
  rw [sum_const,nsmul_eq_mul] at h
  have a : (s.card:ℝ) ≤ 25 := by exact_mod_cast size
  have b := mul_le_mul_of_nonneg_right a
    (show 0 ≤ 4*w i*(c i/200) from mul_nonneg
      (mul_nonneg (by norm_num) (wp i).le) (div_nonneg (cp i) (by norm_num)))
  rw [show univ.filter (fun j => j ∈ s) = s by ext; simp]
  linarith only [h,b]

#print axioms Osc.total
#print axioms comparison
#print axioms reduction
end ObliqueWilson.Local
