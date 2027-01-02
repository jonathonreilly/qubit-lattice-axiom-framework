/-
H4 test, core Lean only (no Mathlib). A model of the ORDER OF CHOICES in the November release.
Every structure has the name of its original; the analysis is left abstract.

Originals (below _releases/OpenAI-YM-20261104/lean/):
  Sheet, Rolls, Protection, Delays, Bar, Wait, Paid      YM/Price/Intent.lean 26-162
  DelayLe                                                YM/Push/PRICE_COMPILER/Post.lean 34-38
  Levels (clock, hatBeta, sameFactor)                    YM/RG/History.lean 55-128
  Directed                                               YM/PCalc/Band.lean 26-36
  Metals, Alloy                                          YM/Org/Input.lean 30-44
  Factor                                                 .../Roost/Foundry.lean 26-49
  Prediction                                             YM/Integration/WilsonLimitConstruction/FundedCompanySelection.lean 23-24
  Prepared, AllPrices                                    YM/Integration/WilsonFundedWindowMenu.lean 27-48, 66
  Together, joint                                        YM/Integration/WilsonWindowJointPurchase.lean 17-39
  PaidFare (there: Paid), farePrepaid (there: prepaid)   YM/Integration/WilsonConditionalTaylorThreshold.lean 19-61
  Terms, prepaid                                         YM/Integration/WilsonReportingAbsoluteInletForecastMarket.lean 23-48
  Inventory, prepaid                                     YM/Integration/WilsonConditionalTaylorPurchase.lean 24-53
  Estate, vacuumInvoice                                  YM/MSbar/Ballet/Bequest.lean 24-30, .../Round2/VacuumInvoice.lean 24-27
-/
set_option autoImplicit false
set_option warn.classDefReducibility false
namespace H4

/-- what is used of the real numbers -/
class Num (R : Type) extends LE R where
  refl : ∀ a : R, a ≤ a
  trans : ∀ {a b c : R}, a ≤ b → b ≤ c → a ≤ c
  sup : R → R → R
  left : ∀ a b : R, a ≤ sup a b
  right : ∀ a b : R, b ≤ sup a b
  add : R → R → R
  ofNat : Nat → R
  Pos : R → Prop
  exp : R → R
  log : R → R
  exp_pos : ∀ x : R, Pos (exp x)
  log_exp : ∀ x : R, log (exp x) = x
  log_mono : ∀ {x y : R}, Pos x → x ≤ y → log x ≤ log y

/-- the abstract data types -/
class World where
  R : Type
  num : Num R
  Stage : Type
  Kernel : Type
  Price : Type
  Chart : Type
  Color : Type
  Voice : Type
  Record : Type
  Menu : Type
  Late : Type
  chart : Chart
  raging : Kernel → (Nat → Stage) → Price → Price
  /-- Targets, Expenses, Programs, wages, baton: chosen before the block lengths -/
  Early : (Nat → Stage) → Price → Type
  /-- wages, durations, register, postage, scouts: chosen after the block lengths -/
  Register : {prof : Nat → Stage} → {price : Price} → Early prof price → (Nat → Nat) → Type
  rate : Stage → Nat → R
  cover : R → Nat

open World
attribute [instance, instance_reducible] World.num

section General
variable [World]

structure Sheet where
  kernel : Kernel
  profile : Nat → Stage
  first : Nat
  floorL : Nat → Nat

def raise (s : Sheet) (l : Nat → Nat) : Sheet := { s with floorL := fun i => max (s.floorL i) (l i) }

structure Rolls (p : Sheet) where
  L : Nat → Nat
  need : ∀ j, p.floorL j ≤ L j

structure Protection {p : Sheet} (w : Rolls p) where
  theta : Nat → R

structure PostCost {p : Sheet} (w : Rolls p) where
  cost : Nat → R

structure Delays {p : Sheet} {w : Rolls p} (T : Protection w) where
  betaEntry : Nat → R
  scaleEntry : Nat → R → R
  shells : Nat → Nat
  growth : Nat → Nat

structure DelayLe {p : Sheet} {w : Rolls p} {T : Protection w} (V W : Delays T) : Prop where
  beta : ∀ j, V.betaEntry j ≤ W.betaEntry j
  scale : ∀ j x, V.scaleEntry j x ≤ W.scaleEntry j x
  shells : ∀ j, V.shells j ≤ W.shells j
  growth : ∀ j, V.growth j ≤ W.growth j

theorem DelayLe.refl {p : Sheet} {w : Rolls p} {T : Protection w} (V : Delays T) : DelayLe V V :=
  ⟨fun _ => Num.refl _, fun _ _ => Num.refl _, fun _ => Nat.le_refl _, fun _ => Nat.le_refl _⟩

theorem DelayLe.trans {p : Sheet} {w : Rolls p} {T : Protection w} {U V W : Delays T}
    (h : DelayLe U V) (k : DelayLe V W) : DelayLe U W :=
  ⟨fun j => Num.trans (h.beta j) (k.beta j), fun j x => Num.trans (h.scale j x) (k.scale j x),
   fun j => Nat.le_trans (h.shells j) (k.shells j), fun j => Nat.le_trans (h.growth j) (k.growth j)⟩

/-- the starting coupling: after the delays -/
structure Bar {p : Sheet} {w : Rolls p} {T : Protection w} (V : Delays T) where
  value : R
  ready : V.betaEntry p.first ≤ value

