# RC303. Conditional replication on a common Wilson interval

30 December 2026 UTC. Continued [the OpenAI](reading-openai.md) and [the separate Alpöge](reading-alpoge.md) readings and the common-mask test of [round 298](sources298.md). Working proof using [HF303 §§1–2](feature303.md), [exact checks](sources303.py). No arithmetic assertion is a premise.

## 1. What survives one conditioning

Fix the two endpoints $X,Y$ of the ordinary open-frame kinetic crossing of HF303. For every active replica at incidence strengths $b_e$ sample its Gaussian array under $L_X L_Y/K_b$, so each vector has mean $\sqrt{b_e}(X_e+Y_e)$ and covariance identity. Use independent arrays between replicas and marks. For inactive factors use one. On an active copy set
$$
 S=(1+tD_X)(1-tD_Y),\quad D_X=(F(X)-G_X)/2,\quad
 D_Y=(F(Y)-G_Y)/2,\qquad t=a_\alpha/N_\alpha .
$$
Use the **same** array for both corrections. The conditional product $\mathcal W$ of all these $S$ has mean the ratio of the modified cross Gram to the original kinetic factor at these ends. In the notation of HF303, with $J=\sum_\alpha d_\alpha a_\alpha^2$,
$$
 \boxed{\quad
 |\log E[\mathcal W\mid X,Y]-(H(X)-H(Y))|\le C_A J,\qquad
 \frac{E[\mathcal W^2\mid X,Y]}{E[\mathcal W\mid X,Y]^2}
        \le \exp(C_A J).\quad}                                        \tag{1}
$$

Indeed $E S=1+t(F(X)-F(Y))+O_A(t^2)$ with a positive lower of $1/2$ for small $|t|$. The conditional fourth moments of the $D$ are bounded by the HF303 radial argument with each $k$ replaced in the moment bound by $2k$, multiplying the degree budget by at most four. Thus $\operatorname{Var}S\le C_A t^2$. Multiply the conditional ratios, remembering $N_\alpha t^2=a_\alpha^2/N_\alpha\le2d_\alpha a_\alpha^2$. Inactive copies have $|t|>c_A$ and pay $2|t|\le2t^2/c_A$ in the first comparison. Samples may be signed.

At $j$ steps with the entire Wilson path given, take separate arrays per step. The log bias relative to the telescoping exponent and log relative second moment are each at most $C_A jJ$. Thus $\max(1,\lceil(\exp(C_A jJ)-1)/(\eta\delta^2)\rceil)$ independent conditional products suffice for relative error $\delta$ on their conditional mean with failure at most $\eta$, by Chebyshev. Each product uses $j\sum_\alpha N_\alpha|\alpha|$ independent standard four-vectors before skipping inactive factors, where $|\alpha|$ counts its links. This does **not** purchase independent Wilson paths, integrate the fixed endpoints or certify a relative approximation to the telescoping exponential when $jJ$ is large. For the spatial mean of HF303 (2) tilted by $t$ the budget is $j d t^2/V$.

For one degree-one real coordinate $F(X)=X_1$, the two corrected values are $Y_1+\xi/\sqrt b$ and $X_1+\xi/\sqrt b$ with the very same standard normal $\xi$. Thus
$$
 S=(1+t(F(X)-F(Y))/2)^2-t^2\xi^2/(4b).
$$
Independent noise on the two ends incorrectly deletes the last term in expectation. Reusing the **whole** copy across two factors gives $E S^2-(E S)^2=t^4/(8b^2)$ in place of zero. The discrepancy occurs before integrating a single Wilson row.

## 2. Which tensor steps were tested

Reopened the OpenAI source at revision d8a83e95f2784780115951f4e26343f0de305676. These are targeted readings, with no audit of the number-theory arguments.

