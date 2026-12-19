# Check 2507: independent check of plan-S-astra63.md (row 2506) against S.txt and the NOV definitions

Status: COMPLETE (2026-12-19). This file was written as the check proceeded; the RESULT line is at the end.

Checker: Claude (Opus 5.5), laptop subagent session, 2026-12-18.
Brief: ~/ym4d-lead/check-2507/BRIEF.txt (FINISH row 2507; order 3c of the row 2498 plan).

## 0. Sources

- INPUT: LANE/library/plan-S-astra63.md (438 lines, 71113 bytes, mtime Dec 18 23:21), read in full.
  LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030.
- BRIEF (text S as received): LANE/ym4d-plan-2498/S.txt (15 lines), read in full; full brief as sent:
  LANE/committee-Y/BRIEF-2506.txt (37 lines), read in full.
- NOV: staged copy on the Mac mini at ~/ym4d-runs/astra-S-2506/_releases/OpenAI-YM-20261104/ (no .git).
  **Authentication (CHECKED by me, this session):** a git checkout on the Mini
  (~/ym4d-runs/lean-replay-2471/release) has HEAD = c1bb5a5566b2bad9d593980d470439f815895317
  (commit object present; message "Import original OpenAI Yang-Mills proof package", dated 2026-11-24).
  `git ls-tree -r c1bb5a55...` lists 37674 blobs; `git hash-object --no-filters --stdin-paths` over the
  same paths in the staged copy gives 37674 hashes, 0 errors, 0 mismatches; the staged copy has exactly
  37674 files. So the staged NOV is byte-identical to the commit tree. (Scratch:
  "(SSD)/lean-replay/check-2507/{ls-tree,paths,blobs,staged-blobs}.txt" on the Mini.)
  Below, NOV paths are relative to NOV/lean; `MS/` abbreviates NOV/lean/YM/MS and `G/` abbreviates MS/Graphical.
- I did not read any other verdict on INPUT at any point of this check (sections 0-13 rest on the primary files only).
- Path conventions in the NOV references: `MS/` may be omitted (e.g. `Koszul.lean` = MS/Koszul.lean, `Graphical/X` = `G/X`).

## 1. Primary definitions read (NOV, by me, from the staged copy)

All line numbers below were read by me with `cat -n` on the Mini.

- Entry: `YangMills/PerturbativeMatching/GraphCoefficients.lean:19-33` (`msbarCorrelationForm` calls
  `fullGraph vertexPolynomials insertions msbarLogScale positions Finset.univ k`, with
  `msbarLogScale = log 1 + (eulerMascheroni - log(4 pi))/2`), `:43-49` (`graphCorrelation`).
- `G/Panels.lean:15` `bulkSchedule G y k t = Parade (Diagram.bulk G k) 4 y t`; `:19-23` `markerPage`,
  `singleSchedule = Parade (markerPage X u k) u.h y t`; `:25` `allScale`; `:27` `irRemoved` = `limUnder atTop`
  of `regularPart (clusters ...) t 0 []` (level 0, EMPTY word); `:29` `fullGraph = Puff.Mom.bouquet (irRemoved ...)`.
- `G/ManyRoot.lean:24-37`: singleton -> `X.single`; larger sets -> `closeM` with `groupedTree X.bulk side n`.
- `G/Leading.lean:10-13`: `bulk G n = allPages 4 0 (ambient n) true`; `sectorMark G h a n = allPages h a (insertions h n) false`;
  `sectorSeed A h v = linear (Mob G) (A.optics h v)`.
- `G/Enumeration.lean:12-24`: `distributeS`, `tower b h n U = U.bind (ladder . (rankRoom h b n))`,
  `ambient n = if n=0 then 0 else tower true 4 n ({lit n} + distributeS (shortB n) (truncateD n f) (truncateD n f))`,
  `insertions h n = tower false h n ({lit n} + distributeS (shortM n) ambient (truncateD n f))`.
- `Dock/Recipes.lean:6-7`: `shortB n` = ordered pairs i+j=n, i,j>0; `shortM n` = ordered pairs i+j=n, j<n (so i>=1, j>=0).
- `G/Ladder.lean:14-17`: `ladder g 0 = {g}`, `ladder g (k+1) = {g} + ladder (close g) k` (so c = 0..k top closes, once each);
  `:22` `allPages f b = sum over f of (evaluate G a h D b).pages`.
- `G/Diagram.lean:17-21` `Diagram = lit n | close D | merge D D`; `:26` `dimTarget h b = if b then 4 else h`;
  `:27-28` `top G a b n = if b then pulseX G n else a n`; `:29` `fee b = if b then 1/2 else 1`;
  `:34-38` `evaluate`: lit -> `single 0 (top ..)`, ct 0; close -> `integrateRen (dimTarget h b) (closeForce (eval g b).pages)`;
  merge g l -> `integrateRen (dimTarget h b) (fee b • bridgeForce (eval g true).pages (eval l b).pages)`
  (left child ALWAYS bulk mode, right child in mode b); `:42` `rankRoom h b n = 2n + (if b then 2 else h)`.
- `G/Lines.lean:18-19` `halfD s = e^s • choir (City.L0 (e^s)) id`; `:22-27` `bridgeTerm s F H u v = sum_{i,j} 2*halfD s m i j q *
  (cross (parity j) (degree u) * F m ((i,q)::u)) * H m ((j,-q)::v)`, `q = -net u`; `:29-30` `bridging = scatter w bridgeTerm`;
  `:34-35` `bridgeForce` (page j+i, shell at log length 0); `:37-41` `radialClose U z y F m w = tenorK z y *
  (gage m • ∫_{t>0} t^(2z+1) * pruning (m+1) (carpet (Px m) (wing z U F (ray w))) (t,1))`; `:44-45` `closeForce` (page i -> i+1,
  `radialClose (halfD 0) z 0`).
- `G/Block.lean:16-17` `integrateShell h V` (page l -> `scaleIntegral l h 0 z`); `:20` `poleBound`; `:24-25`
  `selectCT h X = -(sum_{i<p} Ice (p-i) (ruby (paid p (Parade X h 0 0)) i))`, p = poleBound X; `:33-36`
  `integrateRen h V = <X + single 0 W, W>`, X = integrateShell h V, W = selectCT h X.
- `G/Sector.lean:16-28`: `scalingShell x F t w = exp(t(x + mass w)) F (sr t w)`; `analyticTail k x cut F = sum_{j<k}
  (amount (x+j) cut/(x+j)) • Tad F j`; `cutIntegral loops h s cut z F = ∫_cut^s scalingShell (vamp z h loops) F t dt
  + (if loops = 0 then 0 else analyticTail (h+1) (vamp z h loops) cut F)`; `scaleIntegral = limUnder atBot (cut -> cutIntegral ..)`.
- `Pearl/Flats.lean:11-13` `Coat = ℂ -> Mob`, `Flats = ℕ →₀ Coat`, `Parade F h y s z = F.sum (l, F) -> hikeP z h l y s (F z)`;
  `Pearl/Broach.lean:16-18` `ruby`, `weight x l y = amount (toll x l) y`, `hikeP x h l y t f = weight x l y • plow (vamp x h l) t f`;
  `Hem/Choose.lean:4-5` `toll z l = -2 z l`, `vamp z h l = -h + toll z l`; `Alps/Easy.lean:11-14` `amount a t = exp(t a)`,
  `mass l = fieldDim wfield l`, `sr t` scales momenta by e^t, `plow a t F l = amount (a + mass l) t * F (sr t l)`.
- `Shine/Mud.lean:10-11` `paid j f = z^j • f z`, `altitude`; `Shine/Heart.lean:11-13` `Lift`, `Live`, `slip f H x = x^{-1}(f x - H)`;
  `Shine/Pick.lean:12-17` `Pick`, `given`; `Shine/Purity.lean:10` `Ice m F i = i^{-m} • F`; `Shine/Perch.lean:7` `dotty` = punctured nbhd of 0.
- Koszul calculus: `Koszul.lean:27` `cross`, `:36-38` `degree`, `:48-52` `D x f l = f (x::l)`, `:55-59` `sign`, `:89-90` `Symm`,
  `:116-118` `times` (left Leibniz); `KoszulProduct.lean:9-17` `product`, `D_product`; `KoszulAllocate.lean:23-25` `scatter`,
  `:48-52` `scattered` (product symbol = scatter); `KoszulEdges.lean:17` `diffPair i j = D j ∘ D i`, `:20` `link`, `:44-48`
  `link_pair`, `link_pair_left`; `Plane.lean:22` `net`, `:56-58` `trc K q u w = sum_{a,b} K a b q * u ((a,q)::(b,-q)::w)`,
  `:60-62` `attaches` (both orientations).