/-- plateau requests and the smallest period: after the starting coupling -/
structure Wait {p : Sheet} {w : Rolls p} {T : Protection w} {V : Delays T} (Y : Bar V) where
  readyHere : Nat → R
  window : Nat → R → Nat
  minLength : Nat

/-- calendar J, reference couplings hatBeta, sides and periods: after the waits -/
structure Levels where
  kernel : Kernel
  bar : R
  J : Nat → Nat
  stage : Nat → Stage
  factor : Nat → Nat
  theta : Nat → R
  scale : Nat → R
  hatBeta : Nat → R
  block : Nat → Nat
  side : Nat → Nat → Nat
  period : Nat → Nat
  sameFactor : ∀ m, factor (J (m+1)) = block m
  mono : ∀ m, J m ≤ J (m+1)
  deep : ∀ n, ∃ k, ∀ m, k ≤ m → n ≤ J m

def Levels.params (a : Levels) (m : Nat) : Stage := a.stage (a.J m)

structure Paid {p : Sheet} {w : Rolls p} {T : Protection w} {V : Delays T} {Y : Bar V}
    (B : Wait Y) (a : Levels) : Prop where
  kernel : a.kernel = p.kernel
  bar : a.bar = Y.value
  stage : a.stage = p.profile
  firstZero : a.J 0 = p.first
  firstOne : a.J 1 = p.first
  lengths : a.factor = w.L
  theta : a.theta = T.theta
  pays : ∀ m, V.betaEntry (a.J (m+1)) ≤ a.hatBeta m
  paysHigher : ∀ m, p.first < a.J (m+1) → V.scaleEntry (a.J (m+1)) Y.value ≤ a.scale m
  periods : ∀ i, B.minLength ≤ a.period i
  volume : ∀ m i, V.shells (a.J (m+1)) *
    (1 + cover (a.hatBeta m) + cover (a.hatBeta (m+1))) ^ V.growth (a.J (m+1)) ≤ a.side m i

structure Directed {p : Sheet} {w : Rolls p} {T : Protection w} {V : Delays T} {Y : Bar V}
    (I : Wait Y) (O : Chart) (K : Price) (P : PostCost w) where
  a : Levels
  valid : Paid I a

structure Metals where
  p : Sheet
  K : Price
  O : Chart

structure Alloy (M : Metals) (D : Rolls M.p) where
  post : PostCost D
  theta : Protection D
  delay : Delays theta
  bar : Bar delay
  asks : Wait bar
  B : Directed asks M.O M.K post

structure Factor {M : Metals} {D : Rolls M.p} (A : Alloy M D) where
  early : Early M.p.profile M.K
  shape : Register early D.L
  record : Record
  menu : Menu
  late : Late

/-- the extra condition: a predicate on the finished factor -/
abbrev Prediction : Type := {M : Metals} → {D : Rolls M.p} → {A : Alloy M D} → Factor A → Prop

