# OM308. A growing set of final Wilson links

31 December 2026 UTC. Working estimate with [exact controls](omit308.py). Same-family analysis and no independent verification. The restricted comparison below uses the true temporal plaquettes. Compare [HI308](invisible308.md).

Use ordinary stationary isotropic four-dimensional Wilson SU(2) at fixed periodic spatial side $s\ge4$, $\beta\ge2$, cost $\beta(1-\operatorname{Tr}U_f/2)$ per face and probability Haar. Use the Markov row operator $P$ conjugated by the positive Perron vector after dividing by the true top, both spatial half weights and integrated time links. Use the time links as transition data in the proof.

Disclose a row $X$ up to a history $\mathcal H$ leaving $k$ raw links unread, no two on a common face. Allow adaptive choices based on previously revealed links and independent coins. The possible omitted sets belong to a deterministic family of size $J$. For any earlier real row unit $v$ at lag $M\ge1$ put $f=P^M v$, $r_B^2=E[f^2 1_{\{|f|>B\}}]$ for $B>0$. There is an absolute $C_0\ge1$ such that for $0<\lambda\le1/2$
$$
 \boxed{\quad
 \left(E\operatorname{Var}(f(X)\mid\mathcal H)\right)^{1/2}
 \le r_B+
 C\left(\frac{e^{3\beta\lambda}}{M+1}
      + B^2 J C_0^{5k}e^{-\beta\lambda/6}\right)^{1/2}.
 \quad}                                                            \tag{1}
$$
This prices all remaining martingale increments together. It covers any normalized wait at the source, with the tail taken **after** the physical step. No assumption that the output has unit size is made. One may replace $(M+1)^{-1}$ by $(1-\|f\|_2^2)/M$ with a change of constant.

At $\beta\sim c\log m$, $0<c<\infty$, $M/m\to A>0$, choose $\lambda$ with $3c\lambda<1$. For $\log J=o(\beta)$ and $k\le c_0\beta$ for small enough $c_0>0$, one may take $B=e^{\beta\lambda/48}$ and the error beyond $r_B$ vanishes uniformly in volume. Thus a signal explaining a fixed amount only in these final links would have to leave fixed square mass above this growing amplitude after the physical step. In particular (1) rules this out for uniformly integrable output squares. The tail cannot simply be dropped.

## 1. A joint cost without a power of the cutoff per marked face

For any fixed set of $l$ distinct faces, at a stationary Wilson time,
$$
 E\exp\left(\frac{\beta}6\sum_{\rm marked}
                   (1-\operatorname{Tr}U_f/2)\right)\le C_0^l .        \tag{2}
$$
First work on a finite time torus. Assign each marked face to one of its spatial directions, apply Hölder with exponent three, and rotate that direction to be the transfer axis. Each assigned face then replaces a single temporal link kernel $K_\beta$ by $K_{\beta/2}$ in that reading, where $K_z(g)=\exp[-z(1-\operatorname{Re}g)]$ in unit quaternion notation.

As convolution operators $0\le K_{\beta/2}\le C_0 K_\beta$. Indeed in degree $j$ the eigenvalue divided by the constant-mode eigenvalue is $I_{j+1}(z)/I_1(z)$ by [LP292 §3](paths292.md). Each consecutive ratio $I_{a+1}(z)/I_a(z)$ for integer $a\ge1$ is increasing. By the power series it is the derivative of $\log(I_a(z)/z^a)$, the logarithm up to a constant of $\int_{-1}^1 e^{zt}(1-t^2)^{a-1/2}dt$ by expansion. Its derivative as a ratio is a variance. The constant eigenvalue is comparable to $z^{-3/2}$ for $z\ge1$ by integrating against $\sqrt{1-t^2}\,dt$ near $t=1$ and using the exponential tail. Choose $C_0$ to cover the uniform ratio at the two couplings.

Tensor the inequalities in a step, sandwich by the spatial half weights and the vertex gauge projection. The central convolution on each link commutes with endpoint gauges even when the couplings differ. With $l_i$ replacements at step $i$ the resulting positive operator is bounded above in form by $C_0^{l_i}$ times the ordinary transfer. If the rotated period is $N$, use Schatten Hölder with all exponents $N$ in the cyclic trace and eigenvalue monotonicity in each norm. This costs at most $C_0^{\sum l_i}$ times the ordinary trace. There is no multiplication of operator inequalities in an unordered product. Restore the three directions and let the original time period increase at fixed side. This proves (2).

