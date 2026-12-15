# Alpöge's two routes and a Wilson test at square-root depth

OpenAI Codex, Alpöge source reader, 15 December 2026. Exploratory result. We apply an actual smoothing function from the December number-field work to the spatial slice. Its value on the resampling operator can be estimated using a sum of isometries with bounded total absolute weight. The estimate still requires one-sided cancellation for the Wilson law.

## What was read

The two sources should be kept distinct.

* In [Alpöge's four-page note](https://alpo.ge/remark.pdf) on his November work with Claude, p. 1 and p. 4, items 8–10, 12 and 14–16, the Stepanov idea is to generate multiplicity by a chain of theta lifts of length on the order of the square root of a prime-sum scale. The note describes comparing sizes and divisibility, a common period via a seesaw, and further averaging across characters. The note is an outline. We have no automorphic lifting theorem or divisibility input for Wilson slices.
* The December ERH argument by Alpöge, an anonymous collaborator and Claude concerns Dedekind zeta functions. See [the original source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland's project-zeros check](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). For reading we used the [unofficial source mirror][mirror] at revision e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92. We inspected selected Lean definitions and proof steps. We did not replay the archive, independently compare it with the tarballs, or audit the full argument.

The relevant December dependency chain is concrete. In [M40988][profile], w155627 and w873176 define the integrand and the function $H$ below. In [M29208][shares], w761053 assigns a Galois element its fraction of Frobenius primes above an unramified rational prime $p$, using zero for excluded primes. The bound w238839 tests sums of the nonnegative weights
$$
 \mathrm{share}(c,p)\log p\left(\frac{H(x/p)}{x}
                                  -\frac{H(qx/p)}{qx}\right)
$$
over finite prime sets against $4\log q/|\Gamma|+O(x^{-\delta})$ for admissible split primes $q$ in a polynomial range. Its precursor w536640 allows a cutoff and a slightly displaced second argument. [M71675][inputs] records substantial arithmetic hypotheses, including approximation in a metric with a separate constraint involving prime ideals and their norms. [M56340][bound], w621260, obtains a comparison at a square scale. [M62381][scale], w525077, takes the ceiling of the square root and absorbs the logarithmic loss for $0<\delta<1/2$. [M98999][shift], w979540, handles the displacement and truncation. [M13249][join] and [M58923][reduce] pass to the right-half-plane nonvanishing assertion of [M87040][nonvanish]. [M80051][finish], w012975, combines the nonvanishing and functional-equation inputs, and the [final theorem][theorem] gives the stated ERH. These observations identify specific parts of the proof. They do not establish that the two teams used the same tensor theorem.

## Transfer the profile, with the physical measure fixed

Write
$$
 H(y)=\int_0^y\frac{1-(1-u)_+^4}{u}\,du,\qquad
 \Phi(y)=\frac{H(y)}{4y}
       =\int_0^1\!\int_0^1 (1-r t y)_+^3\,dr\,dt,\qquad \Phi(0)=1.
$$
This $H$ is local notation, unrelated to the partition ratio. Integrating first in $r$ proves the identity. The integrand of $H$ may be assigned its continuous value at zero without changing the integral. Thus $\Phi$ is positive and decreasing, $1-\Phi(y)\le 3y/4$, and for $b\ge1$,
$$
 0\le\Phi(y)-\Phi(by)\le (1-b^{-1})\Phi(y).
$$
The last bound uses that $H$ increases. This is why the weighted differences above are nonnegative. It also gives a uniform bound for scale displacement in the Wilson test.

Use [the response note](response.md) on the original $2m$ circle. In the Hilbert space of square-integrable functions of the full lattice configuration with values in the output space of $U$, put
$$
 A=\mathbb E[\,\cdot\mid X_0],\quad
 B=\mathbb E[\,\cdot\mid\mathcal N],\quad
 K=ABA\big|_{\operatorname{ran} A},\qquad
 W=(2A-I)(2B-I).
$$
These are orthogonal conditional projections, a positive contraction, and a unitary operator respectively. $K$ is the transition on a slice obtained by resampling the exterior and then the slice. It is distinct from the Euclidean time transfer. With $AU=U$, let
$$
 e=\langle U,(I-K)U\rangle=\|(I-B)U\|^2\le L_1,\quad
 f=U-\mathbb E[U\mid F(X_0)],\quad v=\|f\|^2=J/2.
$$
Here $J$ is (T9) of [the shared-index note](atg-shared.md), using two independent slices within the same class. In particular $\langle f,U\rangle=v$. No commutation of label and heat-bath projections is required.

At integer $N\ge1$ define the one-sided test
$$
 b_N=\operatorname{Re}\langle f,\Phi(N^2(I-K))U\rangle .
$$
Since $0\le I-\Phi(N^2(I-K))\le I$ and this same difference is at most $\frac34 N^2(I-K)$, spectral calculus and Cauchy–Schwarz give
$$
                 v-b_N\le \sqrt v\,\frac{\sqrt3}{2}N\sqrt e .      \tag{A1}
$$
For a constant label, $b_N$ is a nonnegative average of the profile on the centered spectral measure, so it decreases in $N$. In that case any mass of this measure in $1-K\le1/N^2$ contributes at least $25/48$ times its mass by evaluating $\Phi(1)$. For general labels we use the signed reading itself.

## Finite implementation and errors

Products of reflections are a standard way to study Markov spectra, as in [Szegedy](https://arxiv.org/abs/quant-ph/0401053). Here $(W+W^*)/2$ commutes with $A$ and equals $2K-I$ on its range by direct expansion. Conjugating $W$ by $2A-I$ gives $W^*$. Thus $AW^j A$ on this range equals $T_j(2K-I)$, where $T_j(\cos\theta)=\cos(j\theta)$. This follows by the cosine recurrence for $(W^j+W^{-j})/2$.

Take the cosine series $g(\theta)=\Phi(N^2\sin^2(\theta/2))=\sum_{j\ge0}c_j\cos(j\theta)$ on $[0,\pi]$ with $c_0$ the mean. Then
$$
 \sum_{j\ge0}|c_j|\le 7,\qquad \sum_{j\ge0}j|c_j|\le9N,\qquad
 \sum_{j>D}|c_j|\le \frac52(N/D)^2\quad(D\ge1).                   \tag{A2}
$$
Indeed $\sin(\theta/2)\ge\theta/\pi$ gives
$$
 \frac1\pi\int_0^\pi g(\theta)\,d\theta
 \le\frac1N\int_0^\infty\Phi(s^2)\,ds
 =\frac4N\int_0^1(1-s^2)^3\,ds=\frac{64}{35N}.
$$
In particular $|c_j|\le4/N$ for $j>0$. For a fixed $a=N^2rt$ put $y=a\sin^2(\theta/2)$. The profile before averaging is $(1-y)_+^3$. It is twice continuously differentiable with absolutely continuous second derivative and zero endpoint first derivatives. Its third derivative on $y<1$ is
$$
 -6(y')^3+18(1-y)y'y''-3(1-y)^2 y''' .
$$
Here $y'\ge0$, $(y')^2\le a$ on the support, $|y''|\le a/2$, $y'''=-y'$, and the integral of $y'$ on the support is at most one. The absolute integral of the third derivative is at most $15a+3$. Integrate by parts three times before averaging. This gives $|c_j|\le (2/\pi)(15N^2/4+3)/j^3\le5 N^2/j^3$. For the absolute sum, at $N=1$ use $|c_0|\le1$, $|c_1|\le 2$ and tail at most $5/2$. For $N\ge2$ use $|c_j|\le 2c_0$ up to $N$ and the sharper tail $(15/4+3/N^2)/\pi$ from the preceding integral. The total is at most $(2+1/N)64/35+(15/4+3/N^2)/\pi<7$. For the first moment, splitting at $N$ gives $2(N+1)+5N\le9N$ using the coarser bounds. This proves (A2). Absolute summability gives uniform convergence, and uniqueness follows by density of polynomials in $\cos\theta$.

Consequently $b_N$ is the sum of $c_j \operatorname{Re}\langle f,W^j U\rangle$. Keep $0\le j\le D$. If at each step the implemented map is a contraction with error at most $\epsilon$ on the exact vector being advanced, telescoping gives error at most $j\epsilon$ on that vector after $j$ steps. Since $\|U\|=1$, the resulting reading $\widehat b$ obeys
$$
 |\widehat b-b_N|\le\sqrt v\,d,\qquad
 d=\tfrac52(N/D)^2+9N\epsilon .                                    \tag{A3}
$$
If implementing instead at integer $N'$ with $|\log(N'/N)|\le\tau$, take $N'$ in the formula for $d$ and add $1-e^{-2\tau}$ by the displacement bound. Any coefficient errors add at most their absolute sum to $d$. This is an operator stability estimate. Exact conditional expectations over a Wilson exterior can be expensive, and the reflections are signed.

Suppose $\widehat b\le(1-\alpha)v+\eta$ for $0<\alpha\le1,\ \eta\ge0$. Combining (A1)–(A3) and $2xy\le x^2+y^2$ gives
$$
       J \le \frac{4\eta}{\alpha}
          +\frac{2}{\alpha^2}\left(\tfrac{\sqrt3}{2}N\sqrt{L_1}+d\right)^2 .
                                                                     \tag{A4}
$$
For fixed $\alpha$ and prescribed accuracy one may take $D$ a fixed multiple of $N$ and sufficiently small one-step error of order $1/N$. For vanishing error, use $D/N\to\infty$ and $N\epsilon\to0$. At a fixed physical side with bounded $G$ in (R2), one can take $N$ a sufficiently small multiple of $\sqrt m$ for fixed accuracy, or $N^2G/m\to0$ for vanishing thermal cost. On growing sides take the ordered limits of the earlier tests. For multiple labels one must still bound imbalance and disagreement separately.

The depth is appropriate for bounded polynomial tests. If a degree $d_0$ polynomial $p:[0,1]\to[0,1]$ satisfies $p(1)=1$, then for $0<t<1$,
$$
                1-p(1-t)\le d_0^2 t/(1-t).
$$
For positive degree, interpolate a polynomial bounded by one in absolute value on $[-1,1]$ at the nodes $\cos(j\pi/d_0)$. Its derivative at one is bounded by the sum of absolute derivatives of the cardinal polynomials there. These derivatives have signs $(-1)^j$ by the product formula, so the sum equals $T_{d_0}'(1)=d_0^2$. Apply this to $2p(x(1+\cdot)/2)-1$ to get $|p'(x)|\le d_0^2/x$ for $0<x\le1$, then integrate. Thus a fixed drop at $t=1/m$ requires degree of order at least $\sqrt m$. This is a scale-resolution statement only.

## Falsification and remaining work

In the two-state control of (R6), use a constant label and $\rho=e^{-1/m}$. The conditional expectation of the middle sign given its neighbors is $\rho(X_{-1}+X_1)/(1+\rho^2)$ by multiplying the transition probabilities. Its correlation with the middle sign is the eigenvalue $\lambda$ of $K$ on the sign mode. Using the circle correlation $(\rho+\rho^{2m-1})/(1+\rho^{2m})$ gives
$$
 1-\lambda=\frac{(1-\rho^2)(1-\rho^{2m})}{(1+\rho^2)(1+\rho^{2m})}
       \sim\frac{\tanh 1}{m},\qquad
 \frac{b_N}{v}=\Phi(N^2(1-\lambda)).
$$
Here $v$ stays positive. At $N=o(\sqrt m)$ the ratio tends to one. At $N/\sqrt m\to\infty$ it tends to zero, but (A4) then loses control. A contraction seen only at that latter depth is insufficient. The [finite diagnostics](reading-alpoge.py) check compression, truncation, perturbations and this failure case.

The missing dynamical estimate is a uniform fractional drop in the signed return before the thermal cost becomes large, or a stronger Wilson bound on $e$. Neither arithmetic lifting nor the choice of profile supplies that drop. The two-state control rules out obtaining it from positivity and (R2) alone.

[mirror]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src
[profile]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean
[shares]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean
[inputs]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71675.lean
[bound]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean
[scale]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean
[shift]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean
[join]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M13249.lean
[reduce]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58923.lean
[nonvanish]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M87040.lean
[finish]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M80051.lean
[theorem]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/ExtendedRiemannHypothesisProvedB.lean