/-- the order of the quantifiers of WilsonFundedWindowMenu.Prepared -/
def Prepared (goal : Prediction) (s : Sheet) (price : Price) : Prop :=
  ∀ e : Early s.profile price,
    ∃ u : Nat → Nat, ∀ l : Nat → Nat, (∀ i, u i ≤ l i) →
      ∀ (D : Rolls (raise s l)) (z : Register e D.L) (T : Protection D) (rec : Record)
        (P : PostCost D) (menu : Menu) (V : Delays T),
        ∃ W : Delays T, DelayLe V W ∧ ∀ W' : Delays T, DelayLe W W' →
          ∀ (K : Bar W') (I : Wait K) (B0 : Directed I chart price P) (late : Late),
            goal (M := ⟨raise s l, price, chart⟩) (D := D) (A := ⟨P, T, W', K, I, B0⟩)
              ⟨e, z, rec, menu, late⟩

def AllPrices (p : Prediction) : Prop :=
  ∀ (s : Sheet) (T : Price), Prepared (@p) s (raging s.kernel s.profile T)

/-- A run. The bare couplings are tuned after the factor `kit`, so no Prediction can mention them. -/
structure Run where
  metals : Metals
  rolls : Rolls metals.p
  alloy : Alloy metals rolls
  kit : Factor alloy
  tuned : Nat → Nat → R

/-! ### Two conditions can be paid together -/

def Together (p q : Prediction) : Prediction := fun {_} {_} {_} F => p F ∧ q F

theorem joint {p q : Prediction} (hp : AllPrices (@p)) (hq : AllPrices (@q)) :
    AllPrices (Together (@p) (@q)) := by
  intro s T e
  obtain ⟨u₁, H₁⟩ := hp s T e
  obtain ⟨u₂, H₂⟩ := hq s T e
  refine ⟨fun i => max (u₁ i) (u₂ i), ?_⟩
  intro l hl D z θ rec P menu V
  obtain ⟨V₁, h₁, G₁⟩ := H₁ l (fun i => Nat.le_trans (Nat.le_max_left _ _) (hl i)) D z θ rec P menu V
  obtain ⟨V₂, h₂, G₂⟩ := H₂ l (fun i => Nat.le_trans (Nat.le_max_right _ _) (hl i)) D z θ rec P menu V₁
  exact ⟨V₂, h₁.trans h₂, fun W hW K I B0 late =>
    ⟨G₁ W (h₂.trans hW) K I B0 late, G₂ W hW K I B0 late⟩⟩

/-! ### The selection theorem, PROVED from a construction with the same alternation of choices
(in the release: WilsonFundedWindowMenu.company and what is built on it) -/

def Native : Prop :=
  ∃ (s : Sheet) (T : Price) (e : Early s.profile (raging s.kernel s.profile T)) (n : Nat → Nat),
    ∀ l : Nat → Nat, (∀ i, n i ≤ l i) →
      ∃ (D : Rolls (raise s l)) (_z : Register e D.L) (θ : Protection D) (_rec : Record)
        (P : PostCost D) (_menu : Menu) (_V0 : Delays θ),
        ∀ V : Delays θ, ∃ W : Delays θ, DelayLe V W ∧ ∀ W' : Delays θ, DelayLe W W' →
          ∃ (K : Bar W') (I : Wait K) (_B : Directed I chart (raging s.kernel s.profile T) P)
            (_late : Late), True

theorem selector (native : Native) (tune : Nat → Nat → R) (p : Prediction) (pay : AllPrices (@p)) :
    ∃ Q : Run, p Q.kit := by
  obtain ⟨s, T, e, n, H⟩ := native
  obtain ⟨u, buy⟩ := pay s T e
  obtain ⟨D, z, θ, rec, P, menu, V0, H⟩ := H (fun i => max (n i) (u i)) (fun i => Nat.le_max_left _ _)
  obtain ⟨W, _, buy⟩ := buy _ (fun i => Nat.le_max_right _ _) D z θ rec P menu V0
  obtain ⟨W', hW, H⟩ := H W
  obtain ⟨K, I, B0, late, _⟩ := H W' (DelayLe.refl _)
  exact ⟨⟨⟨raise s _, raging s.kernel s.profile T, chart⟩, D, ⟨P, θ, W', K, I, B0⟩,
    ⟨e, z, rec, menu, late⟩, tune⟩, buy W' hW K I B0 late⟩

/-! ### Lemma 410: the same proof, stopped before the calendar is picked
(release: between the two `obtain` clauses of WilsonThermometerWeakMatrixClock.lean L178; old draft, never
compiled: record/ym4d-lean-replay-astra63/draft-proposed.patch L583-765 and L818-906) -/

/-- the construction with the starting coupling and the calendar left open -/
def NativeOpen : Prop :=
  ∃ (s : Sheet) (T : Price) (e : Early s.profile (raging s.kernel s.profile T)) (n : Nat → Nat),
    ∀ l : Nat → Nat, (∀ i, n i ≤ l i) →
      ∃ (D : Rolls (raise s l)) (_z : Register e D.L) (θ : Protection D) (_rec : Record)
        (_P : PostCost D) (_menu : Menu) (_V0 : Delays θ),
        ∀ V : Delays θ, ∃ W : Delays θ, DelayLe V W ∧ ∀ W' : Delays θ, DelayLe W W' →
          ∀ K : Bar W', ∃ I : Wait K, ∀ a : Levels, Paid I a → Nonempty Late

/-- One set of common data, then EVERY starting coupling above its floor, and for it EVERY admissible
calendar, gives a run with the prepaid condition. The slot itself is unchanged. -/
theorem all_calendars (native : NativeOpen) (tune : Nat → Nat → R) (p : Prediction)
    (pay : AllPrices (@p)) :
    ∃ (M : Metals) (D : Rolls M.p) (θ : Protection D) (P : PostCost D) (V : Delays θ),
      ∀ K : Bar V, ∃ I : Wait K, ∀ (a : Levels) (ha : Paid I a),
        ∃ F : Factor (⟨P, θ, V, K, I, ⟨a, ha⟩⟩ : Alloy M D),
          p F ∧ ∃ Q : Run, Q.metals = M ∧ Q.alloy.B.a = a ∧ p Q.kit := by
  obtain ⟨s, T, e, n, H⟩ := native
  obtain ⟨u, buy⟩ := pay s T e
  obtain ⟨D, z, θ, rec, P, menu, V0, H⟩ := H (fun i => max (n i) (u i)) (fun i => Nat.le_max_left _ _)
  obtain ⟨W, _, buy⟩ := buy _ (fun i => Nat.le_max_right _ _) D z θ rec P menu V0
  obtain ⟨W', hW, H⟩ := H W
  refine ⟨⟨raise s _, raging s.kernel s.profile T, chart⟩, D, θ, P, W', ?_⟩
  intro K
  obtain ⟨I, H⟩ := H W' (DelayLe.refl _) K
  refine ⟨I, ?_⟩
  intro a ha
  obtain ⟨late⟩ := H a ha
  have paid := buy W' hW K I ⟨a, ha⟩ late
  exact ⟨⟨e, z, rec, menu, late⟩, paid, ⟨_, D, _, ⟨e, z, rec, menu, late⟩, tune⟩, rfl, rfl, paid⟩

/-! ### What the slot accepts, in two general theorems -/

/-- (a) Lower bounds on the reference coupling. The bill may use the price, the whole sheet, ALL block
lengths, protection, post costs, register, records and menu. It may not use the starting coupling, the
waits, the calendar, the periods or the later data. -/
theorem entrance_bill_paid
    (bill : (M : Metals) → (D : Rolls M.p) → Protection D → PostCost D → (e : Early M.p.profile M.K) →
      Register e D.L → Record → Menu → Nat → R) :
    AllPrices (fun {M} {D} {A} F => ∀ m, bill M D A.theta A.post F.early F.shape F.record F.menu
      (A.B.a.J (m+1)) ≤ A.B.a.hatBeta m) := by
  intro s T e
  refine ⟨fun _ => 0, ?_⟩
  intro l _ D z θ rec P menu V
  let t : Nat → R := bill ⟨raise s l, raging s.kernel s.profile T, chart⟩ D θ P e z rec menu
  refine ⟨{ V with betaEntry := fun j => Num.sup (V.betaEntry j) (t j) },
    ⟨fun _ => Num.left _ _, fun _ _ => Num.refl _, fun _ => Nat.le_refl _, fun _ => Nat.le_refl _⟩, ?_⟩
  intro W' h K I B0 late m
  exact Num.trans (Num.right _ _) (Num.trans (h.beta _) (B0.valid.pays m))

/-- (b) Lower bounds on the block lengths. The need may use the price, kernel, profile and the data
chosen before the lengths; it may not use the lengths. -/
theorem length_need_paid
    (need : (prof : Nat → Stage) → Kernel → (K : Price) → Early prof K → Nat → Nat) :
    AllPrices (fun {M} {D} {_} F => ∀ j, need M.p.profile M.p.kernel M.K F.early j ≤ D.L j) := by
  intro s T e
  refine ⟨need s.profile s.kernel (raging s.kernel s.profile T) e, ?_⟩
  intro l hl D z θ rec P menu V
  exact ⟨V, DelayLe.refl _, fun W' _ K I B0 late j =>
    Nat.le_trans (hl j) (Nat.le_trans (Nat.le_max_right _ _) (D.need j))⟩

/-! ### Third condition: the slow schedule of Lemma 323 -/

/-- hand check section 7.2: J(m+1) + DoorRate(params(m+1), block m) ≤ log log log hatBeta m -/
def Slow : Prediction := fun {_} {_} {A} _ => ∀ m,
  Num.add (Num.ofNat (A.B.a.J (m+1))) (rate (A.B.a.params (m+1)) (A.B.a.block m)) ≤
    Num.log (Num.log (Num.log (A.B.a.hatBeta m)))

theorem three_logs {c b : R} (h : Num.exp (Num.exp (Num.exp c)) ≤ b) :
    c ≤ Num.log (Num.log (Num.log b)) := by
  have h₁ := Num.log_mono (Num.exp_pos _) h
  rw [Num.log_exp] at h₁
  have h₂ := Num.log_mono (Num.exp_pos _) h₁
  rw [Num.log_exp] at h₂
  have h₃ := Num.log_mono (Num.exp_pos _) h₂
  rwa [Num.log_exp] at h₃

/-- the direct proof of the hand check, in the model -/
theorem slowPaid : AllPrices (@Slow _) := by
  intro s T e
  refine ⟨fun _ => 0, ?_⟩
  intro l _ D z θ rec P menu V
  let t : Nat → R := fun j => Num.exp (Num.exp (Num.exp
    (Num.add (Num.ofNat j) (rate (s.profile j) (D.L j)))))
  refine ⟨{ V with betaEntry := fun j => Num.sup (V.betaEntry j) (t j) },
    ⟨fun _ => Num.left _ _, fun _ _ => Num.refl _, fun _ => Nat.le_refl _, fun _ => Nat.le_refl _⟩, ?_⟩
  intro W' h K I B0 late m
  have pay : t (B0.a.J (m+1)) ≤ B0.a.hatBeta m :=
    Num.trans (Num.right _ _) (Num.trans (h.beta _) (B0.valid.pays m))
  have hs : B0.a.params (m+1) = s.profile (B0.a.J (m+1)) := by
    show B0.a.stage _ = _
    rw [B0.valid.stage]; rfl
  have hl : B0.a.block m = D.L (B0.a.J (m+1)) := by
    rw [← B0.a.sameFactor, B0.valid.lengths]
  show Num.add (Num.ofNat (B0.a.J (m+1))) (rate (B0.a.params (m+1)) (B0.a.block m)) ≤ _
  rw [hs, hl]
  exact three_logs pay

/-- the generic price theorem that is ALREADY in the release (WilsonConditionalTaylorThreshold):
any fee of the map price, two neighbouring stages, the patch (its number and block length) and the kernel -/
def PaidFare (fare : Price → Stage → Stage → Nat → Nat → Kernel → R) : Prediction :=
  fun {M} {_} {A} _ => ∀ j, fare M.K (A.B.a.params j) (A.B.a.params (j+1)) (A.B.a.J (j+1))
    (A.B.a.block j) A.B.a.kernel ≤ A.B.a.hatBeta j

/-- the slow schedule is one instance of it -/
theorem slow_of_fare {M : Metals} {D : Rolls M.p} {A : Alloy M D} (F : Factor A)
    (h : PaidFare (fun _ _ H' j L _ => Num.exp (Num.exp (Num.exp (Num.add (Num.ofNat j) (rate H' L))))) F) :
    Slow F := fun m => three_logs (h m)

