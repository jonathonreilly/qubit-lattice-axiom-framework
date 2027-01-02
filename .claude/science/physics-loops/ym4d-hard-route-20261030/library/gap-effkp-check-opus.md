# Row 2197: check of row 2194 (gap-effkp-astra62)

Checker: Claude Opus 5.5, this session. Read in full: `library/gap-effkp-astra62.md`, `ym4d-effkp/`
(Falsifier.lean, Prices.lean, replay.sh, kernel-receipt.txt), and the inputs it leans on: row 2159
(`gap-forest-astra62.md`), row 2165 (`gap-inner-astra62.md`), row 2186 (`gap-walk85c-repair-astra62.md`),
row 2187's check (`gap-walk85c-repair-check-opus.md`), row 2182 lines 100–160 (cube-saving count).
Lean was not run (the lead replayed it; I read the receipt). Scratch scripts: `effkp_check.py`, `oneface.py`
in this directory.

## Summary

I redid every new step of the proof. Each one holds as a written argument, given the inherited inputs.
I found no counterexample (K1), no invalid step (K2) and no failed price (K3). The errors are wording or
loose statements. None changes a bound. The class description is accurate. The description of the first
open step is formally accurate but understates its size; see §9.

## 1. Representation and the forest gauge: HOLDS

- $|e^{K}-1|\le|K|e^{|K|}<2|K|$ for $|K|\le1/2$, so $\|F_X\|\le2\epsilon e^{-\kappa n_X}$.
- The whole integrand at fixed labels is gauge invariant, so the conditional Haar change of variables of row 2159
  applies to it. Each factor reads only its retained links. A gauge-invariant function of forest links only is
  constant (a forest can be gauged to 1), so extraction is valid. Components with disjoint retained footprints
  factorize, giving the hard-core gas with retained-link incompatibility.
- Constant extracted factors $1+z_X(e^{K_X}-1)$ are nonzero since $|e^{K}-1|<1$.

## 2. Haar contractions at a bounded insertion: HOLDS

- Singly occupied links outside $D$ vanish by Schur orthogonality ($h_p$ has no trivial character). The central
  element $-1$ on a link outside $D$ forces even total incidence. Both are statements about the actual integral,
  made before taking suprema of $F_X$. Correct.
- Bounding: $|\int G\prod F_X|\le\prod\|F_X\|\cdot\sup|\mathbb E_{\rm sel\ ext}[G]|$, with complementary and
  selected-$D$ matrices held fixed. Correct.
- Open chains: each open path gives one chain on each of the two index sides. A fixed $D$-matrix joins, slot by
  slot, a row end of one side to a column end of the other. Every closed trace through the boundary uses at least
  one chain of each side, so there are at most $d$ of them. With the projector's missing $2^{-d}$ this gives the
  factor $4^d$, and with $t_0^d$ the stated $(4t_0)^d\le8^d$.
- $\sum_{v\notin D}s_v=N-d$ and $n_{\rm ext}\le F$ give $N-F\le d+\sum_{s_v>0}(s_v-1)$. Correct.
- Test (`oneface.py`): one face, both selected sides in $D$, $\sup_{\|F\|\le1}|b_k\int\chi_kF|=d_kr_k\int|\chi_k|$
  against the note's $(4t_0r)^k/k!$, for $k=1..6$ at $\beta=0.7,0.8,\beta_*$. All pass. At $k=1$ the bound is
  tight up to $t_0$ ($4r$ against $4t_0r$). Two faces through one exterior selected link: actual
  $4r^2\int|\chi_1|/2=1.70r^2$, bound $4t_0r^2$. Pass.

## 3. Open-path prices: HOLDS

- $r(z)\le z/(4+z^2/(6+z^2/8))$ follows from $I_1/I_2=4/z+I_3/I_2$ and $I_4/I_3\le z/8$. Correct.
- Exact Bessel values (series, `effkp_check.py`): $r e^Y=0.173332\le0.174$, $0.196915\le0.197$,
  $0.2006502387\le0.20065024$ (inherited margin about $10^{-9}$). $Y=0.0104320$.