- Fields and shell: `Landau.lean:17-25` (Atom = Option A × Bool; gauge=(some i,false) even dim 1; ghost=(none,false) odd dim 1;
  anti=(some i,true) odd dim 2; gaugeC=(none,true) even dim 2), `:27` `precision i j q = delta_ij q^2 - q_i q_j`;
  `City/Lines.lean:12-17` `brush r p = r^3 exp(-r^2 p^2)`, `L0` (AA: brush*precision; (anti i, ghost) and (ghost, anti i):
  I*brush*p^2 p_i; all else 0); `LandauCost.lean:13` `choir` (color diagonal); `Properties.lean:28-32` ghost numbers.
- Close machinery: `Arts/Par.lean:9-12` (`Zed n = 4+2n`, `SectorP n = Momentum (Fin (4+2n))`); `Arts/Range.lean:11-16`
  (`Cfield`, `Shore`, `Rack`, `Mob = ∀ m, Rack G m`, `Rip`); `Arts/Tall.lean:12-14` (`token`, `yeast`,
  `Wtr z U F x = trc (U m) x (F m) + (2(z-m)) • yeast U F x`); `Arts/Meter.lean:14-15` `fleck`; `Arts/Rare.lean:10` `vleg`;
  `Arts/Step.lean:11-12`; `Arts/Cabs.lean:10-13`; `Arc/Leaves.lean:12-13` (`d` = t-derivative, `chop f (t,e) = ∫_0^1 d(d f)(u t, e) du`);
  `Arc/R1.lean:9` `pruning b = chop^[b]`; `Arc/Pumps.lean:11,13` (`gage m = pi^{-m} * 2 * (-1/2)^{m+1}`, `carpet`);
  `Train/MeasureD.lean:11-13` (`room = (2pi)^{-4}`, `feeD z = room * exp(z(log pi - 2 log 2pi))/Gamma(z+1)`, `tenorK z y = weight z 1 y * feeD z`);
  `Rock/Stone.lean:13-15` (`slideA`, `wing`, `Px m = volume`).
- Vertices: `Motif/Receipt.lean:13-22` (`top3 = -(1/4) sum_{i,j} (sume F0 Q + sume Q F0)`, `top4 = -(1/4) sum sume Q Q`,
  `B1 = top3 + cape blazeV`, `B2 = top4`, `chi = single 1 B1 + single 2 B2`, `pulseX = linear chi`); `Motif/Beat.lean:20`
  `cape v = sum_i phase i • (leaf (onX true i) ⋄ v i)`; `Motif/Channel.lean:13` `phase = -1 on none, +1 on some`.

Additional definitions read: `Motif/Matrix.lean:16,23-25` (`rune = letterLie`, `jaw F U i = sum_{j,k} rune j k i • (F j ⋄ U k)`,
i.e. [X,Y]^i = f^{jk}_i X^j Y^k), `Motif/Pulp.lean:10-24` (`δ a x = I x_a`, `axisP a = moment (δ a)` = multiplication by
i p_a of the word total, `A`, `cwave`, `F₀ a b = axisP a (A b) - axisP b (A a)`, `Sc z = (-z/2) • jaw c c`, `sume F H =
sum_i F^i ⋄ H^i`), `Motif/Vary.lean:12-16,26` (`moment`, `note`), `KoszulSyms.lean:21` (`mono`), `Charted.lean:24,50-52`
(`sail`, `ray`, `ray_sail`), `RayLimit.lean:38-41` (`fieldVal`, `torch j f w` = j-th Taylor coefficient of λ -> f(λw)),
`RayRules.lean:85` (`skin`), `Hem/Aryl.lean:11` (`Tad F e = skin wfield e (F _)`), the mark: `Mach/Land.lean:10-14`
(`Booked`), `Mach/Pick.lean:11-13` (`Sentence`, `Gallery`, `Ele`), `Mach/Mark.lean:14,17-18,27` (`Pole.wing` = product of k
`Pole_leaf` factors, `Grit = 2 + #jets`, `wage`, `saint`), `Mach/Plate.lean:18-21` (`Pole` = ordered `convoke z a = ∂_a + z[A_a, .]`
on `cur z i j = F0_ij + z[A_i,A_j]`), `FVA2/Position/Table.lean` lines 22-24 of the shown window (`OpenAxis.Plot`:
`optics _ i := invoice ...`, with `priceR`: value at z of the invoice = `seed`). README.md:1-27 and `lean/lean-toolchain`
(`leanprover/lean4:v4.32.0`).

## 2. Independent derivation of the conventional coefficients (my route: Polchinski flow with square-zero scale samples)

Labels: PROVED = complete written argument here; CHECKED = verified by me against the cited NOV lines; ARGUED;
GUESSED; CITED. My route is the flow (Duhamel) route. It is not the edge-deletion bijection of INPUT §5. INPUT §7
sketches a similar flow argument as its "second derivation"; the version below is written by me from the NOV
definitions and is the check I rely on.

### 2.1 Setting (PROVED)

Finite mode model: modes x = (a, q), a in a finite graded alphabet (NOV `Cfield`: atom, axis, color), q in a finite
abelian group (continuous momenta are handled at the end as kernels on conservation surfaces). Parity |x| = parity(a).
Symbols are functions on words, `Raw = List Mode -> ℂ`, with NOV's left derivative `D x f l = f (x::l)` (Koszul.lean:48-52)
and product `⋄` = `times` (Koszul.lean:116-118), the left Leibniz rule D_x(u⋄v) = (D_x u)⋄v + (sign_{|x|} u)⋄(D_x v).
For P in the free supercommutative algebra Λ on the modes put σ(P)(w) = (∂_{w_r} ... ∂_{w_1} P)(0) (first letter
differentiated first, ∂ = left derivative). Then σ(∂_x P)(l) = σ(P)(x::l) and σ(PQ) = σ(P)⋄σ(Q): both sides obey the same
left Leibniz recursion on words and agree on the empty word (for pure P the sign `sign_{|x|}` is (-1)^{|x||P|} on the support).
So symbols of polynomials are exactly NOV's kernels, and `⋄` is the polynomial product (`scattered`,
KoszulAllocate.lean:48-52, gives (u⋄v)(w) = scatter w (u l * v r)).

Covariance: for each scale sample k a graded-symmetric even covariance C_k^{ab}(q) with C_k^{ab}(q) = (-1)^{|a||b|} C_k^{ba}(-q)
and C_k^{ab} = 0 unless |a| = |b|. NOV's shell (City/Lines.lean:12-17, G/Lines.lean:18-27) is of this form with
C_s = 2 halfD s (I checked AA: symmetric and even in q; (c,K_μ) and (K_μ,c): both I*brush*p^2 p_μ, odd in q, which is exactly
the graded transpose law). Define on Λ
  Δ_k = Σ_{q,a,b} K_k^{ab}(q) ∂_{(b,-q)} ∂_{(a,q)},  K_k = C_k/2,
so σ(Δ_k P)(w) = Σ_{q,a,b} K_k^{ab}(q) σ(P)((a,q)::(b,-q)::w) = (Σ_q `trc` (K_k) q σ(P))(w) (Plane.lean:56-58).
The conventional Gaussian (Berezin for odd modes) convolution with covariance C is W_C = exp(Δ_C). For one odd pair
(ψ, ψ̄) with C^{ψψ̄} = c, C^{ψ̄ψ} = -c this gives Δ = c ∂_ψ̄ ∂_ψ and <ψ ψ̄> = c, the standard Grassmann convention
(CITED as standard: Berezin; Feldman-Knörrer-Trubowitz, "Fermionic functional integrals and the renormalization group";
Salmhofer, "Renormalization: an introduction"). The Δ_k commute (even second-order constant-coefficient operators).

Interaction B = Σ_{d>=1} g^d B_d, each B_d even, conserved; mark A = Σ_{a>=0} g^a A_a, even. The conventional
objects are the connected effective interaction F = log W_C(e^B) and the one-insertion ratio H = W_C(A e^B)/W_C(e^B)
(CITED framework: Polchinski 1984, "Renormalization and effective Lagrangians"; Brydges-Kennedy 1987, "Mayer expansions
and the Hamilton-Jacobi equation"; Costello 2011, "Renormalization and Effective Field Theory", ch. 2, where the
heat-kernel-regularized effective interaction is exactly this log with propagator ∫ heat kernel and a graph expansion with
1/|Aut| weights). Expanding log W_C(e^B) by the linked-cluster theorem gives the connected labelled Wick sum; with
vertex Taylor denominators 1/(p! Π r_v!) this is INPUT's formula (1) (I re-derived it: σ of the derivative-normalized
vertex polynomial carries 1/r_v!, the exponential 1/p!, external labels are attached by the final derivatives, and the
½ in Δ cancels the two orientations of each pair). This is the "conventional coefficient" side.

### 2.2 The pair bilinear form and the flow (PROVED)

Put link_k(P,Q) = Δ_k(P⋄Q) - (Δ_k P)⋄Q - P⋄(Δ_k Q) (NOV `link` with b = false, KoszulEdges.lean:20). For P even,
NOV's `link_pair_left` (KoszulEdges.lean:46-48) gives link(diffPair x y)(P,Q) = cross(|y|,|x|)(D_xP)⋄(D_yQ) + (D_yP)⋄(D_xQ).
Renaming (a,q) <-> (b,-q) in the second term and using the graded transpose law of K:
  link_k(P,Q) = 2 Σ_{q,a,b} cross(|a|,|b|) K_k^{ab}(q) (D_{(a,q)}P) ⋄ (D_{(b,-q)}Q).                     (2.1)