/-! ### First and second condition: Terms and Inventory of Lemma 198

The release proves both `prepaid`. Here the supplies have the quantifier shape of the release lemmas
paymentP, album, stage, loft, stocking, poetry_delay, all_packet_stage, and the two proofs are repeated. -/

section Terms
variable
  (Ready : Price → Nat → Nat → Prop)
  (Reports : Price → Sheet → Chart → Levels → Prop)
  (Load : Price → Kernel → Chart → Levels → Color → Voice → Prop)
  (Hats Wide Growth Poetry : Levels → Prop)
  (Packet : Price → Kernel → Chart → Levels → Color → Voice → Prop)
  (Hoard : {prof : Nat → Stage} → {K : Price} → {e : Early prof K} → {L : Nat → Nat} →
    Register e L → (Nat → R) → Prop)

/-- ForecastMarket.lean 23-27 -/
def Terms (u : Color) (V : Voice) : Prediction := fun {M} {_} {A} F =>
  Reports M.K M.p M.O A.B.a ∧ Load M.K M.p.kernel M.O A.B.a u V ∧ Hats A.B.a ∧ Wide A.B.a ∧
    Hoard F.shape A.delay.betaEntry

/-- Bequest.lean 24-30 -/
structure Estate (O : Chart) (K : Price) (p : Sheet) (a : Levels) (u : Color) (V : Voice) : Prop where
  levy : Reports K p O a
  cart : Load K p.kernel O a u V
  sees : Hats a
  earns : Wide a
  holds : Growth a

