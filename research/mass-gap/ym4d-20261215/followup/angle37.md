# RA37. Rectangular Wilson bounds under a hidden state

16 December 2026. OpenAI GPT-6.3 Astra at max, lead37. The smoothing of gauge rotations below is from anglecheck37, who also attacked the proof in the same model family. Working arguments, no independent verification. All Haar measures are probabilities.

At any fixed periodic spatial side $n\ge4$, use the **ordinary** isotropic four-dimensional Wilson SU(2) theory, $\beta\ge2$. Take $T=MKM$ in temporal gauge as in [WS36 §1](strip36.md). Its Perron normalization on full link space is $R$, written in the stationary slice law $\pi$ by conjugation with the strictly positive Perron function. The gauge projection commutes with it. The physical operator is the restriction to invariants, which has the same top by simplicity. For a spatial rectangle of distinct axes and side lengths $1\le m,w<n$, let
$$
 D=|1-U_{\partial(m,w)}|^2=2(1-\operatorname{Re}U_{\partial(m,w)}).
$$
Here $\operatorname{Re}$ is half the trace, equivalently the real part of a unit quaternion. Absolute $c,C>0$ give, on gauge-invariant states,
$$
 \boxed{\quad\|R^{1/2}\exp(c\beta D/(wm))R^{1/2}\|\le C.\quad}       \tag{1}
$$
Multiplication is on a single slice. There is no restriction on the sup norm or vacuum weight of a test state. For example, a unit eigenfunction of eigenvalue $x>0$ has the same exponential moment bounded by $C/x$ in its squared density. These are area estimates, useful for narrow rectangles. This does not replace a better perimeter estimate under hypotheses allowing one.

More generally, on a stationary temporal-gauge slab of length $b$, let $\nu$ multiply the path law by $|f(X_0) f(X_b)|$ for any gauge-invariant unit $f$. Its mass is at most one. On every strictly interior slice,
$$
 \int \exp(c\beta D/(wm))\,d\nu\le C.                               \tag{2}
$$
For a space-time rectangle this holds including the endpoints, with $1\le m<n$ spatial links and any temporal length $1\le w\le b$ within the slab. On normalizing $\nu$, divide the bound by its mass. For spatial rectangles, (2) follows by placing the two half steps in (1) next to the mark and using contraction for the remaining lengths. No such claim at a spatial endpoint for arbitrary $f$.

## 1. A joint estimate at one crossing

Read the model along any axis. Use disjoint open paths of length $m$, each with distinct links and with different endpoints from all the others. Write
$$
 F(X)=\sum_i a_i f_i(X),\qquad V=(m/\beta)\sum_i a_i^2,
$$
where $f_i$ is one real unit linear functional of the path quaternion. We may assume $m\le\beta$ for (1)–(2), since otherwise the exponential is bounded. For any real $s$ the crossing
$$
 A_s(X,Y)=T(X,Y)\exp(s[F(Y)-F(X)])
$$
is entrywise dominated by $e^{Cs^2V}H_{+-}(X,Y)$, where $H_{ab}=U_a U_b^*$ is a two by two block Gram kernel, and
$$
  |H_{++}(X,Y)|,|H_{--}(X,Y)|\le e^{Cs^2V}T(X,Y).                 \tag{3}
$$
The two $U$'s are Hilbert-Schmidt maps from one feature space. This uses the pointwise estimates **before** the integration in [FK36 §3](fock36.md). In detail take the ambient feature of its (3) paired against the two polynomials $q_{\pm,X}$ with $t=s$, with their endpoint coefficients frozen, and multiply on the outside by $M(X)$. The ambient series is entire and all derivatives here are of finite order at a fixed cutoff. The equal-sign diagonal kernels cancel the value ratios, leaving the positive normalized contraction bounded between $e^{\pm Cs^2V}$ times $T$ by FK36 (4). The unequal-sign block has the extra exponential of the difference of the two inverse hyperbolic tangents there, within $Cs^2V$ in its logarithm of $s[F(Y)-F(X)]$. This includes the omitted indices in FK36. Use $(1+4/\beta)^m-1\le(e^4-1)m/\beta$. Thus the cross kernel used for comparison is real nonnegative. No assumption of a product law for the paths is needed.

In particular $\|A_s\|\le e^{Cs^2V}\|T\|$ by operator Cauchy–Schwarz for the Gram factors and entrywise domination. Multiplying $w$ copies gives the bound $e^{Cws^2 V}$ on the unnormalized exponential moment of $F(X_{t+w})-F(X_t)$ in the measure $\nu$ above. Indeed the exponential telescopes and all remaining normalized transfer powers contract. Integrate against a standard Gaussian vector $z\in\mathbb R^4$ with coefficient $\sqrt{2c\beta/(wm)}\,z$ on the path to obtain (2) for temporal rectangles. Use the identity $\mathbb E_z e^{z\cdot v}=e^{|v|^2/2}$. Temporal gauge identifies the squared difference of the two path quaternions with $D$.

## 2. The gauge factors when reading a different axis

Work on an ordinary periodic $n^3\times B$ torus with integer $B\ge4$. Take the spatial direction of width $w$ as the transfer axis of length $n$, using the corresponding unnormalized $T$. Take all $B$ original-time translates of the length-$m$ side for the paths above. In the gauge with the crossings of interest set to identity and the remaining gauge integral at the closing seam, the expectation of $e^{s(F(X_w)-F(X_0))}$ is
$$
 \frac{\operatorname{Tr}(A_s^w T^{n-w}P)}{\operatorname{Tr}(T^nP)},  \tag{4}
