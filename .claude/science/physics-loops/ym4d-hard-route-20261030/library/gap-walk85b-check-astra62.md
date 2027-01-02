# Repo search

Row 2181. Codex cross-provider check of Claude Fable 5.2's row 2180 at `aae04c65d`. Research text only.

Searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` for `walk85b`, `rateNeeded`, `808825368`, `piece budget`, `pieceDensity1`, minimal zero-mark blocks, excess-visit density, corner growth, walk tables below the pole and interpolation in fugacity. Those searches returned no lines. A follow-up on the three nearest files identified in row 2178 found:

- `docs/GAUGE_WILSON_SPATIAL_LOOP_AREA_SUPPRESSION_BOUNDED_THEOREM_NOTE_2026-09-07.md`, lines 69–74 (all five refs), obtains a pinned bound $e^{|\gamma_0|/2}$ from small activities with $ce\varepsilon\le1/4$. This is a different activity estimate. `research/ym4d/library/out-pi.md`, main lines 326–336 (also on PR 10141), bounds the starting-tile walk sum by $4/3$ at one fixed tile size. Its walks price a propagator.
- `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md`, PR 10133 lines 208–229, gives $a_j=I_{2j+1}/I_1$. Its O-KP test leaves its counting input open. In the Sussman–Alpoge outline, `YM4_sketch_500.tex` lines 1153–1157 and 1271–1284 assume the activity bound for the rooted-tree argument. The locators are `library/sa-index/chunk-01.md` and `obligations.md`. Neither source supplies the excess-visit estimate.

In the pinned lane, `library/gap-walk85b-fable.md` is the candidate. `library/gap-walk85-fable.md` §3 and `library/gap-walk85-check-astra62.md` item 4 give the conditional $2087/10^4$ floor. `library/gap-e85-repair-astra62.md` and `library/gap-e85-check-opus.md` items 8–9 give the three sectors at $21/100$ and the pole of the first-return estimate at $17/20$. Row 2167, `library/gap-inner-repair-fable.md` line 58, uses Hölder over six colour pairs. The target-specific prior file is absent, the November 8 repo-search digest concerns earlier RG obligations, and no matching owner appeared in `library/open-registry.md`. FINISH assigns this check to 2181 and the repair to 2182.

## 1. Lemma H — HOLDS

Let $I\subseteq\{1,2,\ldots\}$, $F_I(t)=\sum_{n\in I}N_nt^n$, with the **same nonnegative coefficients** at every fugacity. They may be real weights. If $0<x_0<w<z$, $0\le\theta\le1$ and $w\le x_0^\theta z^{1-\theta}$, then

$$F_I(w)\le F_I(x_0)^\theta F_I(z)^{1-\theta}.$$

For $0<\theta<1$, bound $N_nw^n$ by $(N_nx_0^n)^\theta(N_nz^n)^{1-\theta}$ and apply Hölder to a finite truncation with exponents $1/\theta$ and $1/(1-\theta)$. Increasing truncations give the asserted sum. A finite price requires finite endpoint bounds on this same weighted class. Zero coefficients contribute zero. At $\theta=0$ use monotonicity directly, including for the empty class. At $\theta=1$ the premise would require $w\le x_0$. The two endpoint estimates can come from different counting methods if each bounds $F_I$ at its own argument. In particular, a count of face sets at $z$ needs a weight comparison before it can bound a sum over walk multisets.

## 2. H-a, cube room — HOLDS

Each of the twelve elementary cubes through a link has fundamental weight of magnitude $4r^6$ (row 2165, `library/gap-inner-astra62.md`, lines 19–24). Each uses at most twelve retained links, and $r=I_2(|\beta|)/I_1(|\beta|)\le |\beta|/4\le17/80$ at nonzero coupling, with $r(0)=0$ by continuity. For $a=1/200$, $e^{12a}\le1+12a+(12a)^2$ by the exponential series. The upper bound on this rooted sub-sum leaves slack

$$a-48(17/80)^6(1+12/200+36/10^4)=12254612087/40960000000000>0.$$

Thus the twelve fundamental terms fit the trial price $a|E'|$ in the per-link test. Higher labels on the same support, larger supports and the full KP sum still require bounds. Even failure of this *upper* estimate would require a lower bound before it could give a K1.

## 3. H-c — the obstruction HOLDS at $D\ge K/13$

Write $K>0$ for strands, $m\ge1$ for walks and $D$ for excess selected visits. Row 2178's comparison for $D>0$ requires $4^m(4t_0/\delta^2)^D\le(\eta u_0/x)^K$. With $0<\eta\le1$, $t_0\ge1$, $0<\delta\le1$ and $x>0$, multiplication by $x^K$ gives

$$4^D x^K\le4^m(4t_0/\delta^2)^D x^K\le(\eta u_0)^K\le u_0^K.$$

At $u_0=228/1000$ and $x\ge2063/10^4$, `pieceDensity1` gives $4x^{13}>u_0^{13}$. If $13D\ge K$, then $(4^D x^K)^{13}\ge(4x^{13})^K>u_0^{13K}$. This contradicts the budget, including at equality in the density test.

**Why $\delta\le1$.** Row 2178 knows only an upper bound $h_0\le2D$ on the number of pieces. Its substitution $\delta^{h_0}\ge\delta^{2D}$ works throughout that range for $0<\delta\le1$ and reverses for $\delta>1$ when $h_0<2D$. Its actual tree certificate also requires $\delta(6z+6z^2)\le B<1$ at $z=23/100$, which itself forces $\delta<1$. The restriction belongs to this encoding and comparison. The extra Lean test for $\delta\le1/65$ is conditional and unnecessary here.

**How far $u_0$ can move.** For $D\ge K/13$, the relaxed necessary condition is $u_0\ge 4^{1/13}x$. With the current tree estimate even a retuned $0<B<1$ requires $u_0(1-B)^{-4}\le23/100$. At the charged floor, $(23/100)/(2087/10^4)=2300/2087<10/9$ and $10^{13}<4\cdot9^{13}$. Thus even $u_0=23/100$ falls short. This extension uses the *charged* floor. For the printed $u_0=228/1000$, even $(228/1000)/(2040/9889)<10/9$ suffices. A higher $u_0$ with its own proved summable piece bound could escape this numerical contradiction. It would still have to pay $4^m$, $t_0$, $\delta$ and $\eta$ in the full budget.

**FAILS as a separate statement.** Row 2180 says $\delta=1/2000$ makes the budget fail already at $D\ge K/4096$. Row 2178 proves it *passes* up to and including equality when $18m<K$ at $x=21/100$. It can pass even above equality as a scalar inequality. Take $(m,D,K)=(1,4,16000)$, $t_0=25/24$, $\eta=999/1000$ and the printed $u_0,\delta,x$. The left side is less than $2^{98}$ since $4t_0/\delta^2<2^{24}$. The right side exceeds $2^{1000}$ since $\eta u_0/x>17/16$ and $(17/16)^{16}>2$ by the binomial formula. This is a counterexample to the asserted budget cutoff. It makes no claim about the existence of a block with that profile.

## 4. The $2087/10^4$ floor — HOLDS under the row 2177 charge

At $|\beta|=17/20$, let $R=6|\beta|/(24+\beta^2)=2040/9889\le r$. Row 2177 item 4 assumes **all three** inequalities $x\ge r e^{\kappa c}$, $\kappa\ge19/6$ and $c\ge48x^6$. They give $x\ge r\ge R$ and

$$x\ge R(1+\kappa c)\ge R(1+152R^6)>2087/10^4.$$

Equality in either charge lower bound is allowed. The last rational comparison is row 2176's `rateNeeded`. Row 2180's `rLoWindow` alone gives only $R>2062/10^4$ and in fact $R<2063/10^4$. The target allows a free KP weight and alternative activity representations. It supplies none of the three inequalities as a universal charge rule. In particular H-b's class-1 exponent $17c/10$ does not meet $\kappa\ge19/6$.

## 5. K3 — HOLDS for the stated estimates, with scope narrowed

At $17/20$, the walk tables give a low-fugacity bound below their pole. With row 2177's charge, the desired trial point lies above $2087/10^4$. Direct use of the current corner/area estimate or interpolation needs a bound on the same branched blocks at or above the trial point. Row 2178 extends its minimal-binary-cycle estimate to those blocks by the piece budget. Item 3 shows exactly where that extension fails. Hölder cannot supply a missing endpoint estimate.

Row 2178's residual sum runs over minimal zero-mark blocks through a fixed retained link, each unrooted multiset counted once, with $K>15000$ in its stated allocation. At $x=21/100$ its target-visit estimate already pays $18m+25D/4\ge K$. The obstructed part of the residual therefore has **both** $D\ge K/13$ and $18m+25D/4<K$ (hence $D/K<4/25$). With the global visit factor the latter test is $18m+6D<K$. For $K/4096<D<K/13$, one must test the actual budget or another sector estimate. Neither boundary establishes that an admissible block exists at every density.

K3 excludes paying the **whole** $17/20$ tail from the walk tables below the pole and the $23/100$ corner bound using this piece comparison, with or without fugacity interpolation. The failed inequality is sufficient for an upper bound. It gives no lower bound on the residual mass. Other encodings of excess visits, a joint marked-block count, other charges and other activity systems remain open. Under FINISH rule 13(g) this is a proof-style obstruction eligible for repair. Full rooted KP through $808825368/10^9$ is the endpoint from rows 2178–2179.

## 6. H-b — HOLDS as a GUIDE label

The note and `ym4d-walk85b/interp.out` label the floating-point direction as GUIDE. The iteration reports a pass at $3\cdot10^{-4}$ and a fail at $5\cdot10^{-4}$. The threshold bracket has GUIDE status only.

## Arithmetic and trusted base

I compared all six statements in `ym4d-walk85b/Interp85.lean` to §4 of the note. `holderExp` and `holderExp7` clear denominators in the two geometric-mean tests ($2090/10^4$ at $17/25$ and $2083/10^4$ at $7/10$). `cubeRoom` clears the cube inequality above. `rLoWindow` checks the identity for $R$ and $2062/10^4<R<23/100$. `pieceDensity` checks $4\cdot65^2(2063/10^4)^6>u_0^6$ and `pieceDensity1` checks $4(2063/10^4)^{13}>u_0^{13}$. All six match.

The existing `ym4d-walk85b/lean.out` reports exit zero and no axioms for all six. Its trusted base is the Lean 4.36.0 kernel reducing closed natural-number propositions by ordinary `decide`. I read the receipt and skipped a new Lean run as requested. The Hölder proof, the block/charge implications and the interpretation of the cube terms are written arguments. The independent [exact-fraction script](../ym4d-walk85b-check/check.py) reproduces the arithmetic, including the lower-density correction, in its [output](../ym4d-walk85b-check/check.out). That run adds no formal proof premise.

VERDICT: K3 narrowed for the 17/20 walk tables below the pole plus 23/100 corner growth with row 2178's piece budget and row 2177's charge, with or without fugacity interpolation; K1 none; new endpoint none