/-- ConditionalTaylorPurchase.lean 24-25 with VacuumInvoice.lean 24-27 -/
def Inventory (u : Color) (V : Voice) : Prediction := fun {M} {_} {A} F =>
  M.O = chart ∧ Packet M.K M.p.kernel M.O A.B.a u V ∧
    ((Growth A.B.a → Estate Reports Load Hats Wide Growth M.O M.K M.p A.B.a u V) ∧
      Hoard F.shape A.delay.betaEntry ∧ Poetry A.B.a)

/-- a purchase by later delays: the shape of album, stage, loft, poetry_delay, all_packet_stage -/
def Supply (hyp : (p : Sheet) → Rolls p → Price → Prop) (goal : Price → Sheet → Levels → Prop) : Prop :=
  ∀ (p : Sheet) (D : Rolls p) (θ : Protection D) (K : Price), hyp p D K → ∀ V : Delays θ,
    ∃ W : Delays θ, DelayLe V W ∧ ∀ Y : Delays θ, DelayLe W Y → ∀ (b : Bar Y) (w : Wait b) (a : Levels),
      Paid w a → goal K p a

theorem termsPaid (u : Color) (V : Voice)
    (paymentP : ∀ K : Price, ∃ q : Nat → Nat, ∀ i L, q i ≤ L → Ready K i L)
    (album : Supply (fun _ D K => ∀ i, Ready K i (D.L i)) (fun K p a => Reports K p chart a))
    (stage : Supply (fun _ D K => ∀ i, Ready K i (D.L i)) (fun K p a => Load K p.kernel chart a u V))
    (loft : Supply (fun _ _ _ => True) (fun _ _ a => Hats a ∧ Wide a))
    (stocking : ∀ (p : Sheet) (D : Rolls p) (θ : Protection D) (K : Price) (e : Early p.profile K)
      (z : Register e D.L) (V : Delays θ), ∃ W : Delays θ, DelayLe V W ∧
        ∀ Y : Delays θ, DelayLe W Y → Hoard z Y.betaEntry) :
    AllPrices (Terms Reports Load Hats Wide (@Hoard) u V) := by
  intro s T e
  obtain ⟨q, hq⟩ := paymentP (raging s.kernel s.profile T)
  refine ⟨q, ?_⟩
  intro l hl D z θ rec P menu start
  have ready : ∀ i, Ready (raging s.kernel s.profile T) i (D.L i) := fun i =>
    hq i _ (Nat.le_trans (hl i) (Nat.le_trans (Nat.le_max_right _ _) (D.need i)))
  obtain ⟨W₁, h₁, H₁⟩ := album _ D θ _ ready start
  obtain ⟨W₂, h₂, H₂⟩ := stage _ D θ _ ready W₁
  obtain ⟨W₃, h₃, H₃⟩ := loft _ D θ (raging s.kernel s.profile T) trivial W₂
  obtain ⟨W₄, h₄, H₄⟩ := stocking _ D θ _ e z W₃
  refine ⟨W₄, h₁.trans (h₂.trans (h₃.trans h₄)), ?_⟩
  intro Y hY b w B late
  have dome := H₃ Y (h₄.trans hY) b w B.a B.valid
  exact ⟨H₁ Y (h₂.trans (h₃.trans (h₄.trans hY))) b w B.a B.valid,
    H₂ Y (h₃.trans (h₄.trans hY)) b w B.a B.valid, dome.1, dome.2, H₄ Y hY⟩