For P even, D_x e^P = (D_x P)⋄e^P and D_y D_x e^P = [D_y D_x P + cross(|x|,|y|)(D_xP)⋄(D_yP)]⋄e^P, hence
  Δ_k e^P = (Δ_k P + ½ link_k(P,P)) ⋄ e^P.                                                                (2.2)
Square-zero samples: let η_1,...,η_E be even, η_k^2 = 0, commuting with everything. Put Z_0 = e^B, Y_0 = A⋄e^B,
Z_k = (1 + η_kΔ_k)Z_{k-1}, Y_k = (1 + η_kΔ_k)Y_{k-1}. Since exp(η_kΔ_k) = 1 + η_kΔ_k, Z_E = W_{Σ η_k C_k}(e^B) and
Y_E = W_{Σ η_k C_k}(A e^B). Z_k = 1 mod g, so F_k = log Z_k and H_k = Y_k⋄Z_k^{-1} exist as formal series; F_k is even.
By (2.2) and η_k^2 = 0, Z_k = e^{F_{k-1}}⋄(1 + η_k X_k) = e^{F_{k-1} + η_k X_k} with X_k = Δ_kF_{k-1} + ½link_k(F_{k-1},F_{k-1}), so
  F_k = F_{k-1} + η_k (Δ_k F_{k-1} + ½ link_k(F_{k-1}, F_{k-1})).                                           (2.3)
For H: Δ_k(H⋄Z) = link_k(H,Z) + (Δ_kH)⋄Z + H⋄Δ_kZ (NOV `link_apply`, KoszulEdges.lean:21, b = false), and
link_k(H, e^F) = link_k(H,F)⋄e^F (same two-term formula with D e^F = (DF)⋄e^F). With Z_k^{-1} = Z_{k-1}^{-1}(1 - η_kX_k):
  H_k = H_{k-1} + η_k (Δ_k H_{k-1} + link_k(H_{k-1}, F_{k-1})),  and link_k(H,F) = link_k(F,H) for H, F even   (2.4)
(NOV `link_commute`, KoszulEdges.lean:31-32). For an odd mark the order matters; NOV's mark is even (section 3.6).

Unrolling. For I ⊂ {1..E} let Φ(I,n) = [η_I g^n] F_E and Ψ(I,n) = [η_I g^n] H_E. F_k involves only η_1..η_k, so with
k = max I, (2.3)-(2.4) give
  Φ(∅,n) = B_n (n>=1), Φ(I,0) = 0;
  Φ(I,n) = Δ_k Φ(I∖k, n) + ½ Σ_{S ⊔ S' = I∖k} Σ_{i+j=n, i,j>=1} link_k(Φ(S,i), Φ(S',j));                 (2.5)
  Ψ(∅,n) = A_n (n>=0);
  Ψ(I,n) = Δ_k Ψ(I∖k, n) + Σ_{S ⊔ S' = I∖k} Σ_{i+j=n, i>=1, j>=0} link_k(Φ(S,i), Ψ(S',j)).                (2.6)
