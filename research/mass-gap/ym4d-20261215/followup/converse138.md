# A neutral seed gives the original ordinary clipped test at larger fixed sizes

21 December 2026 UTC. Same-lineage working proof, independent review open. This is a conditional converse with an explicit change of sizes. It gives neither the seed nor its negation. Use the probability Haar, isotropic four-dimensional Wilson SU(2) model of [NP137](project137.md), weight $\exp(\beta\operatorname{ReTr}U_p/2)$ per face up to scalars. On each periodic spatial rectangle use the gauge-invariant transfer $R$ with both spatial halves, all temporal link integrations and division by **its own** Perron top. Use $\theta(t)=\operatorname{Tr}P_0R^t-1$, where $P_0$ averages the eight spatial flat center flips.

## 1. Result and what changes

At any fixed positive coupling suppose one of the following holds for an even $n$.

* [CR137 (1)](critic137.md) gives one cube of side $n$ with $\theta(u)\le1/4$ at $4\le u\le2^{-30}n$.
* [G6 (1)](grid138.md) gives four sorted rectangles from $\{n,6n\}^3$ with $\theta(u)\le1/4$ at one common $8\mid u$, $8\le u\le n/32$.
* The same with the four [GR137](grid137.md) rectangles from $\{n,32n\}^3$ also suffices.