theorem inventoryPaid (u : Color) (V : Voice)
    (paymentP : ∀ K : Price, ∃ q : Nat → Nat, ∀ i L, q i ≤ L → Ready K i L)
    (album : Supply (fun _ D K => ∀ i, Ready K i (D.L i)) (fun K p a => Reports K p chart a))
    (stage : Supply (fun _ D K => ∀ i, Ready K i (D.L i)) (fun K p a => Load K p.kernel chart a u V))
    (loft : Supply (fun _ _ _ => True) (fun _ _ a => Hats a ∧ Wide a))
    (poetry : Supply (fun _ _ _ => True) (fun _ _ a => Poetry a))
    (packets : Supply (fun _ D K => ∀ i, Ready K i (D.L i)) (fun K p a => Packet K p.kernel chart a u V))
    (stocking : ∀ (p : Sheet) (D : Rolls p) (θ : Protection D) (K : Price) (e : Early p.profile K)
      (z : Register e D.L) (V : Delays θ), ∃ W : Delays θ, DelayLe V W ∧
        ∀ Y : Delays θ, DelayLe W Y → Hoard z Y.betaEntry) :
    AllPrices (Inventory Reports Load Hats Wide Growth Poetry Packet (@Hoard) u V) := by
  intro s T e
  obtain ⟨q, hq⟩ := paymentP (raging s.kernel s.profile T)
  refine ⟨q, ?_⟩
  intro l hl D z θ rec P menu start
  have ready : ∀ i, Ready (raging s.kernel s.profile T) i (D.L i) := fun i =>
    hq i _ (Nat.le_trans (hl i) (Nat.le_trans (Nat.le_max_right _ _) (D.need i)))
  obtain ⟨W₁, h₁, H₁⟩ := album _ D θ _ ready start
  obtain ⟨W₂, h₂, H₂⟩ := stage _ D θ _ ready W₁
  obtain ⟨W₃, h₃, H₃⟩ := loft _ D θ (raging s.kernel s.profile T) trivial W₂
  obtain ⟨W₄, h₄, H₄⟩ := stocking _ D θ _ e z W₃
  obtain ⟨W₅, h₅, H₅⟩ := poetry _ D θ (raging s.kernel s.profile T) trivial W₄
  obtain ⟨W₆, h₆, H₆⟩ := packets _ D θ _ ready W₅
  refine ⟨W₆, h₁.trans (h₂.trans (h₃.trans (h₄.trans (h₅.trans h₆)))), ?_⟩
  intro Y hY b w B late
  have tail := h₆.trans hY
  have dome := H₃ Y (h₄.trans (h₅.trans tail)) b w B.a B.valid
  exact ⟨rfl, H₆ Y hY b w B.a B.valid,
    fun growth => ⟨H₁ Y (h₂.trans (h₃.trans (h₄.trans (h₅.trans tail)))) b w B.a B.valid,
      H₂ Y (h₃.trans (h₄.trans (h₅.trans tail))) b w B.a B.valid, dome.1, dome.2, growth⟩,
    H₄ Y (h₅.trans tail), H₅ Y tail b w B.a B.valid⟩

/-- Lemma 198's second condition contains its first, as soon as the orders grow
(true on every Run: VacuumInvoice.lean 58-62). -/
theorem terms_of_inventory (u : Color) (V : Voice) {M : Metals} {D : Rolls M.p} {A : Alloy M D}
    (F : Factor A) (growth : Growth A.B.a)
    (h : Inventory Reports Load Hats Wide Growth Poetry Packet (@Hoard) u V F) :
    Terms Reports Load Hats Wide (@Hoard) u V F :=
  have e := h.2.2.1 growth
  ⟨e.levy, e.cart, e.sees, e.earns, h.2.2.2.1⟩

/-- the content of the recommended file: one run with all three conditions -/
theorem one_file (native : Native) (tune : Nat → Nat → R) (u : Color) (V : Voice)
    (terms : AllPrices (Terms Reports Load Hats Wide (@Hoard) u V))
    (inventory : AllPrices (Inventory Reports Load Hats Wide Growth Poetry Packet (@Hoard) u V)) :
    ∃ Q : Run, Terms Reports Load Hats Wide (@Hoard) u V Q.kit ∧
      Inventory Reports Load Hats Wide Growth Poetry Packet (@Hoard) u V Q.kit ∧ Slow Q.kit := by
  obtain ⟨Q, ⟨h₁, h₂⟩, h₃⟩ := selector native tune _ (joint (joint terms inventory) slowPaid)
  exact ⟨Q, h₁, h₂, h₃⟩

end Terms
end General

/-! ### A concrete world: the hypotheses above can all be met, and one thing the slot can NOT do -/

namespace Toy

@[instance_reducible] def natNum : Num Nat where
  refl := Nat.le_refl
  trans := Nat.le_trans
  sup := max
  left := Nat.le_max_left
  right := Nat.le_max_right
  add := fun a b => a + b
  ofNat := fun n => n
  Pos := fun x => 0 < x
  exp := fun x => 2 ^ x
  log := Nat.log2
  exp_pos := fun x => Nat.pow_pos (by decide)
  log_exp := fun _ => Nat.log2_two_pow
  log_mono := fun {x y} hx h =>
    (Nat.le_log2 (by omega)).2 (Nat.le_trans (Nat.log2_self_le (by omega)) h)

@[instance_reducible] def toy : World where
  R := Nat
  num := natNum
  Stage := Unit
  Kernel := Unit
  Price := Unit
  Chart := Unit
  Color := Unit
  Voice := Unit
  Record := Unit
  Menu := Unit
  Late := Unit
  chart := ()
  raging := fun _ _ T => T
  Early := fun _ _ => Unit
  Register := fun _ _ => Unit
  rate := fun _ L => L
  cover := fun x => x

attribute [local instance] toy

/-- calendars: one stage per step after the first plateau, which lasts `lag` steps longer -/
def cal (first lag m : Nat) : Nat := first + (m - 1 - lag)

def lev {p : Sheet} {w : Rolls p} {T : Protection w} {V : Delays T} (Y : Bar V) (I : Wait Y)
    (lag : Nat) : Levels where
  kernel := p.kernel
  bar := Y.value
  J := cal p.first lag
  stage := p.profile
  factor := w.L
  theta := T.theta
  scale := fun m => V.scaleEntry (cal p.first lag (m+1)) Y.value
  hatBeta := fun m => V.betaEntry (cal p.first lag (m+1))
  block := fun m => w.L (cal p.first lag (m+1))
  side := fun m _ => V.shells (cal p.first lag (m+1)) *
    (1 + cover (V.betaEntry (cal p.first lag (m+1))) +
      cover (V.betaEntry (cal p.first lag (m+1+1)))) ^ V.growth (cal p.first lag (m+1))
  period := fun _ => I.minLength
  sameFactor := fun _ => rfl
  mono := fun m => by unfold cal; omega
  deep := fun n => ⟨n + 1 + lag, fun m h => by unfold cal; omega⟩