The sums are over ORDERED pairs (S,S'), possibly empty. Fully unrolled, Φ(I,n) is the sum over syntax trees D
(lit / close / merge with ordered children) of coupling order n (sum of literal orders, all >= 1), over bijective
labellings ν of the nonliteral nodes by I with each node's label larger than every label below it, of the value
V_{D,ν} obtained with Δ_{ν(e)} at a close and ½ link_{ν(e)}(left, right) at a merge. Ψ is the same with the mark as the
unique literal on the rightmost chain (literal order a >= 0), factor 1 instead of ½ at merges on that chain, the left
child of such a merge evaluated as a bulk tree. Nothing else enters: no symmetry-factor table, no orientation table.

On the Wick side, [η_I] W_{Σ η_k C_k}(e^B) = (Π_{k∈I} Δ_k) e^B: every way of contracting |I| disjoint slot pairs, the pair
named k carrying C_k. Taking log (resp. the ratio) keeps the connected graphs (resp. the component containing the mark).
So Φ(I,n) = Σ over connected labelled Wick graphs of order n with exactly |I| edges, edges named bijectively by I, with
the conventional weight; Ψ likewise for graphs containing the mark. This is INPUT (14a) at the level of the formal
loop sum, and at fixed distinct scales it is INPUT (2) read as densities.

## 3. Matching (2.5)-(2.6) to the actual NOV definitions

### 3.1 Bridge (CHECKED + PROVED)
NOV: `bridging s F H w = scatter w (bridgeTerm s F H)` with `bridgeTerm s F H u v = Σ_{i,j} 2*halfD s m i j q *
(cross (parity j) (degree u) * F m ((i,q)::u)) * H m ((j,-q)::v)`, q = -net u (G/Lines.lean:22-30).
From (2.1) and `scattered`: link_k(F,H)(w) = scatter w (u,v -> Σ_{q,a,b} 2 cross(|a|,|b|) K^{ab}(q) F((a,q)::u) H((b,-q)::v)).
If F is conserved, only q = -net u survives; if F is even, F((a,q)::u) ≠ 0 forces degree u = |a|, so cross(|b|, degree u)
= cross(|a|,|b|). Hence `bridging s F H = link_s(F,H)` for F even and conserved (on conserved words), H arbitrary. The
factor 2*halfD = C is "full shell, one orientation", exactly the 2 in (2.1). The left child is always bulk (even,
conserved) in NOV (`evaluate` merge uses `(evaluate G a h g true)` on the left, G/Diagram.lean:37), so the hypothesis holds
wherever `bridging` is used; the right child may be the mark (not conserved), which (2.1) allows. q is never fixed from the
mark side.

### 3.2 Close (CHECKED at the formal level)
`closeForce` applies `radialClose (halfD 0) z 0` (G/Lines.lean:44-45). Its tensor content is `Wtr`, whose first term is
`trc (U m) x (F m)` (Arts/Tall.lean:14), i.e. Σ_{a,b} ½C^{ab}(x) F((a,x)::(b,-x)::w): the summand of σ(Δ F) at loop momentum x.
With the loop "integral" replaced by the formal sum over the finite group this is exactly Δ_k. The continuum
integration and the dimension split are treated in section 5.

### 3.3 Fees and modes (CHECKED)
`fee true = 1/2`, `fee false = 1` (G/Diagram.lean:29); bulk merges see both ordered pairs (i,j),(j,i) of `shortB`
and every ordered pair (x,y) of child histories, including (x,x) once (`distributeS`, G/Enumeration.lean:12-13): that is
½ Σ over ordered pairs = the ½ link_k(F,F) term of (2.3)/(2.5), including identical subtrees and the diagonal. Marked
merges: `shortM n` = {(i,j): i>=1, j>=0} with bulk left (Dock/Recipes.lean:7; G/Enumeration.lean:23-24), fee 1: the
link_k(F,H) term of (2.4)/(2.6), including a bulk child of order n beside the order-0 mark. `top` gives `pulseX G n`
in bulk mode and `a n` in marked mode (G/Diagram.lean:27-28); `dimTarget` gives 4 or h (line 26).

### 3.4 The multiset is the set of syntax trees, once each (PROVED)
By strong induction on n: `ambient n` (n>=1) = `tower true 4 n` applied to {lit n} ∪ {merge x y : (i,j) ∈ shortB n,
x ∈ ambient i, y ∈ ambient j}. `ladder g k` = {g, close g, ..., close^k g} (G/Ladder.lean:14-17), each once. A syntax
tree is uniquely "maximal close run on top of a base" with base a literal or an ordered merge, and the base's children
and their orders are read off the tree; so every syntax tree of order n whose top run has length <= rankRoom(4,true,n),
and whose subtrees satisfy the same at their own orders, occurs exactly once. Same for `insertions h n` with `shortM`,
right child in `insertions h j`, j < n, and `insertions h 0 = ladder (lit 0) h`.
Missing trees (a run longer than `rankRoom`) vanish: a bulk literal of order d has rank d+2 <= 2d+2 (B1: 3, B2: 4,
section 3.5), a merge has rank r_l + r_r - 2, a close lowers rank by 2, so a bulk history of order n has rank <= 2n+2 and at
most n+1 <= 2n+2 = `rankRoom h true n` closes can act nontrivially. Marked: mark rank k+a <= h (section 3.6) <= 2a+h, so
marked histories have rank <= 2n+h = `rankRoom h false n` (G/Diagram.lean:42). A close on a kernel supported on words of
length < |w|+2 gives 0. So `ambient n` / `insertions h n`, read with values, = all syntax trees of (2.5)/(2.6). (HOLDS;
INPUT §5.1 states the same.)

### 3.5 Vertices and shell (CHECKED)
B1 = `top3 + cape blazeV` = -½ F0·Q + K·[A,c] + ½ c*·[c,c], B2 = `top4` = -¼ Q·Q, `pulseX G n` = B_n for n = 1,2 and 0 otherwise
(Motif/Receipt.lean:13-22; `top3` = -¼Σ(F0·Q + Q·F0) = -½ F0·Q because both factors are even and `Pure.times_comm` applies;
`cape` puts the starred leaf first with phase +1 (vector) and -1 (scalar), Motif/Beat.lean:20, Motif/Channel.lean:13;
`Sc 1 = -½[c,c]`, Motif/Pulp.lean:19; ∂_μ -> multiplication by +i p_μ, Motif/Pulp.lean:10-12; color bracket
[X,Y]^i = f^{jk}_i X^j Y^k, Motif/Matrix.lean:23). This is INPUT (3). With e^{+B} the gauge part is -S_int of
S = ¼∫F^a F^a; the shell (4) integrates to [1-(1+e^{2T}P)e^{-e^{2T}P}] times (Pδ-qq)/P^2 or i q_μ/P (I redid the s-integral:
∫ 2ρ^3 e^{-ρ^2 P} dρ (Pδ-qq) = (Pδ-qq)P^{-2}[1-(1+R^2P)e^{-R^2P}]), the Landau-gauge propagator with a heat-kernel filter.
INPUT §2's substitution K_μ(p) = -i p_μ c̄(p) turns K·[A,c] into -∂_μc̄·[A_μ,c] and the (c,K) line into <c c̄> ∝ 1/P: the
standard Faddeev-Popov Landau-gauge interaction for weight e^{-S}. I checked the signs of this substitution as INPUT states
them; I did not re-derive BRST invariance (not needed for the combinatorial identity).

### 3.6 The mark (CHECKED, with one imported step)
`sectorSeed A h v = linear (A.optics h v)` (G/Leading.lean:12-13), `A = OpenAxis.Plot (portDeck G)` (GraphCoefficients.lean:23),
`Booked.law`: the coupling polynomial lies in `Gallery G k h` = real span of `saint k f σ` with `wage k f = h` and fixed grade k
(Mach/Land.lean:12-14, Mach/Pick.lean:11-13). `saint` is a color average of products of k factors `Pole_leaf`, each an
ordered string of `convoke z a = ∂_a + z[A_a,.]` on `cur z i j = F0_ij + z[A_i,A_j]` (Mach/Mark.lean:14,27; Mach/Plate.lean:18-21;
Motif/Pulp.lean:16-18). Per factor with r jets: order z^b has rank 1+b and momentum degree 1+r-b; so in a product of k factors,
order a has rank k+a and momentum degree h-(k+a) (h = Σ(2+r)). Coefficient uniqueness of polynomials in z (pointwise in
level and word) transfers this to each Box coefficient A_a. So A_a is even (only A legs), ghost number 0, rank k+a <= h,
homogeneous of momentum degree h - d(w). (HOLDS; this is INPUT §2's claim. Imported: that `invoice` is a genuine Box whose
value equals `seed` at every z, which is `priceR` in the release; I did not re-check `Theater.Resume` or `portDeck`.)

### 3.7 Scale placement: relative log lengths and homogeneity (PROVED)
NOV integrates each node over its own log length t <= 0 relative to the parent with the factor
exp(t(vamp z H ℓ + mass w)) F(e^t w), vamp z H ℓ = -H - 2zℓ (G/Sector.lean:16-28, Hem/Choose.lean:4-5, Alps/Easy.lean:11-14),
the children having been integrated with upper bound 0 = the node's own scale, and the shells evaluated at log length 0
(`bridging 0`, `halfD 0`). The Duhamel unrolling of (2.3)-(2.4) in continuous s uses absolute scales with each node's
children integrated up to that node's scale. These agree by scaling covariance: if every shell is shifted by t and
external momenta are multiplied by e^t, a vertex contributes d(w_v) - H_v, a line 4 - d_i - d_j (C_{s+t}(q) =
e^{(4-d_i-d_j)t} C_s(e^t q), checked from (4): AA gives e^{2t}; (c,K) gives e^{t} since d_c + d_K = 3), a loop measure -(4+2z);
Σ_v d(w_v) = d(w) + Σ_e (d_i+d_j), Σ_v H_v = 4(|V|-1) + H, |E| = |V|-1+L, total d(w) - H - 2zL. I recomputed this count;
it requires B_d of momentum degree 4 - d(w) (true for (3)) and A_a of degree h - d(w) (section 3.6). Applied node by node it
maps the relative variables τ_e = s_e - s_parent ∈ (-∞,0) (triangular, unit Jacobian) onto the partial-order region
{s_child < s_parent < T}, and the outer `hikeP z h ℓ y T` (Pearl/Broach.lean:18) is the same shift to upper bound T times
e^{-2zℓy}. (HOLDS; INPUT (13).)

### 3.8 Conclusion of the formal match (PROVED)
Combining 3.1-3.7 with (2.5)-(2.6): Σ_{D ∈ ambient n} Σ_ν V^{NOV}_{D,ν} = Φ(I,n) and Σ_{D ∈ insertions h n} Σ_ν V^{NOV}_{D,ν}
= Ψ(I,n), where V^{NOV}_{D,ν} is NOV's recursion with each `scaleIntegral` replaced by its integrand at the labelled
relative scales and each loop integral by the formal loop sum. With the right sides read as connected labelled Wick sums,
this is the identity INPUT calls (2) (densities on strict chambers) and (14a) (fixed labelled shells), at every finite order,
for arbitrary external words with their order and parities, identical vertices and identical subtrees included, marked
order 0 included, signs included (they are the graded calculus itself; no separate ghost-loop sign enters, see 3.9).
This agrees with INPUT. My derivation does not use INPUT's fibre count 2^{L+j_B}; INPUT's count is consistent with it
(each close: ½ from `halfD` against 2 endpoint orders; each true-mode join: `fee` ½ against 2 component orders).

### 3.9 Ghost cycles and component exchange (PROVED; kernel-checked pieces in section 7)
Inside the graded calculus no sign is put in by hand. Relative to c-first propagators C^{cK}, the permutation sign of a
closed ghost cycle of length a (odd list K_1 c_1 ... K_a c_a after grouping even blocks; pairs (c_j, K_{j+1})) is moving K_1
across 2a-1 odd entries: -1 per closed ghost loop, as in the standard Faddeev-Popov rule. Exchanging the two components of a
bulk bridge (complement split, q -> -q, C^{ji}(-q) = (-1)^{|i||j|}C^{ij}(q)) multiplies the term by
(-1)^{|i||j|+|i||v|+|j||u|+|u||v|} = (-1)^{(|i|+|u|)(|j|+|v|)} = 1 for even children: the two orders of a bulk merge are equal,
so `fee` ½ times two orders is one unordered join. (Both HOLD; same as INPUT §5.2 item 2 and §5.5.)

## 4. Where the compared bare terms sit in the implemented recursion (INPUT §3, equation (5))

(CHECKED + PROVED.) Pages: `Flats = ℕ →₀ (ℂ -> Mob)` (Pearl/Flats.lean:11-12). A literal is `single 0` (G/Diagram.lean:35).
`closeForce` moves page i to i+1 (G/Lines.lean:44-45); `bridgeForce` puts (i,j) on page i+j (lines 34-35);
`integrateShell` integrates page ℓ with `scaleIntegral ℓ H 0 z` (G/Block.lean:16-17); `integrateRen` returns
`X + single 0 W`, W = `selectCT H X` (lines 33-36). By induction the support of a history's pages lies in [0, L(D)], L(D) =
number of closes, and the only term not built from children's pages is W, always on page 0. Hence for L(D) >= 1 the top page
U_D = P_D(L(D)) is built from the children's top pages only, by
  U_merge = scaleIntegral_{L,H}(fee_b • bridging 0 (U_{D1}) (U_{D2})),  U_close = scaleIntegral_{L,H}(radialClose (halfD 0) z 0 (U_{D1})),
provided the top page of a TREE child (L = 0, where W lands on the top page itself) has W = 0. Tree counterterm: for L = 0 the
page-0 integrand is built from literals and `bridging` only, so it does not depend on z; `cutIntegral 0 H 0 cut z` has no tail
and integrand exp(t(-H + mass w)) F(e^t w), independent of z, so X(0) is a constant function of z (whether or not the limit
exists: `limUnder` of a z-independent function is z-independent). `Parade X H 0 0 z` = Σ_ℓ X_ℓ(z) here (t = y = 0 makes
`weight` and `plow` trivial; `sr 0` = id). `paid p` multiplies by z^p; `ruby f i` is the i-th iterated lift-and-slip value
(Pearl/Broach.lean:16, Shine/Pick.lean:12-17, Shine/Heart.lean:11-13), unique because a `Lift` value is the pointwise
limit at 0 of a function holomorphic on a disc (`Hol` includes `DifferentiableAt` at every point, Rock/Claim.lean:13-16).
For z^p·c the first p values are 0 (or `ruby` = 0 if not `Live`), and `Ice (p-i) 0 = 0` (Shine/Purity.lean:10), so W = 0
for every p = `poleBound X`. (5) HOLDS, as INPUT states. So the bare part of a multiset is Σ_D single_{L(D)} U_D and its
scheduled form Σ_D `hikeP z h_b L(D) y T (U_D z)`; it contains no child pole insertion.

Scope remarks (HOLD; INPUT notes the first): (i) this decomposition is per history, before `allPages`; after the multiset sum a
lower page of one history shares its index with another history's top page, so "the bare part" is not a page of the
summed `Flats`. (ii) The counterterm W of a node with L >= 1 is computed from ALL its integrated pages together
(`Parade X h 0 0` sums pages), so lower pages of a parent carry poles of children's full sectors; (5) says nothing about them.

## 5. The loop operation and the continued bare germ (INPUT §§3, 6: (8), (9), (14a), (14), (16))

### 5.1 `radialClose` is the D-dimensional loop integral for radial integrands (PROVED by a different route than INPUT)
From the definitions (G/Lines.lean:37-41, Train/MeasureD.lean:11-13, Arc/Pumps.lean:11-13, Arc/Leaves.lean:12-13, Arc/R1.lean:9,
Rock/Stone.lean:13-15, Charted.lean:50-52):
  radialClose U z 0 F m w = [π^z/((2π)^{4+2z} Γ(z+1))] π^{-m} 2(-½)^{m+1} ∫_0^∞ t^{2z+1} (𝒟^{m+1} R)(t) dt,
  R(t) = ∫_{ℝ^{d_m}} Wtr_{m+1}((x,t); w) dx, 𝒟f(t) = ∫_0^1 f''(ut) du (= f'(t)/t for even smooth f).
This is INPUT (9) (CHECKED). My derivation of what it computes: for R even, smooth, rapidly decaying, and Re(z-m) > 0,
m+1 integrations by parts (boundary terms vanish) give ∫_0^∞ t^{2z+1}(t^{-1}∂_t)^{m+1}R dt = (-2)^{m+1} z(z-1)...(z-m)
∫_0^∞ t^{2(z-m)-1} R dt, so the prefactor becomes 2π^{z-m}/Γ(z-m) = |S^{2(z-m)-1}|: the whole expression is
(2π)^{-D} ∫_{ℝ^{d_m}} dx ∫_{ℝ^{D-d_m}} du (integrand at |u| = t), D = 4+2z. The 𝒟-form converges for Re z > -1 and is the
analytic continuation in z. INPUT obtains the same by evaluating on Gaussians, (16): I checked (16) symbolically:
prefactor × (-2a)^{m+1} × Γ(z+1)/(2a^{z+1}) = (2π)^{-D}(π/a)^{z-m}. Both routes agree (HOLDS).
Trace split (8): `Wtr` at level m+1 = full trace over d_{m+1} axes + 2(z-m-1) × one sampled outside axis at level m+2
(Arts/Tall.lean:12-14, Arts/Meter.lean:14-15, Arts/Step.lean:11). With q = (x,t,0), the vector count is
d_m + 1 + 1 + 2(z-m-1) = D; the sampled outside diagonal of the AA shell is P δ_{μμ}, (K,c)/(c,K) entries vanish there
(q_μ = 0), only AA survives (`L0` has no (anti,anti) or (anti,gauge) entries). (HOLDS.)
Bridges sum only test-space indices (G/Lines.lean:24): an outside AA line is diagonal and each child then has exactly
one outside vector slot, odd under that axis reflection once the child's own loops are integrated; outside ghost lines carry
q_μ = 0. (ARGUED by INPUT §6.1; I agree with the argument; it needs the children integrated, which NOV does.)

### 5.2 (14a), fixed labelled shells (HOLDS at the formal level; continuum version ARGUED)
At fixed distinct scales the formal identity of section 3.8 holds with the formal loop sum replaced by Gaussian integration
in any integer dimension; after removing the common Gaussian factor both sides are polynomials in D (index traces), so they
agree for complex D; and NOV's `radialClose` at fixed scales is that continued Gaussian integral by 5.1 plus the O(D-d_m)
covariance of the integrated children (INPUT §6.1-6.2, induction over levels). I checked the algebra and the
normalizations and wrote the covariance step as follows (PROVED at fixed positive scales).
(a) Integer D = 4+2N >= d_{m+2}. Every leaf tensor is built from Kronecker deltas, momentum components, colour data and,
for the mark, arrays in the first four axes; every child loop is integrated over all of ℝ^D at fixed scales. So each
integrated child is covariant under orthogonal maps R of ℝ^D that fix the test space pointwise (change of variables).
(b) Close: rotate the complement part u of q to the first fresh axis. With q in the first d_{m+1} axes, the AA shell has
outside entries P δ_{μν} (μ,ν outside) and -q_μ q_ν = 0 (μ outside, ν inside); the (c,K_μ) and (K_μ,c) entries are ∝ q_μ = 0
for μ outside. By (a) all D - d_{m+1} = 2(N-m-1) outside diagonal terms are equal. So the full D-trace is the d_{m+1}-trace
plus 2(N-m-1) times one sampled outside diagonal: NOV's `Wtr` at level m+1 (Arts/Tall.lean:14).
(c) Bridge: q = -net u lies in the test space. The outside part of the AA line is Σ_{μ outside} P T^L_μ T^R_μ; reflecting
axis μ fixes all data of an integrated child and flips its one outside index, so T^L_μ = 0 by (a). Ghost lines carry q_μ = 0
outside. So summing test-space indices only (G/Lines.lean:24) loses nothing once the children are integrated, which
NOV does before the parent node. (At the level of unintegrated child loop momenta these terms do not vanish pointwise;
(2) is therefore stated with one common index space, and (14a) is the statement in D dimensions.)
(d) After the common factor (det M)^{-D/2} exp(-Q) of (15) is removed, both sides are polynomials in D (index traces), equal for
all large integers D, hence equal for complex D; the radial functional is evaluated exactly by (16) and its a-derivatives,
the sampled integrand being Σ_j c_j t^{2j} e^{-a t^2} (no t-cross term because old momenta lie in the test space; even in t by
reflection of the u-axis).

### 5.3 (14), the continued bare germ at finite T (ARGUED, not PROVED to the standard of a complete written proof)
What I CHECKED: `scaleIntegral` = limit of ∫_{δ}^{1} u^{β-1} f(u) du + Σ_{j=0}^{H} f_j δ^{β+j}/(β+j), β = -H-2zℓ, f(u) = u^{d(w)}F(uw),
f_j = `Tad F j` = [λ^{j-d(w)}] F(λw) for j >= d(w), 0 otherwise (G/Sector.lean:20-28, Hem/Aryl.lean:11, RayRules.lean:85,
RayLimit.lean:38-41); when f is C^{H+1} at 0 this limit is INPUT's (19), meromorphic for Re z < 1/(2ℓ) with the only pole in
|z| < 1/(2ℓ) at z = 0 (from j = H); no tail for ℓ = 0. I agree with INPUT's continuation logic: on Re z << 0 every node
functional equals the plain integral, so the nested functional equals the absolutely convergent parametric integral of the
fixed-scale Gaussian moments; both continue meromorphically to the common domain Re z < 1/(2L_max).
What is asserted, not proved, in INPUT §6.3-6.4: (a) smoothness on the closed cube of the stripped moment f(u,z,p), with
polynomial bounds on all needed derivatives (from M = I + BᵗB >= I; plausible, and I agree with the mechanism: nested
homogeneity leaves each u_e only in the scaled external momenta of its unit-scale subtree); (b) the interchange of each
parent operation (`bridging`, the x-integral, the 𝒟^{m+1} derivatives under `fderiv`, the t-integral) with the
children's continued functionals; (c) joint Fréchet differentiability in (t, λ) that `chop` needs (`fderiv` returns 0 when
it fails). None of (a)-(c) is written as a proof with constants. I found no error and no counterexample. Label: ARGUED.
Scope (HOLDS, as INPUT states): (14) is a statement at fixed z in a small punctured disc, fixed y and T, for the top pages
only, summed history by history; it does not take z -> 0, does not touch pole pages, does not take T -> ∞.

## 6. Kernel checks (Lean 4.36.0, Mini, own folder; independent formalization)

File: `(SSD)/lean-replay/check-2507/Check2507.lean` (copy: `~/ym4d-lead/check-2507/work/Check2507.lean`),
sha256 61bde04ea18485f16c90e0df30e3b5443c4da035d5b1b675c23b0d93fb00dc7c (same on both machines). Lean core only, no Mathlib,
no `native_decide`, no `sorry`. Run with memory_pressure free = 70% (>= 40% required):
`ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Check2507.lean` ("Lean (version 4.36.0,
arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)"). Log:
`(SSD)/lean-replay/check-2507/lean-run-1.log` (copy in work/). Exit 0. `#print axioms` follows every theorem.
Output verbatim:
```
Fri Dec 18 23:54:30 EST 2026
'C2507.scatter_add' depends on axioms: [propext, Quot.sound]
'C2507.scatter_kprod' depends on axioms: [propext, Quot.sound]
'C2507.bridge_sign' does not depend on any axioms
'C2507.exchange_sign' does not depend on any axioms
'C2507.exchange_even' does not depend on any axioms
'C2507.orientation_sign' does not depend on any axioms
'C2507.exp_second_sign' does not depend on any axioms
'C2507.replicate_odd' depends on axioms: [propext, Quot.sound]
'C2507.ghost_cycle' depends on axioms: [propext, Quot.sound]
'C2507.ghost_inversions_small' does not depend on any axioms
'C2507.bulk_lit_rank' depends on axioms: [propext, Quot.sound]
'C2507.bulk_merge_rank' depends on axioms: [propext, Quot.sound]
'C2507.bulk_close_count' depends on axioms: [propext, Quot.sound]
'C2507.mark_lit_rank' depends on axioms: [propext, Quot.sound]
'C2507.mark_merge_rank' depends on axioms: [propext, Quot.sound]
'C2507.mark_close_count' depends on axioms: [propext, Quot.sound]
'C2507.scaling_count' depends on axioms: [propext, Quot.sound]
'C2507.trace_count' depends on axioms: [propext, Quot.sound]
exit 0
Fri Dec 18 23:54:32 EST 2026
```
What each theorem states (all quantified, except `ghost_inversions_small`):
- `scatter_kprod`: for every word over any letter type with any parity map and all symbols u, v (Int values),
  NOV's `scatter w (fun l r => u l * v r)` equals `kprod w u v`, my transcription of the left-Leibniz product. I compared
  `kprod` with NOV `times` (Koszul.lean:116-118: `times u v (x::w) = times (D x u) v w + times (sign p (p x) u) (D x v) w`,
  `sign p q f l = cross q (degree p l) * f l`, lines 55-57): same recursion. So this is an independent kernel proof of the
  content of NOV's `scattered` (KoszulAllocate.lean:48-52) over Int. `scatter_add` is its linearity lemma.
- `bridge_sign`: cross(|b|, deg u) = cross(|a|,|b|) when deg u = |a| (section 3.1).
- `exchange_sign`, `exchange_even`: the component-exchange ratio (-1)^{|l||r|+|i||j|+|i||r|+|j||l|} = (-1)^{(|i|+|l|)(|j|+|r|)},
  equal to 1 for even children (section 3.9).
- `orientation_sign`: the two orientations of a closed line carry the same sign (section 3.9).
- `exp_second_sign`: the sign in D_y((D_xP)⋄e^P) for even P (equation (2.2)).
- `replicate_odd`, `ghost_cycle`: for every a, 2a+1 odd entries have odd total parity, so moving K_1 to the end of a ghost
  cycle of length a+1 gives -1 (section 3.9). `ghost_inversions_small` (a = 1..6, guide only): the matching list
  [1,2,...,2a-1,0] has 2a-1 inversions.
- `bulk_*`, `mark_*`: the rank and ladder inequalities of section 3.4 (general, omega).
- `scaling_count`: the integer part of the scaling exponent count of section 3.7 (general).
- `trace_count`: d_m + 2 + 2(z-m-1) = 4 + 2z with d_m = 4 + 2m (section 5.1; z is a formal integer here, the identity is
  linear so it holds for complex z).
Not kernel-checked: the analytic statements (section 5), the Box/`priceR` import (3.6), and anything about NOV's own
Lean build (I did not rebuild the release; the release toolchain is v4.32.0 and was not my task).

## 7. Exact finite toy test (a GUIDE, not a proof step)

Script `~/ym4d-lead/check-2507/work/toy_check.py` (my own code; logs `toy_2507.log`, `toy_4242.log`, `toy_mut_*.log` in
the same folder; run with nice, OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, under 1 GB). Exact rational arithmetic.
Model: atoms A (even), c, K (odd), momenta in Z_3 (9 modes); three scale samples with random integer graded-symmetric
covariances (AA symmetric in q -> -q; C^{Kc}(q) = -C^{cK}(-q)); random conserved bulk B1 (AAA, KAc), B2 (AAAA); random
non-conserved mark A0 (AA, Kc), A1 (AAA) with h = 3.
- Left side: a transcription of NOV `ambient`, `insertions`, `shortB`, `shortM`, `ladder`, `rankRoom`, `fee`, `scatter`,
  `bridgeTerm` (2*halfD, cross(parity j, degree u), q = -net u) and `trc` with halfD at a close, every node opened at a
  labelled sample above all labels below it (the formal content of section 3.8). Only histories with exactly E nodes and
  label set {1..E} contribute. Rank pruning is exact (literal degrees; -2 per close; r1+r2-2 per bridge).
- Right side: an independent implementation of Z = Π_k (1 + η_k Δ_k) e^B on a free supercommutative polynomial algebra
  with left derivatives, F = log Z, H = W(A e^B)/Z, then the symbol σ(P)(w) of [g^n η_{1..E}] (degree truncation at
  4 + 2(remaining samples), exact for the tested words).
Results (seed 2507 and seed 4242): bulk orders 1-3 and marked orders 0-2, E = 0..3 labels, all conserved words of
length <= 4 (bulk n <= 2), <= 3 (bulk n = 3) and all words of length <= 3 (mark): "checked 30624 word values; mismatches 0",
"RESULT AGREE" for both seeds. Multiset sizes as transcribed: ambient 1..3 = 5, 182, 16389; insertions 3 0..2 = 4, 126, 10872.
Nonzero agreements occur in every class that can be nonzero (for example bulk n = 2 with 1, 2, 3 labels: 201, 8, 1 nonzero
words; bulk n = 3 with 2, 3 labels: 39, 45; marked n = 1 with 1, 2 labels: 124, 3; marked n = 2 with 2, 3 labels: 19, 24);
the zero classes are those forced by r = n + 2 - 2ℓ (B) and r = n + k - 2ℓ (M).
Sensitivity (adverse tests, seed 2507, same scope): changing one NOV convention on the left side breaks agreement:
`fee true = 1` -> 312 mismatches; dropping cross(parity j, degree u) in `bridgeTerm` -> 325; full shell instead of
halfD at a close -> 146; dropping the `scatter` sign -> 314. So the test sees the fee, the bridge sign, the close
normalization and the shuffle sign. Scope: one finite graded model; it proves nothing about the quantified identity.
A first version of the script without rank pruning was stopped by me after about 12 CPU minutes (peak about 0.7 GB);
it produced no result (its buffered output was lost) and is not used.

## 8. Claim table

INPUT = `LANE/library/plan-S-astra63.md` (438 lines). Verdict: HOLDS / FAILS / OPEN. Label of my basis: PROVED (complete
argument in this file), CHECKED (by me, Claude Opus 5.5, against the cited NOV lines), ARGUED, CITED.

| # | INPUT claim (INPUT lines) | NOV lines | Hypotheses | Verdict | Basis, or first unsupported step |
|---|---|---|---|---|---|
| 1 | Labelled Wick side W_{b,n}: weight ε/(p! Π r_v!), unordered pairs with full shell C, connected, sign inside index sums, densities in s_e <= T (20-41, eq. (1) at 35) | City/Lines.lean:12-17; G/Lines.lean:18-27 | even graded-symmetric C; kernels = derivative symbols; even vertices | HOLDS | PROVED: it is [η_I] of log W(e^B), sec. 2.1-2.2 (½ in Δ cancels the two pair orientations; 1/r_v! from derivative normalization). Standard: Polchinski 1984; Salmhofer 1999; Costello 2011 ch. 2 (CITED as public sources). |
| 2 | Generating functions log W(e^B) and W(A e^B)/W(e^B) (eq. (10) at 174; 161-176) | - | Z = 1 mod g | HOLDS | PROVED (linked-cluster); used directly in sec. 2.2. |
| 3 | H_{b,n} = W_{b,n} on every strict chamber, as densities, every finite order, bulk and one mark (eq. (2) at 44; 42-50) | G/Diagram.lean:26-42; G/Enumeration.lean:12-24; Dock/Recipes.lean:6-7; G/Ladder.lean:14-17; G/Lines.lean:18-45; KoszulAllocate.lean:23-25; Plane.lean:56 | bulk even and conserved; mark even (odd mark also fine, sec. 9); rank bounds; homogeneity only for values under (13) | HOLDS | PROVED by my independent η-recursion (2.5)-(2.6) and secs. 3.1-3.8 (not via INPUT's bijection). Guide: toy sec. 7. |
| 4 | Vertices B1 = -½F0·Q + K·[A,c] + ½c*·[c,c], B2 = -¼Q·Q, others 0 (eq. (3) at 68; 62-70) | Motif/Receipt.lean:13-22; Motif/Pulp.lean:10-24; Motif/Matrix.lean:23; Motif/Beat.lean:20; Motif/Channel.lean:13 | weight e^{+B} | HOLDS | CHECKED (sec. 3.5). |
| 5 | Mark from `Booked`: even, only A legs, rank k+a <= h, degree h-d(w) (72-82) | G/Leading.lean:12-13; Mach/Land.lean:12-14; Mach/Pick.lean:11-13; Mach/Mark.lean:14,17-18,27; Mach/Plate.lean:18-21 | `invoice` value = seed (`priceR`) | HOLDS | CHECKED (sec. 3.6); the `priceR`/`portDeck` import is CITED from the release, not re-checked. |
| 6 | Shell (4) and its integral; Landau-gauge filter (86-93) | City/Lines.lean:12-17 | - | HOLDS | CHECKED; s-integral redone (sec. 3.5). |
| 7 | Faddeev-Popov restriction K_μ(p) = -i p_μ c̄(p), c-first propagator (95-101) | Motif/Receipt.lean, City/Lines.lean | Euclidean weight e^{-S} | HOLDS (as a convention) | CHECKED signs of the substitution; BRST invariance not checked (not needed for the identity). |
| 8 | Page extraction: top page U_D from children's top pages, no pole insertion, tree counterterms vanish (eq. (5) at 116; 105-124) | Pearl/Flats.lean:11-13; G/Diagram.lean:35-38; G/Lines.lean:34-35,44-45; G/Block.lean:16-17,24-25,33-36; G/Sector.lean:16-28; Pearl/Broach.lean:16-18; Shine/Pick.lean:12-17; Shine/Heart.lean:11-13; Shine/Purity.lean:10 | - | HOLDS | PROVED (sec. 4). |
| 9 | Bridge and close formulas (6)-(7) with `scatter`, full shell one orientation, half shell at a close, fees (126-140) | G/Lines.lean:18-45; G/Diagram.lean:29 | left child bulk | HOLDS | CHECKED; bridging = link_Δ on even conserved left child PROVED (sec. 3.1, uses `link_pair_left`, KoszulEdges.lean:46-48, and graded transpose of halfD). |
| 10 | Trace split (8) and `radialClose` formula (9) (141-156) | Arts/Tall.lean:12-14; Arts/Meter.lean:14-15; Arts/Step.lean:11; G/Lines.lean:37-41; Train/MeasureD.lean:11-13; Arc/Pumps.lean:11-13; Arc/Leaves.lean:12-13; Arc/R1.lean:9; Rock/Stone.lean:13-15 | - | HOLDS | CHECKED (sec. 5.1). |
| 11 | Multiset = each syntax tree once; rankRoom padding harmless; r = n+2-2ℓ (B), r = n+k-2ℓ (M) (eq. (11) at 189; 180-191) | G/Enumeration.lean:12-24; G/Ladder.lean:14-17; G/Diagram.lean:40-42 | leaf ranks d+2 (bulk), k+a (mark) | HOLDS | PROVED (sec. 3.4); inequalities kernel-checked (`bulk_*`, `mark_*`). |
| 12 | `scatter` = signed subset sum (12) (195-200) | KoszulAllocate.lean:23-25 | - | HOLDS | PROVED in the equivalent product form: kernel theorem `scatter_kprod` (sec. 6) shows `scatter` gives the left-Leibniz product (NOV `times`); (12) follows by the induction INPUT gives, which I re-read. |
| 13 | Edge reversal and component exchange signs; (-1)^{(|i|+|u|)(|j|+|v|)} = 1 on even children (201-212) | Plane.lean:56-65; City/Lines.lean | even children | HOLDS | PROVED (sec. 3.9); kernel: `exchange_sign`, `exchange_even`, `orientation_sign`. |
| 14 | Inverse with labels, fibre 2^{L+j_B} with weight 2^{-L-j_B}; automorphism factors by orbit counting (214-227) | G/Diagram.lean:29; G/Lines.lean:44-45 | distinct line scales | HOLDS | Consistent with my derivation, which does not use it (each close: ½ vs 2 endpoint orders; each true-mode join: `fee` ½ vs 2 component orders). Orbit-stabilizer step: standard (CITED: Costello 2011 ch. 2). |
| 15 | Relative scales, partial-order regions, node factor e^{τ(d(w)-H-2zL)} F(e^τ w) (eq. (13) at 238; 229-250) | G/Sector.lean:13-28; Alps/Easy.lean:11-14; Hem/Choose.lean:4-5; Pearl/Broach.lean:17-18 | homogeneous leaves and mark | HOLDS | PROVED (sec. 3.7); exponent count kernel-checked (`scaling_count`). |
| 16 | One minus per closed ghost loop; no extra loop minus; single-vertex tadpoles of cubic vertices vanish by antisymmetry of f (252-261) | Motif/Receipt.lean; Motif/Matrix.lean:23 | c-first propagators | HOLDS | PROVED (sec. 3.9); kernel: `ghost_cycle`. f alternating for the orthonormal su(2) basis: CHECKED by hand. |
| 17 | Fixed labelled shells: Σ_{D,ν} V_{D,ν} = Gauss_{D,y}[labelled Wick sum] (eq. (14a) at 324; 281-327) | as rows 9-10 | Gaussian prescription (15) | HOLDS at fixed positive scales | PROVED: formal identity (sec. 3.8), close normalization (16) by an independent integration-by-parts route (sec. 5.1), and the covariance step that equalizes outside diagonals and removes one-outside-slot children at bridges (sec. 5.2 (a)-(d)). |
| 18 | Continued bare germ: Σ_D hikeP(...)(U_D) = W^par at finite T, y, small punctured disc (eq. (14) at 275; 263-371) | G/Sector.lean:20-28; Hem/Aryl.lean:11; RayRules.lean:85; RayLimit.lean:38-41 | as row 17 | OPEN (no counterexample) | CHECKED: NOV's limit + tail = Mellin functional (19) when f is C^{H+1}; continuation logic correct. First unsupported step: INPUT 6.3 (lines 338-352), smoothness on the closed cube of the stripped moment f(u,z,p) with polynomial derivative bounds, asserted without a written estimate; then INPUT 6.4 (lines 364-371), interchange of the x-integral, the `fderiv`-based 𝒟^{m+1} and the t-integral with the child functionals. |
| 19 | (15) Gaussian prescription; (16) close normalization; (17) node powers; (18) M = I + BᵗB >= I; (19) Mellin functional (288-356) | Train/MeasureD.lean; G/Sector.lean | - | (15) HOLDS as definition; (16), (17), (19) HOLD; (18) ARGUED | (15) standard (CITED: Collins 1984; Weinzierl 2201.03593); (16) PROVED twice (sec. 5.1); (17) from (13); (19) CHECKED against NOV. |
| 20 | Second derivation by η-recursion (eq. (20) at 388; 373-398) | KoszulEdges.lean:20-48 | - | HOLDS | PROVED: my sec. 2.2 is a full written version from the NOV definitions. |
| 21 | First missing equality: lower pages of all histories = R^Wick - W^par at T = y = 0 (eq. (21) at 413; 404-415) | G/Block.lean:33-36; Pearl/Flats.lean:13; Graphical/Panels.lean:15-29 | conventional recursive MS with the same lift and heat regulator | OPEN | ARGUED as a statement; I agree it is the next equality after (14) (sec. 10). |
| 22 | Verification record and RESULT (419-438) | - | - | Partly | The RESULT's "PROVED ... including the bare page and its finite-length Gaussian continuation" overstates row 18: (14) is ARGUED, not proved to the written standard. The rest of the RESULT agrees with my check. |

## 9. Coverage of the items the brief lists

- Arbitrary finite order: (2.5)-(2.6) hold for every n and every finite label set I; no truncation in n (PROVED).
- Identical vertices and identical subtrees: `distributeS` keeps every ordered pair of child occurrences, including the
  diagonal (x,x) once; with `fee` ½ this is exactly ½ link_k(F,F), whose diagonal term is the conventional term with two
  copies of the same subtree (PROVED, sec. 3.3). Identical literals: the symbol of B_d already carries the Taylor
  normalization; 1/p! on the Wick side is reproduced by the logarithm (sec. 2.1).
- Automorphisms: the Wick side is labelled; the 1/|Aut| form follows by orbit counting (INPUT 216-227; standard, CITED:
  Costello 2011 ch. 2). Not needed by my derivation.
- Orientation and component fees: half shell at a close against two endpoint orders; full shell for one bridge
  orientation; `fee` ½ against two component orders in true mode; `fee` 1 on the marked chain where the bulk child is
  always left (PROVED, secs. 3.1, 3.3, 3.9; kernel `orientation_sign`, `exchange_even`).
- Marked allocation including degree zero: `shortM n` contains j = 0; `insertions h 0 = ladder (lit 0) h`; a bulk child of
  order n beside the order-0 mark occurs (CHECKED, Dock/Recipes.lean:7, G/Enumeration.lean:23-24); in (2.6) the term
  Ψ(∅,0) = A_0 with all its self-pairings appears (PROVED). A constant mark (rank 0) contributes only on the empty word.
- Rank and ladder bounds: sec. 3.4, kernel-checked inequalities; padding by `rankRoom` only adds zero histories.
- Odd mark (not used by NOV, whose mark is even): the derivation of (2.4) uses only Δ_k(H⋄Z) = link_k(H,Z) + (Δ_kH)⋄Z +
  H⋄Δ_kZ and link_k(H,e^F) = link_k(H,F)⋄e^F, valid for any H; and link_k(H,F) = link_k(F,H) when F is even, because F and
  Δ_kF are then central for ⋄. So (2.6) and the identity also hold for one homogeneous odd mark kept rightmost (PROVED;
  INPUT line 26 says the same).
- Parity signs: the whole computation is in NOV's graded symbol calculus; `scatter` = Koszul product (kernel
  `scatter_kprod`); bridge sign (kernel `bridge_sign`); (2.2) sign (kernel `exp_second_sign`).
- Ghost cycles: one minus per closed ghost loop arises inside the calculus; no extra sign is or should be inserted
  (PROVED, sec. 3.9; kernel `ghost_cycle`).
- External-leg labelling: the identity holds for every ordered word w with arbitrary parities and momenta (bulk at
  Σw = 0, mark at any Σw); order is preserved by `scatter` and prepending (PROVED).
- Scale regions: strict chambers of named edge scales; node-above-descendants partial orders; relative variables with
  unit Jacobian; ties of measure zero; parent-dependent lower bounds (PROVED, sec. 3.7; INPUT 229-250 agrees).

## 10. Before pole insertion; preserved operations; map back to the evaluator

- The identity (2)/(14a)/(14) is about the top pages U_D of each history (sec. 4). These contain no counterterm of any
  node: tree counterterms vanish, and loop counterterms live on page 0 (PROVED, sec. 4). So it applies strictly before pole
  insertion.
- Operations that preserve it: summation over the multiset with multiplicity; the outer `hikeP z h_b L(D) y T`
  (Pearl/Broach.lean:18), which is the same rescaling and loop weight e^{-2zLy} on both sides; evaluation at any test level m
  and any word w (PROVED/CHECKED).
- Operations that do not act on it separately: `allPages` (G/Ladder.lean:22) adds pages of all histories by index, so the
  top-page sum is not a page of `Diagram.bulk`/`sectorMark` (G/Leading.lean:10-11); `Parade` (Pearl/Flats.lean:13) then mixes
  top and lower pages with the same weight function; `selectCT` of a node uses all its pages (G/Block.lean:24-25);
  `regularPart` (z -> 0 through nonzero values, Graphical/PricePin.lean:13) is applied to the whole schedule, and the top
  pages alone have poles; `irRemoved` (T -> ∞, Graphical/Panels.lean:27) is a limit of the renormalized total. None of
  these steps is covered by (14).
- Map back (CHECKED): `graphCorrelation` (GraphCoefficients.lean:43-49) -> `msbarCorrelationForm` (lines 19-33), with
  vertex polynomials `OpenAxis.Plot (portDeck G)`, insertion labels, `msbarLogScale` = log 1 + (γ_E - log 4π)/2 (line 25) ->
  `fullGraph` = `bouquet (irRemoved ...)` (Panels.lean:29) -> `irRemoved` = lim_{t->∞} `regularPart`(`clusters` s k) t at level
  0 on the empty word (Panels.lean:27) -> for |s| = 1, `clusters` = `single` = `singleSchedule` = `Parade (sectorMark h seed k)`
  (ManyRoot.lean:33-37, Panels.lean:19-23). So at the stated scope (one insertion) the evaluator reads only `insertions h n`,
  bulk entering as left children of merges; the identity covers its top pages at finite T and y, any word and level, in
  particular the empty word at level 0 that the evaluator uses. For |s| >= 2 the evaluator uses `closeM`, `touchPair`,
  `groupedTree` with `bulkSchedule` (ManyRoot.lean:24-35, Panels.lean:15,25): outside (S) and not covered.

## 11. Discrepancies and conventions

No discrepancy was found, by INPUT or by me, so the brief's discrepancy protocol has no case to apply to. Conventions
that are shared by construction, not proved scheme-independent: the fixed first-four-axis lift of the mark at higher
levels; D-dimensional internal traces with test-space external indices; the heat-kernel shell (4) with upper length T;
the loop weight e^{-2zy}; the c-first ghost line convention with K_μ = -i p_μ c̄. A change of any of these is a change of
scheme or operator basis, not a surviving physical discrepancy of (S); whether different lifts differ by evanescent,
BRST-exact or equation-of-motion operators is not addressed here (OPEN, outside (S)).

## 12. What remains open in (S)

1. First unproved step of the chain: the analytic part of (14). INPUT 6.3 (lines 338-352) asserts, without a written
   estimate, that the stripped Gaussian moment f(u,z,p) is smooth on the closed cube with polynomial derivative bounds,
   locally uniformly in z; INPUT 6.4 (lines 364-371) then interchanges the x-integral, the `fderiv`-based 𝒟^{m+1} and the
   t-integral of `radialClose` with the child functionals. I agree with the mechanism (M = I + BᵗB >= I; each ratio
   occurs only in scaled momenta of its subtree) and found no counterexample, but this is ARGUED, not PROVED.
2. First missing equality (as an identity with no argument): (21), INPUT 413: the lower pages of all histories (every term
   with at least one node counterterm) against conventional recursive minimal subtraction minus W^par, at T = y = 0 with
   the same lift and heat regulator. Equivalently, the full scheduled NOV sum at T = y = 0 equals R^Wick. The NOV
   counterterm of a node is minus the principal part of the node's whole integrated sector, placed on page 0 and rescaled
   with ℓ = 0 (G/Block.lean:24-36); matching this per-history, scale-ordered subtraction to the Zimmermann forest formula
   (overlapping subgraphs) is the content. Relevant public literature on flow-equation versus BPHZ renormalization:
   Keller-Kopper-Salmhofer 1992; Salmhofer 1999.
3. After (21): the z -> 0 finite part (`regularPart`), the T -> ∞ limit (`irRemoved`), finite field and coupling
   calibration (`msbarLogScale`, normalization of `portDeck`), the multi-insertion recursion (`closeM`, `touchPair`,
   `groupedTree`), `bouquet`, and OPE conversion. All OPEN; none is addressed by INPUT or by me.
4. Unverified imported premises: the release's `priceR` (invoice value = seed) and the `Booked` structure of
   `OpenAxis.Plot (portDeck G)`; the release's own Lean build (toolchain v4.32.0; I did not rebuild it; my kernel checks
   are standalone and do not replay the release); INPUT's citation of NOV `ScaleForest/Glue.lean:54-101,143-153` (not
   load-bearing, not checked); equation numbers in INPUT's external citations (not checked).

