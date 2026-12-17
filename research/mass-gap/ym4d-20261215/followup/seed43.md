# CS43. A necessary neutral heat at the actual crossing

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead43 with the spherical norm improvement of seedcheck43. Working implication from [MC35 §4](matching35.md), [LC43](liftcheck43.md) and [AT43](thin43.md), plus a local comparison on [WB43](bccheck43.md). No assumptions about a matched continuum spectrum. In particular a lower witness on a large box will constrain an ordinary neutral heat on **other sides at the same coupling**.

## 1. A finite obstruction from the calibrated observable

Use probability Haar, ordinary isotropic pure Wilson SU(2) with half trace and action $\beta\sum_p(1-\operatorname{Re}U_p)$ in four dimensions. On an even spatial side $n$, take the stationary infinite-time limit first, with physical transfer $R_n$ normalized at its actual Perron top. Restrict to flat-neutral directions by $\Pi_0$. Use [MC35 (9)](matching35.md) at $a=1/m$, including the dyadic size $m$, two facing packets and the raw translation average $W$ with support at times at least $2m$. Assume the box and shifts fit as there. Put
$$
 q_m=\mathbb E[(J_0D)D],\qquad
 D=(1-U_0^m)\Delta W,\qquad
 \Delta=\prod_{i=1}^3\left[(1-U_i^m)^2/4\right] ,
$$
where each of the three factors includes its own division by four. Suppose $q_m\ge q>0$ and define $z\in(0,2/3]$ by
$$
              z^4(1-z)^2=16q .                                        \tag{1}
$$
Then $q\le1/729$, and on the ordinary neutral vacuum complement
$$
            r_n=\|R_n|_{\Pi_0\mathcal H\ominus\mathbf1}\|
                 \quad\text{satisfies}\quad r_n^m\ge z.             \tag{2}
$$
In fact shift the mark $\Delta W$ back $2m$ steps and take its prediction $g$ at the initial slice. Every summand misses a representative of each flat seam and is gauge invariant. Each is neutral, even if the representatives are chosen separately. The spatial differences center the result. The sphere in MC35 carries probability. For each unit $e$, $|e\cdot v(x)|\le\int |e\cdot p|\,dp=1/2$. Therefore the product and its translated average both have modulus at most $1/4$. Conditional expectation and the absolute coefficient sum one of the spatial filter give $\|g\|_2\le1/4$. By the Markov law and the site reflection at zero, the reflected norm is exactly
$$
              q_m=\|(1-R_n^m)R_n^{2m} g\|_2^2.
$$
The time differences are taken after the same spatial filter. The multiplier squared is $u^4(1-u)^2$ with $u$ an eigenvalue of $R_n^m$, in $[0,r_n^m]$. Its maximum on $[0,1]$ is $16/729$, attained at $2/3$, and it increases up to there. Thus $16q$ cannot exceed the maximum on the allowed interval. This proves (1)–(2), including the choice of the smaller root. All that is required for this direction is the lower bound on the finite-cutoff reading.

Let $16\le s\le n$ be divisible by eight. At the **same** $\beta$ and on the ordinary cube of side $s$ set
$$
 \delta_s=\operatorname{Tr}(\Pi_0 R_s^{s/4})-1,\qquad
 \eta_s=\max_{e\ne0}\left(1-\operatorname{Tr}(\Pi_e R_s^s)\right)_+ ,
$$
where $e$ ranges over the seven nonzero binary electric characters. Then
$$
       \boxed{\quad
       \delta_s^4+\eta_s\ \ge\
            \frac{z^{3s/(2m)}}{(180\cdot4096)^3}.\quad}             \tag{3}
$$

Use $d_s$ of [LC43 §1](liftcheck43.md) for the positive sum over twists with $c=000$. It is important to propagate that particular heat, since the four pressure secants are unavailable for the ordinary neutral projection alone. If $d_s\le1/4096$, put $K=2048$. Under side doubling LC43 (4)–(5) give $K d_v\le(K d_s)^{v/s}$ for $v$ dyadic over $s$. Use the largest such $v\le n$. Then
$$
       z^{v/(2m)}\le r_n^{v/2}
           \le M^{000}_{v/2}(n)-1
           \le e^{27d_v}-1\le(28/K)(K d_s)^{v/s}.