theorem levPaid {p : Sheet} {w : Rolls p} {T : Protection w} {V : Delays T} (Y : Bar V) (I : Wait Y)
    (lag : Nat) : Paid I (lev Y I lag) where
  kernel := rfl
  bar := rfl
  stage := rfl
  firstZero := by show cal p.first lag 0 = p.first; unfold cal; omega
  firstOne := by show cal p.first lag 1 = p.first; unfold cal; omega
  lengths := rfl
  theta := rfl
  pays := fun _ => Nat.le_refl _
  paysHigher := fun _ _ => Nat.le_refl _
  periods := fun _ => Nat.le_refl _
  volume := fun _ _ => Nat.le_refl _

def sheet : Sheet := ⟨(), fun _ => (), 4, fun _ => 3⟩

theorem native : Native := by
  refine ⟨sheet, (), (), fun _ => 0, ?_⟩
  intro l _
  refine ⟨⟨fun i => max 3 (l i), fun _ => Nat.le_refl _⟩, (), ⟨fun _ => (1 : Nat)⟩, (), ⟨fun _ => (0 : Nat)⟩, (),
    ⟨fun _ => (0 : Nat), fun _ _ => (0 : Nat), fun _ => 1, fun _ => 1⟩, ?_⟩
  intro V
  refine ⟨V, DelayLe.refl _, ?_⟩
  intro W' _
  let K : Bar W' := ⟨W'.betaEntry 4, Nat.le_refl _⟩
  let I : Wait K := ⟨fun _ => (0 : Nat), fun _ _ => 0, 0⟩
  exact ⟨K, I, ⟨lev K I 0, levPaid K I 0⟩, (), trivial⟩

theorem nativeOpen : NativeOpen := by
  refine ⟨sheet, (), (), fun _ => 0, ?_⟩
  intro l _
  refine ⟨⟨fun i => max 3 (l i), fun _ => Nat.le_refl _⟩, (), ⟨fun _ => (1 : Nat)⟩, (), ⟨fun _ => (0 : Nat)⟩, (),
    ⟨fun _ => (0 : Nat), fun _ _ => (0 : Nat), fun _ => 1, fun _ => 1⟩, ?_⟩
  intro V
  exact ⟨V, DelayLe.refl _, fun _ _ K => ⟨⟨fun _ => (0 : Nat), fun _ _ => 0, 0⟩, fun _ _ => ⟨()⟩⟩⟩

/-- the calendar is chosen after the slot: no prepaid condition can prescribe even its second entry.
So the freedom to vary the calendar (Lemmas 410, 411, 1072) is not of the kind the slot delivers. -/
theorem calendar_not_payable (c : Nat) : ¬ AllPrices (fun {_} {_} {A} _ => A.B.a.J 2 = c) := by
  intro pay
  obtain ⟨u, H⟩ := pay sheet () ()
  obtain ⟨W, _, H⟩ := H u (fun _ => Nat.le_refl _) ⟨fun i => max 3 (u i), fun _ => Nat.le_refl _⟩ ()
    ⟨fun _ => (1 : Nat)⟩ () ⟨fun _ => (0 : Nat)⟩ ()
    ⟨fun _ => (0 : Nat), fun _ _ => (0 : Nat), fun _ => 1, fun _ => 1⟩
  let K : Bar W := ⟨W.betaEntry 4, Nat.le_refl _⟩
  let I : Wait K := ⟨fun _ => (0 : Nat), fun _ _ => 0, 0⟩
  have h0 : (5 : Nat) = c := H W (DelayLe.refl _) K I ⟨lev K I 0, levPaid K I 0⟩ ()
  have h1 : (4 : Nat) = c := H W (DelayLe.refl _) K I ⟨lev K I 1, levPaid K I 1⟩ ()
  omega

/-- the same for a ceiling on the reference coupling: later delays may always be larger -/
theorem coupling_ceiling_not_payable : ¬ AllPrices (fun {_} {D} {A} _ => A.B.a.hatBeta 0 ≤ D.L 0) := by
  intro pay
  obtain ⟨u, H⟩ := pay sheet () ()
  let D : Rolls (raise sheet u) := ⟨fun i => max 3 (u i), fun _ => Nat.le_refl _⟩
  obtain ⟨W, _, H⟩ := H u (fun _ => Nat.le_refl _) D ()
    ⟨fun _ => (1 : Nat)⟩ () ⟨fun _ => (0 : Nat)⟩ ()
    ⟨fun _ => (0 : Nat), fun _ _ => (0 : Nat), fun _ => 1, fun _ => 1⟩
  let W' : Delays (p := raise sheet u) (w := D) ⟨fun _ => (1 : Nat)⟩ :=
    { W with betaEntry := fun j => Num.sup (W.betaEntry j) (D.L 0 + 1 : Nat) }
  have le : DelayLe W W' := ⟨fun _ => Num.left _ _, fun _ _ => Nat.le_refl _,
    fun _ => Nat.le_refl _, fun _ => Nat.le_refl _⟩
  let K : Bar W' := ⟨W'.betaEntry 4, Nat.le_refl _⟩
  let I : Wait K := ⟨fun _ => (0 : Nat), fun _ _ => 0, 0⟩
  have h : Num.sup (W.betaEntry 4) (D.L 0 + 1 : Nat) ≤ (D.L 0 : Nat) :=
    H W' le K I ⟨lev K I 0, levPaid K I 0⟩ ()
  have h' : (D.L 0 + 1 : Nat) ≤ D.L 0 := Nat.le_trans (Num.right (W.betaEntry 4) (D.L 0 + 1 : Nat)) h
  exact Nat.not_succ_le_self _ h'