Use the respective arguments, including the crossed positive sums of [P9.3](plateau9.md). On the **ordinary** circle of period $M'=N/2$, side $s=5\cdot2^{30}N$, $N=2^{12}n$, the signed cost for the **whole** row in every fixed reveal order obeys, for sufficiently large $n$,
$$
 C_A(M';s)= E_A\left[1\wedge\sum_{\rm all} D(f_i,h_i)\right]<1/6000,
 \qquad D(f,h)=\int\frac{(f-h)^2}{2(f+h)} .                         \tag{1}
$$
Here $A$ hides one common relative flip and compares against the product of its own marginals, keeping all earlier pins, as in NP137. In particular $10M'=2^{-30}s$ exactly. No charged gap, uniform pointwise bound at a prescribed prefix or minimum probe overlap is assumed.

On a matched family with $n/m\to D_0\in(0,\infty)$ these are **fixed physical sizes**, though the constants are large. They are chosen before refinement. Discarding nonnegative costs, retaining the previous pins, and using [LC135 (3)–(4)](local135.md) with the local and size hypotheses of [FP136 §4](prefix136.md) proves the requested $1/3000$ there **conditional on the seed**. Conversely, at any fixed sizes with that aspect, FP136 on its stated inputs and NP137 give the one-cube seed at $10M$. Thus the two existence questions with freely chosen fixed physical sizes and the common hypotheses imply each other. A shorter physical seed has not been constructed. An estimate only of the log pressure per site would be insufficient for (1).

## 2. A sixth power of the enlargement, at the same period

Let $N=2^j n$, $j\ge3$, $t=N/4$. The three inputs yield
$$
 \theta(t;B)\le\varepsilon=e^{-2N/n}\qquad
                  (\text{all sides of }B\text{ in }[N,6N]).
$$
For CR137 and GR137 use [NF138 (2)](match138.md), or their pre-pressure estimates at $2^j\lfloor n/4\rfloor$ and $2^j 8u$, respectively. These times are at most $t$ and the exponents are at least $2N/n$. For G6 use (2) there at $2^j 8u$. No infinite-volume premise is used for these finite estimates.

For any real $L\ge6$,
$$
 \boxed{\quad L^6\varepsilon\le10^{-7}
 \quad\Longrightarrow\quad
   \theta(t;B)\le L^6\varepsilon
       \quad(\text{all sides in }[N,LN]).\quad}                    \tag{2}
$$
Here is the extrapolation, just once per axis. Fix the current two spectator lengths. Suppose $\theta(t;y)\le h$ on $N\le y\le6N$, with $L^2 h\le10^{-7}$. Use [G6 (3)](grid138.md) at $x=t$ and $2t$, in the second case after powering the two original endpoint bounds to $h^2$. For the nonnegative decreasing top correction of that proof,
$$
 N\kappa(t)\le\tfrac54\sqrt h,\quad N\kappa(2t)\le\tfrac54 h,\quad
 z(t,y)=e^{t\kappa(y)}(1+\theta(t;y))=\tfrac14\sum_i e^{y\lambda_i(t)},
 \qquad \lambda_i(t)\le\kappa(t).
$$
Let $A_k=z(t,(2+2k)N)-1$. Then $0\le A_k\le F=(1+h)e^{5h/16}-1\le1.4h$ for $k=0,1,2$. This uses $\kappa(y)\le\kappa(2t)$, essential to keep a linear error. Each second difference is a sum of nonnegative geometric terms with ratios at most $e^{2N\kappa(t)}$. Through $K=\lceil L/2\rceil-1\le L/2$, each such difference is therefore at most
$$
 e^{(5/4)L\sqrt h}(A_0-2A_1+A_2)\le 2.02 F .
$$
So $A_K\le K F+1.01 K(K-1)F\le1.01 K^2 F\le L^2 h$ by summation, since $A_0\ge0$. Convex interpolation from $6N$ covers through $LN$ and $\theta\le z-1$. Take the three sides in turn with $h=\varepsilon,L^2\varepsilon,L^4\varepsilon$. This proves (2) without changing the period or summing one error per newly admitted length.

In particular with $j=12$ and $L=5\cdot2^{30}<2^{33}$ the bound is at most $e^{-4096}$. On the target cube set $\Delta=1-\lambda_{2,0}$ with $\lambda_{2,0}$ the next neutral one-step eigenvalue or zero if absent. Then
$$
 B_0=1+\theta(t)\le 5/4,\qquad
 t\Delta\ge t(1-e^{-4096/t})\ge2048
$$
eventually. Directly applying this neutral estimate to the ordinary signed law would miss contributions from the seven other characters.

## 3. At most one slow vector per character

Let $\psi$ be the unit positive Perron vector, $P_i$ the real character projections for the eight flips, $(\lambda_i,\phi_i)$ a top unit pair in each nonempty sector, $\phi_0=\psi$. Compactness and positivity are as in NP137. Ignore zero sectors. Pointwise positivity of the transfer kernel gives
$$
 d_i^2=1-\langle\psi,|\phi_i|\rangle^2\le(1-\lambda_i)/\Delta,           \tag{3}
$$
since $|\phi_i|$ is neutral and has Rayleigh quotient at least $\lambda_i$. Compare the scalar norm estimate of A. S. Bandeira, A. Singer and D. A. Spielman, [Lemma 3.3](https://arxiv.org/pdf/1204.3873#page=10). The argument below uses the actual positive kernel.

In **each** character the second eigenvalue is at most $1-\Delta/4$. To see this, take two real orthonormal vectors $f,g$ of that character, $F=(f,g)$ and
$$
 r=|F|,\qquad V=(f^2-g^2,2fg)/r
$$
with $V=0$ at $r=0$. Both $r,V$ are neutral. Each has squared norm two and $\int rV=0$ componentwise. Project $\psi$ off the unit vector $r/\sqrt2$ when pairing with $V$. Cauchy gives $\langle\psi,r\rangle^2+|\langle\psi,V\rangle|^2\le2$. Thus their total energy for $\mathcal E(a)=\langle a,(I-R)a\rangle$ is at least $2\Delta$. For two planar inputs with radii $r,s$ and angle difference $\omega$, the sum of squared distances of their scalar and double-angle images is
$$
 2(r-s)^2+4rs\sin^2\omega\le4|F-F'|^2 .
$$
Apply this to the inputs $F(x)/\psi(x)$ and $F(y)/\psi(y)$ and integrate against $\psi(x)R(x,y)\psi(y)/2$ in spatial Haar measure. Homogeneity and $R\psi=\psi$ give total energy at most $4(\mathcal E(f)+\mathcal E(g))$. For the leading two eigenvectors this implies the second one-step loss is at least $\Delta/4$. The argument includes repeated eigenvalues.

At even $t$, $|P_iR^{t/2}(x,y)|\le P_0R^{t/2}(x,y)$ by the character sum. Thus $\operatorname{Tr}P_iR^t\le B_0$ by squaring and integrating. At $M'=2t$ keep only the leading amplitude in each sector of $R^t$. The discarded fraction of squared Hilbert–Schmidt mass is
$$
 \tau\le8 B_0 e^{-t\Delta/4},                                       \tag{4}
$$
by applying the second-level bound to the remaining $t$ powers and using $\operatorname{Tr}R^{2t}\ge1$.

## 4. Why the common flip can be retained

By orthogonality of characters the numerator of the normalized law $A$ is the pointwise sum of the squared sector amplitudes. With $\mu_i=|\phi_i|^2$, $w_i=\lambda_i^{2t}/\sum_j\lambda_j^{2t}$ the normalized truncated law is $A'=\sum_i w_i\mu_i\otimes\mu_i$. Denote the products of the respective marginals by $H,H'$. Then
$$
 A'\pm H'=\tfrac12\sum_{i,j}w_iw_j(\mu_i\pm\mu_j)^{\otimes2}.
$$
Cauchy in these identities gives
$$
 \begin{split}
 D(A',H')&\le\sum_{i,j}w_iw_jD(\mu_i,\mu_j)^2
          \le16\sum_i w_i d_i^4
          \le \frac{448}{(2et\Delta)^2}.                            \tag{5}
 \end{split}
$$
Indeed $D(p,q)=1-2\int pq/(p+q)\le1-(\int\sqrt{pq})^2$. The square root of the last quantity is the Hilbert–Schmidt distance of the rank-one projections of $\sqrt p,\sqrt q$ divided by $\sqrt2$. Use the triangle inequality through $\psi$ and $(a+b)^4\le8(a^4+b^4)$. Finally use (3), the seven possible nonneutral terms, denominator at least one, and $\max_{x\ge0} x^2e^{-2tx}=4/(2et)^2$.

The full and truncated normalized amplitude vectors have Hilbert–Schmidt inner product $\sqrt{1-\tau}$. Taking pointwise vector lengths therefore gives $\|\sqrt A-\sqrt{A'}\|_2\le\sqrt{2\tau}$. Each full marginal dominates $(1-\tau)$ times its corresponding truncated marginal since the omitted cross terms vanish upon integrating one row. Hence $\int\sqrt{HH'}\ge1-\tau$ and $\|\sqrt H-\sqrt{H'}\|_2\le\sqrt{2\tau}$. Apply [ST134 §1](stopped134.md)'s likelihood-exit argument to the **original** laws ($C_A\le57D(A,H)/4$). The stopped argument uses only the two positive sequential densities and their common $X$ marginal. Since $\|\sqrt p-\sqrt q\|_2^2/2\le D(p,q)\le\|\sqrt p-\sqrt q\|_2^2$,
$$
 C_A\le\frac{57}{4}
    \left(2\sqrt{2\tau}+\frac{\sqrt{896}}{2et\Delta}\right)^2
 <\frac{57}{4}\left(\frac{7}{2048}\right)^2<1/6000 .
$$
For the last line use $8B_0\le10$, $t\Delta\ge2048$. This proves (1). Signs are integrated before squaring the forecast difference at each actual prefix. Neither $A'$ nor any separate pair of per-arc sign draws is used as the actual forecasting law.

## 5. The logarithmic period and the limits

Equation (2) also bounds the full log trace in [GA30 (5)](activation30.md). On any growing even spatial sides $s$ with $s/n\to\infty$, take $N$ the first dyadic multiple of $n$ at least $8n\log(s/n)$. Eventually $L=s/N\ge6$ and $L^6 e^{-2N/n}\to0$. Then $\operatorname{Tr}R^{N/4}\le8(1+o(1))$ by the character comparison. For $n/m\to D_0>0$ and physical side $\mathcal L=s/m\to\infty$, choose an even period asymptotic to $5D_0m\log\mathcal L$. It eventually dominates $N/4<4n\log(s/n)$ and inherits that bound by positivity and monotonicity. This supplies $\delta=0$ there **given the same seeds**. If using [MP112 (4)](match112.md) on raw rare families one still chooses the spatial growth required there. GA30 itself treats bounded or uniformly square-integrable probes, has a zero-momentum exception and does not establish uniqueness.

**The determinant at four smaller sizes.** For the same $N=2^{12}n$ take [FD138 §1](lifts138.md)'s symbols on the G6 shapes from $\{16N,96N\}^3$, this time at period $M'=N/2$ exactly saturating the aspect $M'=(16N)/32$. Their widths satisfy $\ell=2W-1=o(N)$, so $M'-2\ell\ge t$ eventually. By (2) with $L=96$, $\theta(t)\le e^{-4096}$ on all four. Thus FD138 (10) gives
$
 \sqrt{\|(\sqrt G)^*\sqrt G\|}\ \ge
       \frac{1-\sqrt{e^{-4096}/2}}{\sqrt{1+e^{-4096}}}>0.99 ,
$
where both matrix square roots inside the norm denote entrywise roots of the joint symbol law, and the star transposes the first. Hence FD138's determinant is below $-1/8$ uniformly by its product bound. Its forward implication gives the G6 input. This supplies a converse **for existence at some sizes**, even using a saturated output aspect. It does not prove a same-size converse at a saturated input.

For the stronger conditional vacuum result use [NF138 §§1–3](match138.md) and [G6 §1](grid138.md). At each fixed coupling first send the spatial boxes to infinity in that folding and the fixed-cylinder comparisons. On those inputs the seed forces uniqueness among translation-invariant Gibbs laws and a simple invariant vector on the reflected completion. Next take common fixed-time Gram limits at the same calibration, including constants and translates. On strictly buffered families with bounded raw second norm this gives strongly continuous time evolution. The centered physical rate $g$ is at least $1/(2^{18}A_0)$ for the one-cube seed, $5/(16A_0)$ for G6 and $1/(4A_0)$ for GR137, with $u/m\to A_0>0$. In particular $\|T(v)T(w)f\|\le e^{-gv}\|T(w)f\|$ for every centered $f$ and all $v,w\ge0$. This estimate is relative to the waited norm, even if tiny. At cutoff it holds on all the relevant neutral states with the corresponding cutoff rate. MP112's motion hypothesis on the same sequence supplies a nonzero centered vector. Neither that vector nor the inequalities establish interacting Yang–Mills identification, totality in a larger reconstruction or the general compact simple group problem.

## 6. Discriminating controls

* In a zero-deleted massless bosonic gas at physical period $\tau=C\log\mathcal L$ a cube of $c(\mathcal L/\tau)^3$ nonzero modes has $\tau E\le1$. Its log heat exceeds a positive constant times that count, violating GA30.5. At the fixed seed aspect the parity-even excitation alone gives weight at least $e^{-4\pi u/n}>1/4$. The massless gas cannot satisfy the seed. A massive gas has exponentially small occupation at sufficiently large fixed physical period and fixed aspect. A single spatial box exhibiting some decay with no quantitative aspect would not distinguish them.
* An extra neutral energy $E_{\mathcal L}=\mathcal L^{-2}$ adds at most $\log 2$ to log heat. GA30.5 can miss it, and that factor is constant under spatial differences. At a bounded physical seed period it adds at least $1-o(1)$ to the **excess** trace and fails the seed, irrespective of overlap. A two-level centered mixture with weights $1-\epsilon^2,\epsilon^2$ at $g>E$ has ratio of fast to slow squared norm $(\epsilon^{-2}-1)e^{-2(g-E)w}$ after wait $w$. An arbitrarily long wait can expose the slower level.
* The order $(t\Delta)^{-2}$ in the general charge comparison cannot be replaced uniformly by little-oh using only positivity and charge symmetry. On $\{a,b\}$ with counting measure times uniform signs take $\psi=(\sqrt p,\sqrt{1-p})$, $\phi=1_b\chi$ for one nontrivial sign character, $R=\psi^{\otimes2}+(1-2p)\phi^{\otimes2}$, $p=1/(2t)<1/2$. This is strictly positive entrywise and PSD, with zero neutral excess. With $w=(1+(1-2p)^{2t})^{-1}$, $A(aa)=wp^2$ and $H(aa)=w^2p^2$. Reveal the binary coordinate first. Its cost is at least $w(1-w)^2p^2/[2(1+w)]$. The remaining signs are independent. The lower coefficient has a strictly positive limit. This is a reversible control, not a Wilson counterexample.

[Finite diagnostics](converse138.py) use rational bounds for the extrapolation and scalar constants, explicit group kernels, a collapsing neutral mode and a delayed return. The initial route via Newton recurrence on the auxiliary list in J9 incurred enormous constants. The positive second differences in G6 allow (2) instead. A same-family critic examined the extension, double-angle argument and marginal comparison. Using $t=N/4$ avoids placing the target below the original size range for very short seeds. No independent verification. The remaining hard input is the true neutral sum, for example the four projected finite tests in FR138 on the reduced G6 shapes.