$$
The first inequality uses (2), the second retains a top neutral nonconstant mode and removes exactly the ordinary vacuum. The third uses $n<2v$. Taking power $s/v$ proves $d_s\ge z^{s/(2m)}/K$ in this case. The other case trivially gives the weaker bound $d_s\ge z^{s/(2m)}/4096$, since $z\le1$.

For $\delta_s\le1$, [LC43 (8)](liftcheck43.md) gives
$$
 d_s\le2\left[\delta_s^2+56(1+\delta_s)^{2/3}
                           (\delta_s^4+\eta_s)^{1/3}\right]
     \le180(\delta_s^4+\eta_s)^{1/3}
$$
by $\delta_s^2\le\delta_s^{4/3}$ and $2+112\cdot 2^{2/3}<180$. This yields (3). For larger $\delta_s$ it is immediate. No replacement of a signed comparison by a probability was made.

## 2. Removing the charged term on the crossing sequence

Use $m\to\infty$, $n/m^2\to\infty$ with the [RH41](rh41.md) bridges and localized bumps, $b_m\to\infty$, $b_m=o(m)$. Take any couplings with $q_m\ge q>0$ and $\liminf\beta_m/m>0$, including a first crossing $q_m=q$ on the hypotheses there. Let $s\to\infty$ in the preceding divisibility class, and
$$
            s\le c_* m\log m,\qquad
       0<c_*<\frac{2}{3|\log z|}.
$$
Then
$$
    \delta_s\ge \big[2(180\cdot4096)^3\big]^{-1/4}
                     z^{3s/(8m)}                                 \tag{4}
$$
eventually. In particular this gives a strictly positive necessary excess for **every fixed positive physical seed side** $s/m\to r$, also when $r$ is large. It requires no positive-time limit for the mark.

Indeed use [AT43 (2)](thin43.md) at side $s$ with an arbitrarily small fixed $\epsilon>0$. Eventually $s\le\beta_m^{2-\epsilon}$. By the separate seven trials and Bernoulli,
$$
 \eta_s\le2304 D_*,\qquad
 D_*=\exp\{C_\epsilon (s/w)\log(2w)/\beta_m\}-1,\qquad
 w=\lfloor\min(s/8,\beta_m^{1-\epsilon/2})\rfloor.
$$
We have $s/w\le C(1+m^{\epsilon/2}\log m)$ and $\log(2w)=O(\log m)$. Hence $\eta_s=O_\epsilon(m^{-1+\epsilon/2}\log^2 m)$. Choose $\epsilon$ with $1-\epsilon/2>3 c_*|\log z|/2$. Then $\eta_s=o(z^{3s/(2m)})$, giving (4) by (3). A fixed number of light electric charges counted only **in aggregate** would not give this conclusion. One needs a witness for each character because of the Fourier cancellation in LC43 §5.

In particular any $s$ satisfying LC43 (9) and the corresponding charged slack must have $z\le 2^{-2m/s}$ by (2), hence $s/m\ge2\log(2)/|\log z|$. This additional exclusion for small physical seeds and (4) at arbitrary fixed size do not rule out a sufficiently small heat at larger size. If $\sqrt{\beta_m}/s$ grows faster than $\log^{16}(2\beta_m)$ the stronger [PW43](power43.md) obstruction already applies. RH41 does not place the crossing in that regime. A gapped scalar of fixed energy $E>0$ has $u=e^{-E}$ and can give a positive (1) with a decaying heat excess. A hidden component with energy tending to zero contributes almost nothing to $q_m$ because of the factor $(1-u)^2$. The undifferenced late heat still detects it.

## 3. The same reading on two different trees

Here is a separate improvement for identification of the observable. Retain all local hypotheses of [WB43 §§1–5](bccheck43.md) and [BC43](cross43.md), writing $\lambda=\sqrt\beta$. For each sufficiently small fixed $\delta>0$ the **two-tree** conclusion now holds on
$$
             \lambda^{9/10}\le m\le\lambda^{16/15-\delta}.          \tag{5}