* [Euclidean introduction 55–118](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L55-L118) distinguishes one shared bit on a triangle from three independent wires, assuming a compatible spectral system on the whole flat. [Arithmetic 6991–7076](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7076) gives the code cut formula for a finite abelian subgroup or coset with unit coefficients. For a repeated bit the two nonempty projections both have size two while the code has size two, yielding cut rank two. Independent bits have product size four and the same quotient gives one. HF303 instead keeps a common continuous index inside each signed Gram. Conditioning the two ends independently loses the quadratic term of §1. Neither cut rank supplies a weighted integral.
* [Adelic 446–513](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L446-L513) varies a local loss at fixed modular rank in the diagonal example, then describes tracing separately chosen approximants through many embeddings. There is no common number-field height available here. [Simultaneous 934–1012](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L934-L1012) balances the two exterior-degree prices at a midpoint, reuses the alternative bound on opposite off-diagonal entries and halves their coefficient after taking the large-size limit. The positive physical comparison in HF303 instead uses opposite signs on one real Gaussian Gram. Both same-sign norms must lose their linear terms before multiplication. Billing absolute linear changes would cost $N|t|$ instead of $Nt^2$ for a replica family.
* [Dedekind 6031–6122](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6031-L6122) fixes one characteristic-zero sector, chooses a minimizing clause after lowering and a maximizing facet before lowering, and divides the tolerance among fresh programs. Here the analogue we can justify is the simultaneous allocation $\sum_\alpha\gamma_{\alpha e}\le\beta$ on each link. Duplicating the same face $n$ times with the full strength on every occurrence would falsely give $O(n)$ cost for a sum whose one-step quadratic coefficient grows like $n^2$ by HF303 (5). Equal shares multiply each degree cost by $n$ and can also leave the bounded-budget range. No divisibility certificate or product formula is inferred.

## 3. Iterated lifts and the separate December source

Reopened Levent Alpöge's [original account](https://alpo.ge/remark.pdf), especially the qualification in footnote 4 on p. 3 and items 8–10, 12, 14–16 on p. 4. Its iterated theta lifts on totally definite unitary groups seek multiplicity at square-root length. Norms, levels, divisibility, the identification of a common Bessel period via the seesaw and further averaging over characters are separate charges. At fixed harmonic degree and one plaquette in HF303 let $W=4k(k+2)$ and $x=\beta/W$. Choosing $\lceil\sqrt x\rceil$ copies at large $x$ leaves a bounded per-copy degree budget, with squared cost $O(a^2/\sqrt x)$ for a fixed tilt $a$. One can use $\lfloor x\rfloor$ here for $O(a^2/x)$. This latter step uses the actual Gaussian strength $\beta/N$ and the same two endpoints. At $k\asymp\sqrt\beta$ neither choice yields a vanishing budget, consistent with (5). The link costs are integrals, with no automorphic or divisibility input.

The December Alpöge–Anonymous–Claude work is distinct. Consulted the [distribution index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland's verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). For Lean source used the **unofficial Deicyde mirror**, with no comparison against official tarballs or Lean replay.

* [M29208 45–end](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L45) defines the unramified Frobenius share, zero for excluded integers. [M62381 65–130](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L65-L130) squeezes a displaced scale between $qx(1-x^{-\delta})$ and $qx$ using square-root rounding, then uses nonnegative shares bounded by one to compare the cutoff sums. The signed $S$ cannot be bounded that way. Equation (1) pays the second moment before averaging.
* [M71675 47–98](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L47-L98) includes size and independence requirements and modular approximation data. Only conditional independence of auxiliary Gaussian arrays has been demonstrated in (1). There is no independence of the endpoints, and no simultaneous modular approximation for their action.

**Decision.** Keep conditional replication for displacement estimates. Retire it as direct evidence of a mass gap. Tensoring with an independent sign chain at ratio $\exp(-2\pi/s)$ preserves the conditional reads and destroys uniform physical loss when $s/M\to\infty$. Even at one compact side use the separate [OL303 (3)](overlap303.md) test, which the even massless comparison fails. Estimate the common mass of the actual conditional rows, including pairs of small stationary mass. No fixed physical margin, unselected vacuum uniqueness or interacting total match follows from the source transfers.