## 2. Two neighbors on the same restricted set

Given $X$, take the two independent neighboring rows $Y,Z$ with their incident time links, reflecting one arm. Write $f(Y)$ for evaluation on the spatial row only. Given $\mathcal H$, each omitted link $x_e$ has four spatial staples of sum $S_e$ and one transported unit staple $b_e(Y)$ from that neighbor. Signs are chosen so the normalized trace pairing is Euclidean dot product. The same holds for $Z$. Write $\Phi(t)=\int_{S^3}\exp(t x_1)dx$. Integrating the omitted links, the joint conditional density relative to identical one-arm factors is proportional to
$$
      \prod_e\Phi(\beta|S_e+b_e(Y)+b_e(Z)|).                         \tag{3}
$$
Indeed the middle Perron functions cancel. The two spatial halves supply one whole action. There is no interaction of omitted variables within any face. Condition on the coins first. The choice of the last set imposes no further constraint on those unobserved values, since the stopping history is determined by the other links.

Keep a neighbor $Y$ if $\sum_e(5-|S_e+b_e(Y)|)\le\lambda$. Impose the same test on $Z$. The discard probability for either is at most $J C_0^{5k}e^{-\beta\lambda/6}$ by (2) and the union bound, since $|S_e+b_e(Y)|\ge x_e\cdot(S_e+b_e(Y))$. The $5k$ faces for one test are distinct. On the kept set $|S_e|\ge4-\lambda$. With $s_e=S_e/|S_e|$,
$$
 \sum_e |b_e(Y)-s_e|^2
 =\sum_e\frac{(|S_e|+1)^2-|S_e+b_e(Y)|^2}{|S_e|}
 \le 3\lambda.
$$
This remains true for chords interpolating kept vectors in the ambient linear space, by convexity. Throughout the two interpolations $z=S_e+b_e(Y)+b_e(Z)$ has length at least $6-4\lambda\ge4$ by projection onto $s_e$.

The Hessian in $z$ of $\log\Phi(\beta|z|)$ is positive semidefinite by covariance and at most $\beta I/|z|$. For the upper, $\log\Phi(\sqrt t)$ is concave. In $\Phi(\sqrt t)=\sum_{l\ge0}t^l/(4^l l!(l+1)!)$ the ratio of the derivative coefficient to the original coefficient is $1/(4(l+2))$. The derivative of the log is their average, decreasing since its derivative in $\log t$ is the covariance of this decreasing sequence with $l$. Apply the chain rule and $(\log\Phi)'\le1$.

Integrating mixed derivatives over the two interpolation parameters, the absolute log cross ratio of (3) on the kept square is at most
$$
 \frac{\beta}{4}\sqrt{12\lambda}\sqrt{12\lambda}=3\beta\lambda.       \tag{4}
$$
Thus on that square the joint law after renormalization dominates $e^{-3\beta\lambda}$ times the product of its own marginals, by integrating the cross ratio against a second pair. They are identical by reflection. This argument is used only on histories with positive kept-pair probability.

## 3. Pay for the discarded histories once

Write $f_B$ for clipping to $[-B,B]$. Given the history, predict by the mean of $f_B(Y)$ on the kept pair, using zero when that pair has zero probability. On kept pairs the conditional mean square error for $f_B(Y)$ is at most $e^{3\beta\lambda}$ times half the conditional mean of $|f_B(Y)-f_B(Z)|^2$, by (4). Multiply back by the probability of the kept square **before** integrating. On rejected pairs the error is at most $4B^2$. Thus no lower bound on the probability of keeping a particular history is necessary.

Now $\tfrac12 E|f(Y)-f(Z)|^2=\langle f,(I-P^2)f\rangle$ and $E|f(X)-f(Y)|^2=2\langle f,(I-P)f\rangle$. Clipping decreases these differences. The former form is at most $1/(M+1)$ by maximizing $x^{2M}(1-x^2)$ on $[0,1]$, and at most $(1-\|f\|_2^2)/M$ by summing the larger earlier terms. The latter error is at most twice the former form. Use triangle to return to $f_B(X)$, and then the projection onto the complement of $\mathcal H$ has norm at most one, giving (1).