/-- all three conditions at once, with non-trivial stand-ins for the analytic predicates -/
theorem example_run : ∃ Q : Run,
    Terms (fun _ _ _ a => ∀ m, a.J (m+1) ≤ a.block m) (fun _ _ _ a _ _ => ∀ m, (a.J (m+1) : Nat) ≤ a.hatBeta m)
      (fun _ => True) (fun _ => True) (fun _ b => ∀ j : Nat, (j : Nat) ≤ b j) () () Q.kit ∧
    Inventory (fun _ _ _ a => ∀ m, a.J (m+1) ≤ a.block m) (fun _ _ _ a _ _ => ∀ m, (a.J (m+1) : Nat) ≤ a.hatBeta m)
      (fun _ => True) (fun _ => True) (fun a => ∀ n, ∃ k, ∀ m, k ≤ m → n ≤ a.J m) (fun _ => True)
      (fun _ _ _ a _ _ => ∀ m, (a.J (m+1) : Nat) ≤ a.hatBeta m) (fun _ b => ∀ j : Nat, (j : Nat) ≤ b j)
      () () Q.kit ∧ Slow Q.kit := by
  have raiseTo : ∀ (p : Sheet) (D : Rolls p) (θ : Protection D) (V : Delays θ),
      ∃ W : Delays θ, DelayLe V W ∧ ∀ j : Nat, (j : Nat) ≤ W.betaEntry j := fun p D θ V =>
    ⟨{ V with betaEntry := fun j => Num.sup (V.betaEntry j) (j : Nat) },
      ⟨fun _ => Num.left _ _, fun _ _ => Nat.le_refl _, fun _ => Nat.le_refl _, fun _ => Nat.le_refl _⟩,
      fun j => Num.right (V.betaEntry j) (j : Nat)⟩
  have paymentP : ∀ K : Price, ∃ q : Nat → Nat, ∀ i L, q i ≤ L → (fun (_ : Price) (i L : Nat) => i ≤ L) K i L :=
    fun _ => ⟨fun i => i, fun _ _ h => h⟩
  have album : Supply (fun _ D _ => ∀ i, i ≤ D.L i) (fun _ _ a => ∀ m, a.J (m+1) ≤ a.block m) :=
    fun p D θ K hyp V => ⟨V, DelayLe.refl _, fun Y _ b w a h m => by
      have := hyp (a.J (m+1))
      rw [← a.sameFactor, h.lengths]; exact this⟩
  have stage : Supply (fun _ D _ => ∀ i, i ≤ D.L i) (fun _ _ a => ∀ m, (a.J (m+1) : Nat) ≤ a.hatBeta m) :=
    fun p D θ K hyp V => by
      obtain ⟨W, hW, big⟩ := raiseTo p D θ V
      exact ⟨W, hW, fun Y hY b w a h m => Nat.le_trans (big _) (Nat.le_trans (hY.beta _) (h.pays m))⟩
  have loft : Supply (fun _ _ _ => True) (fun _ _ _ => True ∧ True) :=
    fun p D θ K hyp V => ⟨V, DelayLe.refl _, fun _ _ _ _ _ _ => ⟨trivial, trivial⟩⟩
  have poetry : Supply (fun _ _ _ => True) (fun _ _ _ => True) :=
    fun p D θ K hyp V => ⟨V, DelayLe.refl _, fun _ _ _ _ _ _ => trivial⟩
  have stocking : ∀ (p : Sheet) (D : Rolls p) (θ : Protection D) (K : Price) (e : Early p.profile K)
      (z : Register e D.L) (V : Delays θ), ∃ W : Delays θ, DelayLe V W ∧
        ∀ Y : Delays θ, DelayLe W Y → ∀ j : Nat, (j : Nat) ≤ Y.betaEntry j := fun p D θ K e z V => by
    obtain ⟨W, hW, big⟩ := raiseTo p D θ V
    exact ⟨W, hW, fun Y hY j => Nat.le_trans (big j) (hY.beta j)⟩
  exact one_file _ _ _ _ _ _ _ _ native (fun _ _ => (0 : Nat)) () ()
    (termsPaid (fun _ i L => i ≤ L) _ _ _ _ _ () () paymentP album stage loft stocking)
    (inventoryPaid (fun _ i L => i ≤ L) _ _ _ _ _ _ _ _ () () paymentP album stage loft poetry stage stocking)

end Toy
end H4

#print axioms H4.joint
#print axioms H4.selector
#print axioms H4.all_calendars
#print axioms H4.entrance_bill_paid
#print axioms H4.length_need_paid
#print axioms H4.slowPaid
#print axioms H4.slow_of_fare
#print axioms H4.termsPaid
#print axioms H4.inventoryPaid
#print axioms H4.terms_of_inventory
#print axioms H4.one_file
#print axioms H4.Toy.native
#print axioms H4.Toy.nativeOpen
#print axioms H4.Toy.calendar_not_payable
#print axioms H4.Toy.coupling_ceiling_not_payable
#print axioms H4.Toy.example_run