$$
Namely on a fixed multiple of the side-$m$ lift, take the two allowed corner trees, including their $O(\log m)$ signed runs on the incoming paths from a common root, and the scaled imaginary faces $F_x^T$ of BC43. For any deterministic face weights $|w_x|\le C m^{-2}$ on their overlap,
$$
     \mathbb E\left|\sum_x w_x(F_x^T-F_x^{T'})\right|=o(1).
$$
Use the shortest period divided by $m$ tending to infinity on even tori, including the stationary order of BC43.

First the single-rectangle bound [AT43 (1)](thin43.md) holds on any three chosen axes of these even tori, including the time direction. Require only $b\le\beta$ and $4b$ at most the shortest period. In FC43 and the YS43 displacement each chosen transfer period is even and long enough. The dyadic paths embed, the only union is over the two endpoints and height of a child rectangle in a fixed region, and the induction interchanges two of the three axes. No equal-period comparison is used in this part of AT43. Thus for any fixed $\eta>0$ and a coordinate rectangle of larger side at most $C m$,
$$
                \|1-U_{\rm rect}\|_2 \le C_\eta m^{1/2+\eta}/\lambda .
$$
Choose $1/(2k+2)<\eta/2$, failure exponent $q=4$ in AT43, and absorb its fixed logarithms since $m\ge\lambda^{9/10}$. The bad set costs at most twice the square root of its probability. Sorting the signed runs of the two prefixes and an internal connector costs at most fixed powers of logs by the rectangle-swap argument of WB43. There is no winding in the lifted comparison. Backtracking pieces cancel exactly.

Take $M\asymp\lambda^{5/6-\kappa}$ dyadic as in WB43 with $0<\kappa<\min(\delta/4,1/120)$. The open chart coupling, local path estimate, TB41 cell second moment and WB43 (10) only involve scale $M$ and polynomially many relevant cells, so their hypotheses are unchanged. In WB43 §5 replace **only the raw loop estimate** for comparing the two prefixes. On a patch the internal chart connector still costs $O_{\log}(\sqrt M/\lambda)$ and unifying the two outer rotations now costs $O_{\log}(m^{1/2+\eta}/\lambda)$ in second norm. Charge this against the original cell second norm before replacing either packet by its linear differential. The same chart and deterministic weights then cancel the two linear terms. There are $O((m/M)^4)$ patches with boundedly many cells each, and their weight relative to the local tests is $O((M/m)^2)$. Thus the total first norm is bounded by
$$
       O_{\log}\left((m/M)^2
                    (\sqrt M+m^{1/2+\eta})/\lambda\right)=o(1).
$$
Indeed the exponent is at most $-5\delta/2+2\kappa+16\eta/15<0$ for $\eta<\delta/2$. This proof does not extend the **signed coexact** conclusion beyond WB43. The latter pays an additional $m/M$ on differentiated patch weights and gains from counting coarse seams.

In MC35 the function $v$ has Lipschitz constant at most the fixed frequency parameter by the sphere integral. It is equivariant under a common rotation. The bridge can be included as a signed run. In (5), changing either allowed packet tree to a common tree therefore changes the bounded mark in first norm by $o(1)$ uniformly in translations within the lift. Averaging, applying the finite filters, and pairing with the bounded reflected partner preserve this error by telescoping. The conclusion applies to the **value** of the filtered reading. It supplies neither a bound on motion of the first crossing under perturbations nor a law on exact forms. In particular the Gaussian comparison in [XR42](cross42.md) cannot be inferred from tree agreement.

The sources and targeted searches are those of MC35, RH41, LC43, AT43, BC43 and WB43 in their respective sections. [Finite diagnostic](seed43.py) and [log](SEED43.txt) check the scalar filter, direction of the dyadic inequality, rates and sensitivity. Same-family working argument, with no empirical input or independent standing.

## 4. Taking the pressure secant closer to the long end

The following improvement uses seedcheck43's variable secant. For $m\ge2$ replace the fixed aspect $\tfrac12$ by a side-dependent rational $\alpha\in[1/2,1)$, used at the first comparison only. With $w=s/m$ we get
$$
 \boxed{\quad \delta_s^4+\eta_s\ \ge\
       c_0\,\frac{z^{w+1}}{(1+w)^3},\qquad
       c_0=\frac{e^{-5}}{2^3(113\cdot131072)^3} .\quad}              \tag{6}
$$
Thus under §2's coupling hypothesis for every fixed $0<c_*<1/|\log z|$ and growing $s\le c_*m\log m$ as above,
$$
                 \delta_s\ge c_q\,(1+s/m)^{-3/4}z^{s/(4m)}            \tag{7}
$$
eventually, with $c_q=(c_0z/2)^{1/4}$. This recovers the exponential dependence of a single level at energy $|\log z|$ up to a polynomial cost and a small constant. It gives no lower bound on the spectral edge.

Write $M=M^{000}$ as in §1, $a_\alpha=1-\alpha$, $u=\alpha^{-1}-1$ and for $v=s$ set
$$
        H_v=\log M_{\alpha v}(v),\qquad J_v=\alpha^{-1}H_v-\log M_v(v).
$$
Choose $\alpha s$ integral, so both trace lengths are integral. Both quantities are nonnegative by monotonicity of the heat. For $v\le n'\le 2v$, even $n'$, the same pressure secants give
$$
 \log M_{\alpha v}(n')\le
  (n'/v)^3 [1+(1-v/n')/u]^3 H_v
              \le 8\, a_\alpha^{-3} H_v.                          \tag{8}
$$
In detail, per-site pressure rises by $J_v/v^4$ from the cube to the one-shortened-side rectangle, the same in any axis. **Take time to infinity first.** Its exact drop is $x_0=v^{-4}\log M_v(v)$ and $J_v/v^4+x_0=H_v/(\alpha v^4)$. With accumulated drop $x$, extending another period to $b\ge v$ costs at most $(1-v/b)(J_v/v^4+x)/u$ by the secant. Thus the updated $J_v/v^4+x$ costs a factor at most $1+(1-v/b)/u$. This applies at infinite time by first using finite time and taking its limit. Take three spatial extensions to $n'$ and bound the one-short-side pressure at the new cube by the original shortened pressure. Multiplying by $\alpha v(n')^3$ gives (8) since $1+1/u=1/a_\alpha$. Dividing only the original difference by $u$ and leaving the accumulated drop unchanged would incorrectly keep a bounded constant as $\alpha\uparrow1$.

Set $n'=\min(n,2s)$ and $t=\alpha s$. If $n\le 2s$, (2) gives $M_t(n')-1\ge z^{\alpha w}$. If $n\ge 2s$, the usual aspect-$1/2$ argument of §1 starting at **side $2s$** gives
$$
 M_s(2s)-1\ge d_{2s}/2\ge z^w/8192 .