## 13. Public sources named

J. Polchinski, "Renormalization and effective Lagrangians", Nucl. Phys. B231 (1984) 269. D. Brydges and T. Kennedy,
"Mayer expansions and the Hamilton-Jacobi equation", J. Stat. Phys. 48 (1987) 19. M. Salmhofer, "Renormalization: An
Introduction", Springer (1999). K. Costello, "Renormalization and Effective Field Theory", AMS (2011), ch. 2.
G. Keller, C. Kopper and M. Salmhofer, "Perturbative renormalization and effective Lagrangians in φ⁴_4", Helv. Phys.
Acta 65 (1992) 32. J. Feldman, H. Knörrer and E. Trubowitz, "Fermionic Functional Integrals and the Renormalization Group",
CRM Monograph Series, AMS (2002) (Grassmann Gaussian conventions). J. Collins, "Renormalization", Cambridge (1984) (dimensional
regularization and minimal subtraction). S. Weinzierl, "Feynman Integrals", arXiv:2201.03593 (Gaussian normalization). I used
these for conventions only; no step above depends on a citation, and I did not verify equation numbers.

## 14. Result

RESULT: PROVED, by an independent η-flow (Polchinski/Duhamel) derivation written from the NOV definitions, that at every finite order the November bulk (`ambient n`) and single-insertion (`insertions h n`) histories, opened at labelled scales, reproduce the conventional connected labelled Wick expansion of log W(e^B) and W(A e^B)/W(e^B) for the same SU(2) Landau-gauge vertices and `Booked` mark (multiplicities, identical vertices and subtrees, fees, orientations, Koszul and ghost-loop signs, rank padding, marked order zero, labelled external words, scale chambers), and that NOV's top (no-counterterm) pages at fixed labelled shells equal the D = 4+2z Gaussian integrals with the shared first-four-axis lift (INPUT (1)-(13), (14a), (16), (17), (19), (20) HOLD; sign, rank and scaling facts kernel-checked in Lean 4.36.0 with axioms at most [propext, Quot.sound]); nothing FAILED and no discrepancy was found (exact toy guide: 30624 values agree for two seeds, and four single-convention mutations are detected); first unproved step: the closed-cube smoothness and interchange estimates of INPUT §6.3-6.4 (lines 338-371) behind the continued bare germ (14), which INPUT labels PROVED but which is only ARGUED; first missing equality after it: (21), the pole-inserted lower pages against conventional recursive minimal-subtraction forests at T = y = 0, then z -> 0, T -> ∞, calibration, multi-insertion and OPE (all open; the imported `priceR`/`portDeck` premise was not re-checked).
