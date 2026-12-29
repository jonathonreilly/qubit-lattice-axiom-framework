import OffsetRead
import ChargeGap

/-!
A linear test on the two bare expectations. Matching is at each
fixed pair of offsets and uses a common square for those two terms.
-/
noncomputable section
open Filter Topology MeasureTheory Real FaceRay FaceEdge
namespace Offset

variable {α ι : Type*} [MeasurableSpace α] {p : Data α}
  {d δ : ℝ} {l : Filter ι} {f g : ℕ → ι → ℝ}

def Matched (p : Data α) (d : ℝ) (l : Filter ι) (f g : ℕ → ι → ℝ) :=
  ∃ w : ℕ → ι → ℝ, ∀ n : ℕ, 2 < n →
    Tendsto (fun i => w n i ^ 2 * f n i) l (𝓝 (corr p d 1 n)) ∧
    Tendsto (fun i => w n i ^ 2 * g n i) l (𝓝 (corr p d 2 n))

def Test (δ : ℝ) (l : Filter ι) (f g : ℕ → ι → ℝ) :=
  ∃ᶠ n in atTop, ∃ᶠ i in l, δ * (-f n i) ≤ n * (g n i - f n i)

theorem linear (matchPair : Matched p d l f g) {n : ℕ} (hn : 2 < n) (a b : ℝ) :
    ∃ w : ι → ℝ, Tendsto (fun i => w i ^ 2 * (a*(g n i - f n i) + b*f n i)) l
      (𝓝 (a*(corr p d 2 n - corr p d 1 n) + b*corr p d 1 n)) := by
  obtain ⟨w,hw⟩ := matchPair
  obtain ⟨x,y⟩ := hw n hn
  refine ⟨w n, (((y.sub x).const_mul a).add (x.const_mul b)).congr' ?_⟩
  filter_upwards with i
  ring

theorem threshold (h : Live p) (hd : 0 < d) (matchPair : Matched p d l f g)
    {m : ℝ} (lim : Tendsto (mean p) atTop (𝓝 m)) (δ : ℝ) :
    (Test δ l f g → δ ≤ 15/2*d*m) ∧
    (δ < 15/2*d*m → ∀ᶠ n in atTop, ∀ᶠ i in l, δ * (-f n i) < n * (g n i - f n i)) := by
  obtain ⟨neg,conv⟩ := offset_limit p h hd lim
  have nat := tendsto_natCast_atTop_atTop (R := ℝ)
  have ev := (eventually_gt_atTop (2:ℕ)).and (nat.eventually neg)
  constructor
  · intro hit
    by_contra! lt
    obtain ⟨n,freq,⟨hn,sign⟩,a⟩ :=
      (hit.and_eventually (ev.and ((conv.comp nat).eventually (gt_mem_nhds lt)))).exists
    have b := (div_lt_iff₀ (neg_pos.mpr sign)).mp a
    obtain ⟨w,z⟩ := linear matchPair hn n δ
    apply freq
    filter_upwards [z.eventually (gt_mem_nhds (show _ < (0:ℝ) by linarith only [b]))] with i hi
    intro pass
    exact (not_lt.mpr (mul_nonneg (sq_nonneg _) (by linarith only [pass]))) hi
  · intro lt
    filter_upwards [ev,(conv.comp nat).eventually (lt_mem_nhds lt)] with n he a
    have b := (lt_div_iff₀ (neg_pos.mpr he.2)).mp a
    obtain ⟨w,z⟩ := linear matchPair he.1 n δ
    filter_upwards [z.eventually (lt_mem_nhds (show (0:ℝ) < _ by linarith only [b]))] with i hi
    linarith only [pos_of_mul_pos_right hi (sq_nonneg _)]

theorem bound (h : Live p) (hd : 0 < d) (matchPair : Matched p d l f g)
    (hit : Test δ l f g) : Edge p (2*δ/(15*d)) := by
  obtain ⟨m,_,b,lim⟩ := endpoint p h
  have u := (threshold h hd matchPair lim δ).1 hit
  have e : Edge p m := b.1
  filter_upwards [e] with z hz
  exact le_trans ((div_le_iff₀ (by positivity)).mpr (by linarith only [u])) hz

theorem criterion [l.NeBot] (h : Live p) (hd : 0 < d) (matchPair : Matched p d l f g) :
    (∃ δ, 0 < δ ∧ Test δ l f g) ↔ ∃ c, 0 < c ∧ Edge p c := by
  constructor
  · rintro ⟨δ,ht,pass⟩
    exact ⟨_,by positivity,bound h hd matchPair pass⟩
  · rintro ⟨c,hc,edge⟩
    obtain ⟨m,_,b,lim⟩ := endpoint p h
    have pos : 0 < m := hc.trans_le (b.2 edge)
    have good := (threshold h hd matchPair lim (d*m)).2 (by nlinarith)
    exact ⟨_,by positivity,(good.mono fun n hn =>
      (hn.mono fun i hi => hi.le).frequently).frequently⟩

open LocalCharge in
theorem gap (h : Live p) (hd : 0 < d) (matchPair : Matched p d l f g)
    (hp : 0 < δ) (hit : Test δ l f g) {energy : Set ℝ}
    (charge : LocalLaw p energy) (excited : ∃ e ∈ energy, 0 < e) :
    (∃ e ∈ energy, 0 < e) ∧ 0 < b*δ/(60*π*d) ∧
      ∀ e ∈ energy, 0 < e → b*δ/(60*π*d) ≤ e := by
  have := bp
  have u : 0 < b*δ/(60*π*d) := by positivity
  refine ⟨excited,u,?_⟩
  intro e he ep
  by_contra! low
  have j : 0 < 2*δ/(15*d) := by positivity
  have v : 0 < 2*π/(2*δ/(15*d)) := by positivity
  have t : (2*π/(2*δ/(15*d))) * (b*δ/(60*π*d)) = b/4 := by field_simp; ring
  exact exclude_soft (bound h hd matchPair hit) v (div_mul_cancel₀ (2*π) j.ne').ge
    t.le (charge _ _ v u e he ep low)

#print axioms linear
#print axioms threshold
#print axioms bound
#print axioms criterion
#print axioms gap
end Offset