$$
Here $d_{2s}\le2\log M_s(2s)$ and we remove one ordinary vacuum vector from the common heat. For every remaining weight take power $\alpha$ and sum. Subadditivity gives
$$
 M_t(2s)-1\ge (M_s(2s)-1)^\alpha\ge z^{\alpha w}/8192.
$$
Combining the cases gives $\log M_t(n')\ge z^{\alpha w}/16384$ using $\log(1+x)\ge x/2$ on $[0,1]$ at the lower witness. Consequently (8) implies $H_s\ge a_\alpha^3 z^{\alpha w}/131072$. This comparison changes the secant only on one spatial enlargement. It pays the inverse cubed distance from one, avoiding repeated losses along the variable-aspect chain.

Now let $\omega=(4\alpha-1)/3\in[1/3,1)$, $X=\delta_s^4+\eta_s$ and assume $\delta_s\le1$. Use [LC43 §5](liftcheck43.md) on each of the seven unprojected magnetic traces, interpolating between $s/4$ and $s$ with weights $1-\omega,\omega$ to reach $\alpha s$. The neutral excess is bounded by $\delta_s^{4\alpha}$ by powering. Therefore
$$
 M_{\alpha s}(s)-1\le\delta_s^{4\alpha}
              +56(1+\delta_s)^{1-\omega} X^\omega\le113 X^\omega,
 \qquad H_s\le113 X^\omega ,
$$
since $\alpha\ge\omega$. This yields
$$
 X\ge (a_\alpha^3/(113\cdot131072))^{1/\omega} z^{\alpha w/\omega}.
$$
Choose $a_\alpha=\lceil s/(2+2w)\rceil/s$. Then $1/[2(1+w)]\le a_\alpha\le1/2$ by evenness, $a_\alpha w\le1/2+1/m\le1$, and $(\alpha/\omega-1)w=a_\alpha w/(3\omega)\le1$. Also $1/\omega-1\le4a_\alpha$, so $a_\alpha^{3/\omega}\ge a_\alpha^3\exp(-12/e)\ge e^{-5}a_\alpha^3$ by $-t\log t\le1/e$. This proves (6), trivial also for $\delta_s>1$. Finally use §2 with $1-\epsilon/2>c_*|\log z|$. This absorbs $\eta_s$ into half of (6) including its powers of $\log m$, giving (7). No endpoint at $c_*=1/|\log z|$ is claimed.