- $A,B$: $64.25\le65$, $494.2\le500$; $630.4\le631$, $42027\le42100$. At $\beta_*$: $t=0.994499$,
  $48xt^{-20}=10.75<12$, $5xt=0.99773<0.998$, so $A=6000$, $B=3\cdot10^6$.
- Reuse of row 2186's pending-return row bound for open paths is valid. An admissible path never revisits its
  start internally (internal vertices avoid selected $D$), $g(1)=1$, and $g$ is nonincreasing on $s\ge1$, so
  the unrestricted visit-weighted row sum dominates. Using $\ell-3$ transitions and weakening to $(\ell-20)_+$
  is conservative.

## 4. Stars and η, equation (1)/(3): HOLDS

- Star mass $e^{mA}$, length moment $mBe^{mA}$, footprint $\le m+4\sum\ell$, toggles $2^m\le e^m$, loss $e^m$:
  this gives (3) exactly.
- Averaging: even-vector translations preserve all link colours, the orbit of a link has size $V/16$, and the
  envelope does not depend on the forest or the couplings. So the per-link star sum is at most
  $(16/V)\sum_\sigma w(\sigma)|{\rm fp}(\sigma)|$. Correct.
- Animal count: I rederived it. A depth-first traversal is a closed walk of $2(n-1)$ moves on the cell graph
  (the back-steps are moves to a neighbour). Each cell has at most $4\cdot32=128$ neighbours, counting itself,
  so $10V\cdot128^{2(n-1)}$. I could not open the cited PR 10141 file; the ref is absent from the local clone.
- $\eta=1280(1+4B)\epsilon u/(1-16384u)^2$ follows exactly. At the three examples $\eta=4.8\cdot10^{-38}$,
  $4.0\cdot10^{-36}$, $2.9\cdot10^{-34}$.

## 5. Mixed blocks, equation (4): HOLDS

- Toggles make the total mark zero. Minimality forces nonzero marks on the ordinary walks of a nonsingleton
  block. The parity-chasing choice exists. Each ordinary choice is at most $2U$ and each star choice at most
  $\eta$, and the mark of an object lies in its footprint. Correct.
- $1-2U>1/11$: discarding the nonnegative terms of row 2186's $P$ is valid ($C,J\ge0$, $4x^4>32x^6$), and the
  refunds are at most $40x^8+3728x^{12}$. Row 2187 gives $2U=0.2386$, far inside.
- $D_{\rm mix}<32^2\cdot10^{-14}<10^{-10}$, $\rho P+\delta\le\rho c$, $P+\delta<c-b$: correct.

## 6. Exploration and the footprint inequality (6): HOLDS

- A selected link with no known visit can enter a footprint only as a link of some $D_X$ or as a path end. Both
  lie in $D$. Closed-walk and path-interior selected sides are visited nodes. So there are at most $|D|$
  exceptional pops, and the choice needs no look-ahead. Correct.
- Padding: every singly occupied link of $S$ lies in $D$, so $\bar S$ has at least two distinct faces at every
  occupied link. Row 2182's count (lines 125–139) uses only this property, the base-forest cube geometry
  ($n_C=6\Rightarrow p_C\le10$) and $d\ge2$. A cube holds at most two faces at a link, so the
  inclusion–exclusion $4d-p_e$ is exact. Row 2159's bound $F_{\rm good}\ge3F/5$ also uses only these
  geometric facts.
- With new links placed last, $J(\bar E)\le J(E)+12w_u|\bar E\setminus E|$. Coefficient signs: $4.44\cdot10^{-3}$
  and $5.30\cdot10^{-3}$. $6Y+144w_u+c=0.140<1$. So (6) holds.
- (6) then gives (7) with the standard exploration normalization. (2) follows from (7) by the one-copy cube
  subtraction (each cube term is at least $h$). Monotone transfer to extensions holds since
  $c-b-12h=0.00161>0$.