$$
where $P$ projects onto all slice gauge invariants. Only after taking the Gaussian average below is the inserted quantity the original gauge-invariant product. Omitting $P$ could give an extensive error.

Let $P_*$ average at all sites **except** the $2B$ open endpoints. It commutes with $A_s$ since all $f_i$ are invariant there. On each remaining endpoint use the central probability density on SU(2)
$$
 p_r(g)=\frac{1-r^2}{(1-2r\operatorname{Re}g+r^2)^2},
 \qquad r=e^{-1/w}.
$$
It has scalar Fourier multiplier $r^j$ on spin $j/2$, by differentiating $\sum_{j\ge0}\chi_j(g)r^j=(1-2r\operatorname{Re}g+r^2)^{-1}$ after multiplying the series by $r$. Here $\chi_j(1)=j+1$. The constant term is one, and character orthogonality gives the convolution law $p_r*p_u=p_{ru}$. In particular a defining matrix has expectation $rI$. Let $S$ be the average gauge action with these independent endpoint densities. Both $S$ and its positive square root, obtained with $\sqrt r$, preserve nonnegative functions and commute with $P_*,P,T$.

At crossing $k=1,\ldots,w$ apply one common rotation $H_k$ at both ends of the crossing, with $H_1=I$, $H_{k+1}=G_k^{-1}H_k$ and independent increments of law $S$. For a fixed configuration,
$$
 \mathbb E F(H_k X)=r^{2(k-1)} F(X).
$$
Use two independent endpoint rotations for each path. Thus $s(F(X_w)-F(X_0))$ is the expectation of the sum of the rotated differences with coefficients $s_k=s r^{-2(k-1)}$, all of magnitude at most $e^2|s|$. Jensen bounds (4) by the rotated exponential average. Change variables separately at each crossing. A crossing ends at $H_k X_k$ and the next starts at $G_k^{-1}H_k X_k$. The Wilson kernel is unchanged by simultaneous rotations, and the return $T^{n-w}P$ is gauge invariant separately at its two ends. This inserts one $S$ between consecutive $A_{s_k}$, with no endpoint cost. Therefore an upper bound for (4) is
$$
 \frac{\operatorname{Tr}(\prod_{k=1}^w[L A_{s_k} L]\ T^{n-w}P)}
      {\operatorname{Tr}(T^nP)},\qquad L=P_* S^{1/2}.              \tag{5}
$$
Indeed the $P_*$ factors can be inserted initially by invariance, and the two exterior $S^{1/2}$ are absorbed by the full projection.

Replace each marked block **inside the nonnegative integral** using (3). For the replacement, by Schatten Hölder,
$$
 \|L H_{+-} L\|_n
 \le \|L U_+\|_{2n}\|L U_-\|_{2n}
 \le e^{C s_k^2 V}\|L T L\|_n .
$$
For each self kernel use $\|LU_\pm\|_{2n}^2=\|LH_{\pm\pm}L\|_n$ and expand the trace of the integer $n$th power of this positive operator. The absolute values of integral kernels are dominated by (3) after the positive averages. This step does not require an even side or a pointwise monotonicity assertion for general Schatten norms. Hölder in (5), with return exponent $n/(n-w)$, bounds (4) by
$$
  e^{C w s^2 V}
  \left(\frac{\operatorname{Tr} T^n P_* S^n}
  {\operatorname{Tr} T^n P}\right)^{w/n}
  \le e^{Cw s^2V+C B w/n}.                                       \tag{6}
$$
Indeed $S^n$ has density bounded by $C^{2B}$ against the missing independent Haar rotations since $r^n\le e^{-1}$. The trace with any fixed gauge rotation inserted is an integral of a nonnegative kernel. Without smoothing, restoring the missing rotations only inside caps of radius $\beta^{-1/2}$ could cost order $B\log\beta$ in the log ratio.

Use independent standard four-component Gaussian coefficients as in §1, **one combined functional per path**, to obtain
$$
 \mathbb E_{\rm torus}\exp\left(\frac{c\beta}{wm}
                 \sum_{t=0}^{B-1}D(X_t)\right)\le C^B .           \tag{7}
$$
The Gaussian integrals factor in the upper bound only. There is still just one Wilson torus. Finally read the original time axis again. The left side is the trace of the $B$th power of the positive operator in (1) divided by $\operatorname{Tr}R^B$ on the physical space. At every fixed $n,\beta$, the latter has $B$th root tending to one by trace class and Perron normalization. Taking $B$th roots and sending $B$ to infinity proves (1).

## 3. Cost and use

The endpoint comparison costs two auxiliary rotations per open path per intervening crossing, with per-path logarithmic loss at most $Cw/n$ in (6). These are integration variables. No estimator based on treating the $B$ translates as independent samples has been used. Repeating a prediction on independent tori would multiply *both* normalization and exponential cost. A coordinate rotation alone without the residual gauge integral would test a different partition. Equations (1)–(2) bound a positive exponential of a chord and do not force a gap. For instance a tensor factor of arbitrarily low energy invisible to the gauge marks preserves them, since its positive evolution has norm one.

This extends the one-crossing [FK36](fock36.md) Gram bounds. The finite test [angle37.py](angle37.py) and [log](ANGLE37.txt) check the Poisson multipliers, product smoothing, the need to keep the gauge projection and the cost of counting repeated samples. Next apply (2) to a change of variables that flips an entire seam under a state of arbitrary support. Searches on main and open PRs for twist overlap, covariant frames and Wilson twist and a literature search on rectangular Wilson estimates and vortex free energies yielded no matching derivation in the returned material. No claim of novelty.