**Discrimination and decision.** For a stationary centered parity of bounded amplitude revealed only at the last bit, physical retention $e^{-EM/m}$ forces a left side bounded away from zero, violating (1) even at fixed $E>0$. A vanishing $E=2\pi m/s$ also fails. These controls are outside the Wilson law. A mode visible entirely in the earlier history can still be arbitrarily slow without affecting this bound. The missing estimate is to control $E[a(\mathcal H)^2 1_{\rm rejected}]$ for the untruncated kept mean $a$ or to replace this predictor. Small unconditional discard probability alone does not do this. Retain the bounded result on growing sets and a separate all-unit test for few omissions. Neither yields GA30.5, full loss, interacting total matching or vacuum simplicity.

## 4. Replicating the same conditional test

For the rejection probability $q(H)$ of one pair under the given history $H$, use $r$ independent redraws of the **pair** given that same history. The probability of rejecting all of them is $E q(H)^r$, bounded by (2)'s union estimate for **one** pair times two. At a gate of probability $p$ with $q=1/2$ and $q=0$ elsewhere, the answer is $p2^{-r}$. Redrawing the history too yields $(p/2)^r$, and copying one outcome yields $p/2$. For an exact conditional sampler the first experiment charges $r$ pairs per trial. For mean $a>0$, $\lceil1/(\epsilon^2 a\zeta)\rceil$ independent whole trials suffice by Bernoulli variance for relative error $\epsilon$ at failure probability $\zeta$. No such sampler at physical scale is supplied.

One can use the fourth-power averaging function from the separate December project below to charge a **common** cutoff over the replicas. Put
$$
 W(t)=(4t)^{-1}\int_0^t (1-(1-u)_+^4)\,du/u,\qquad W(0)=1 .
$$
Then $W(t)=\int_{[0,1]^2}(1-rst)_+^3\,dr\,ds$ by elementary integration. Consequently $W(t)-W(2t)$ is nonnegative and its sum over $t=2^j x$, $j\in\mathbb Z$, is one for every $x>0$. For each history with $q>0$ use $x=q$ and distribute the charge $q^r$ across these scales. The total stays $q^r$, with no gain on histories where $q$ is nearly one. For instance $q=1$ on a gate of mass $p$ gives total $p$ for every replication and unit charge under its normalized indicator square. This falsifies a proposed uniform attenuation of the discarded histories by repetition, without asserting such a gate exists in Wilson theory.

**Readings.** The following are structural transfers only. Source links give the inspected passages, reusing the [OpenAI](reading-openai.md), [Alpöge](reading-alpoge.md) and [ST307](stopping307.md) reading records.

* In OpenAI's [Euclidean introduction 70–124](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L70-L124) a shared label and separate wires have different prices and plain averaging of log cut ranks fails the direct-sum test. [Arithmetic 2031–2121](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2031-L2121) assumes a modular spectral flat for the two-error theorem. Repeating the wires on each pair forces an inverse-repetition distance defect before the flat limit. [Adelic comparison 1302–1445](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1302-L1445) balances embeddings by one unit and rounds preserving means. A differing independent centered entry kills a mixed term, without independence of all expanded terms. The trace is unnormalized. [Simultaneous comparison 948–1045](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L948-L1045) halves the off-diagonal weight after each size limit and keeps one scale-one law for the first-order loss. In [the Dedekind application 6070–6179](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6070-L6179) the minimizing clause after lowering and maximizing facet before lowering witness the decrease, with one near-optimal sector used across places before differentiation. In EQ308 the same transport must meet every drive, and here the same history and both-arm test are fixed before taking powers. No modular flat, divisibility or common height estimate for Wilson transitions follows.
* Separately [Levent Alpöge's outline](https://alpo.ge/remark.pdf) pp. 1, 3 footnote 4 and 4 items 8–10, 12, 14–16 describes iterated theta lifting on totally definite unitary groups, multiplicity at square-root length, costs in norm, level and divisibility, a common Bessel period by a seesaw and integral averaging over characters. Its outline does not provide a Wilson period. For the distinct December Alpöge–Anonymous–Claude work see the [release](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland's project-zeros record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Used the unofficial Deicyde mirror for [M40988 1–34](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L34) defining the integrand and primitive above, [M62381 70–151](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L70-L151) absorbing a fixed log power at a strictly sub-half exponent on the displaced square-root scale, and [M71675 42–104](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean#L42-L104) for a simultaneous rational approximation condition with size and local constraints. No archive comparison or Lean replay. The conditional replication test uses only the explicit primitive, with no arithmetic conclusion as a premise.