## 7. Clustering (8): HOLDS

Probe insertions have norm at most $e^{-\kappa_0n}$. With $\kappa_0-1$ and three labels, the star sum is below
$10^{-14}$. The cluster's physical link union is vertex-connected. Its link count is at most
$24|E_Q|+4\sum n_X$, which gives the extra exponent $bR/24$. Cauchy extraction of the $z_1z_2$ coefficient and
the pinned bound with (7) at a retained link of the first carrier give (8). The rate is
$b/24=7.1\cdot10^{-12}$ per lattice spacing.

## 8. Lean files (read, not run)

The nine statements match their uses in the note: padding signs, the residual inputs for $1-2U>1/11$, the open
fugacities, the short and endpoint arms, the mixed allowance, and the cell and example arithmetic. The receipt
shows the nine axiom lines as described and peak RSS 0.41 GB. `Falsifier.oneFace` is bare rational
arithmetic. It does not check Haar moments. The inherited $P+b+10^{-9}<c$ and the Bessel certificate are row
2186's, and row 2187 found HOLDS for them.

## 9. Class description and first open step

The class statement is accurate. It requires full-group sup norms, connected carriers that are charged, and
exact Wilson heads with $|\beta_p|\le\beta_0$. It excludes small-field-only bounds, logarithms of sums over
correlated histories, and field-dependent cutoffs.

The first-open-step sentence is accurate as a formal requirement. It understates the distance:

- The per-cell tolerance is intrinsic to the proof. Condition (1) needs $\kappa>4(A+2)+\ln16384$, that is
  $277.7$, $2541.7$ and $24017.7$ at the three couplings. For **any** admissible $(\epsilon,\kappa)$ the
  single-cell tolerance $\epsilon e^{-\kappa}$ is at most about $10^{-136.8}$, $10^{-1122}$ and $10^{-10451}$.
  At the example points it is $10^{-160}$, $10^{-1143}$ and $10^{-10470}$.
- So the head must be fundamental Wilson. Any higher-character single-plaquette term above those sizes is
  outside the class. Blocking maps generically produce such terms, and the note does not say this.
- "Head in range" means $|\beta_p|\le0.816$, which is strong coupling. Entry therefore contains the whole
  weak-to-strong crossover. It is not a technical entry lemma.

The note's "(1/2)e^{-κ}" remark is correct but should be stated with these magnitudes.

## Errors and loose statements (none changes a bound)

1. Auxiliary form (line 34): it does not restate that $F_X$ must be gauge invariant and read only $D_X$. The
   forest-gauge step needs both.
2. Open paths (line 108): "keeping both ends in the internal-junction list" suggests a saving at the ends. The
   ends are $D$-nodes with no visit factor. The bound is still valid (see §3).
3. RESULT says "arbitrary signed real heads". It needs $|\beta_p|\le\beta_0$ of a chosen table row, and region
   (1) needs that row's $A,B$. The body states this; the RESULT leaves it implicit.
4. Falsifier.lean is described as checking "the rational coefficients of the marked Haar test". It checks only
   scalar products ($2\cdot2\cdot\frac14=1$), not the Haar moment.
5. The PR 10141 animal-count citation could not be checked here (ref absent locally). The lemma is standard and
   is rederived in §4.

## Not checked

The inherited inputs, cited and not redone: row 2116's projector formula; row 2159's hole placement and forest
identity; row 2165's majorant and $2U$ convention; row 2182's cube-count scalar cases; row 2186's tables and
prices (checked by row 2187). Also not checked: the Bałaban, Dimock and Sussman–Alpoge citations in "What a weak
step hands over", and the repo-search paragraph.

VERDICT: HOLDS — every new step (open contraction, path prices, stars and η, mixed blocks, padding, exploration, clustering) rederives and the numbers check; errors are wording only; the first open step is formally accurate but the class tolerates only ≈10^-137 (7/10) per cell, so entry contains the whole crossover.
