# TS228. Two thin directions force a logarithmic loss of positive Wilson spectrum

27 December 2026 UTC. Same-family working argument. Use the volume-first laws of [MT200 §1](match200.md), ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per face. Infinite time first with both spatial half weights, integrated temporal links and the true Perron divisor, then periodic spatial sides tending to infinity at fixed $0<\beta<\infty$. Import axial reflections, positive axial transfers and [MA53 (2)](match53.md) for all ordered pairs on the same limiting law, as in MT200. Allow mixtures. Refine at inverse spacing $m\to\infty$, including $\beta_m\asymp\log m$ without assuming that calibration gives Yang–Mills theory.

Let $F$ be any gauge-invariant future reading of finite raw second norm. Link endpoints have widths at most $B$ in all coordinates, at most $w$ in **any two** distinct coordinates, $1\le w\le B$ integers. Write $D=B/w$, $R$ for the normalized time transfer, $e=-\log R$ in lattice units, $Q_0=1_{\{0\}}(e)$ and $\Pi$ for raw joint translation invariants. Then for $h>0$, $n\ge c_0 B$,
$$
 \begin{split}
 \|1_{(0,h]}(e)[F]\|^2 &\le C \|F\|_2^2
          {1+\log^+(Bh)\over 1+\log D},\\
 \|(1-Q_0)R^n[F]\|^2 &\le {C_{c_0}\|F\|_2^2\over 1+\log D}.
 \end{split}                                                       \tag{1}
$$
At $B=\lceil Km\rceil$, $w=o(m)$, even arbitrary nonlinear readings of all links in these boxes with $\|F\|_2=o(\sqrt{\log(m/w)})$ lose every fixed positive band and the positive part of every fixed separated return. This includes timelike sheets. There is no restriction on path counts, intersections, resolution, or rare selections within the norm budget. No estimate of $\|\Pi F\|_2$ is implicit.

## 1. Charge a single octave against all intermediate angles

Normalize the raw norm to one. Choose a thin **spatial** coordinate $a$, the other thin coordinate $b$, leaving $c,d$. Use coarse translation strides $w,w,B,B$ respectively, with principal angles $q,p_b,p_c,p_d$. Put the box in the product of the four corresponding intervals starting at zero and split into the sixteen parities about their midplanes. This split will estimate the **raw** $q$ marginal, so translation and splitting in time need no assumption on translated reflected norms. Use unit raw norm on each nonzero piece and restore the squared norms by Cauchy at the end.

Here is the full-cell identity of [MA63 §2](match63.md) with unequal strides $r_i$. Disintegrate the raw angular measure in coordinate $i$ given the other three, of marginal $\sigma$. The reflected joint measure of the piece in direction $i$ is $\sigma(dp)\nu_p(d\lambda)$, $\lambda=R_i^{r_i}$ in spectral coordinates. Its tangential marginal is dominated by $\sigma$ by raw contraction on every tangential translation polynomial, so $\nu_p$ has mass at most one. With parity $s=\pm1$, conditional raw Fourier coefficients at $k\ge1$ are $s\int\lambda^{k-1}d\nu_p$ by reflection at the near end and the full shift of the box. Thus away from angle zero its conditional density relative to probability Haar is
$$
 f_p(v)=1+2s\int {\cos v-\lambda\over 1-2\lambda\cos v+\lambda^2}\,d\nu_p .
                                                                    \tag{2}
$$
Abel summation converges locally uniformly there. If $\lambda$ stays uniformly below one it applies everywhere. For $s=+1$ subtract $f_p(\pi)\ge0$. The remainder has nonnegative integrand
$$
 {2(1-\lambda)(1+\cos v)\over (1+\lambda)(1-2\lambda\cos v+\lambda^2)} .
$$
For $s=-1$, $f_p\le3$ off zero by minimizing the fraction at $\pi$.

Apply this in $a$ for an even piece. Let $\eta$ be its reflected measure of $x=-\log\lambda$ along $a$. For $0<u\le 1/8$ put $A_u=\eta([u/2,u])$. On that octave the cone requires $|p_i|\le C(r_i/w)u$ for $i=b,c,d$ since the one-step momentum is at most $C u/w$. Call the three restrictions $J$. At $u\le q\le 1$ the raw measure restricted to $J$ therefore dominates
$$
                          c A_u\,u\,dq/q^2.
$$
In the reverse direction condition successively in $b,c,d$, keeping $q$. A one-step momentum alias of $q$ has absolute value at least $q/w$. The reverse cone forces $-\log\lambda_i\ge c(r_i/w)q$ on each such conditional transfer. Summing the coefficients in (2) absolutely thus bounds its entire raw density by $C(1+w/(r_i q))$. For $q\ge\max(u,1/D)$ the probability costs of the three restrictions are at most $Cu/q$, $C\min(1,Du)$, $C\min(1,Du)$. Each conditional bound can be integrated with a test ignoring any already removed coordinate. If $\rho$ is the full raw $q$ marginal, then on that range
$$
 c A_u\,u\,dq/q^2\le C(u/q)\min(1,Du)^2\,d\rho(q).
$$
Multiply by $q/u$ and integrate. To cover $D$ near one use the same inequalities over $1\le q\le 3/2$, where the positive numerator is still bounded below by a constant times $1-\lambda$. Hence
$$
           A_u\le {C\min(1,Du)^2\over 1+\log\min(D,1/u)} .           \tag{3}
$$
The logarithm charges one raw norm across disjoint frequency intervals. It assumes no independence. Omitting both restrictions $c,d$ gives $C/(1+\log(1/u))$ even with completely unrestricted extent in those directions, using only the two thin strides.

## 2. Return to physical time

For $0<\delta\le1$, (2) in $a$ gives
$$
 \rho(0<|q|\le\delta)\le C\delta+
 C\sum_{u=2^{-j},\,j\ge3}\min(1,\delta/u) A_u
 \le C{1+\log^+(D\delta)\over 1+\log D}.                            \tag{4}
$$
For the even piece use the positive remainder, bounded by $Cx/(x^2+q^2)$ for $0<x\le1/8$ and by a constant for larger $x$. At $x=0$ the remainder vanishes off zero. For the odd piece use $3\delta$ directly. To see the last inequality assume $D$ large and $\delta\le D^{-1/2}$, since otherwise it is trivial. Terms above $D^{-1/4}$ cost $O(D^{-1/4})$ by the weights. Below that scale the denominator of (3) is comparable to $1+\log D$. Sum geometrically below $1/D$ and above $\max(\delta,1/D)$, counting any intermediate octaves. This proves (4) also for the original reading.

Only joint invariants contribute at the exact coarse angle $q=0$. Indeed the conditional angular density in $a$ is regular there whenever another coarse angle is nonzero by the reverse cone. The remaining common origin has only finitely many one-step aliases. For each axis the raw correlations at large shifts converge by reflecting the disjoint translates and taking powers of the positive transfer. Modulated Cesàro averaging therefore excludes every nonzero point frequency along that axis. Consequently coarse $a$ averaging in raw norm converges to $\Pi F$. The corresponding reflected spatial average is time invariant, since applying $R-I$ costs at most the raw norm of the same averaged time difference, which tends to zero. In particular it contributes nothing on $(0,h]$. For $wh$ small the time cone requires $|q|\le Cwh$ on that band. Domination of the reflected spatial marginal by the raw one proves (1) by (4), with raw contraction for larger $wh$. Integrating the first bound against $2ne^{-2nh}dh$ proves the second.

For real gauge-invariant readings $F,G$ separated by $n\ge c_0 B$ along **any** coordinate, with $G$ anywhere in the opposite half-space, reflection Cauchy now gives
$$
 \big|\mathbb E(FG)-\mathbb E((\Pi F)(\Pi G))\big|
 \le C_{c_0}\|F\|_2\|G\|_2/\sqrt{1+\log D}.                          \tag{5}
$$
Indeed the zero transfer-energy contribution is the limit of the pairing under additional separation, hence its Cesàro average. The raw axial invariant projection equals $\Pi$ by the same angular argument or MT200 (4). Approximate nonlocal half-space $G$ by cylinders. In a jointly ergodic component with the same inputs, peel off the latest factor in any fixed ordered product of readings of modulus at most one with successive time gaps at least $c_0B$. Formula (5) replaces it by its mean with the stated error even against the entire earlier product. Apply also to the reflected list with a positive initial buffer. For $D\to\infty$ such words converge in reflected norm to their products of means. If the phasewise inputs hold almost everywhere in a mixture, integration retains the corresponding phase means, without forcing agreement between phases.

## 3. Sharpness and the missed states

Use the four-dimensional free lattice scalar of [MT200 §6](match200.md) with mass $\mu/m$ for either fixed $\mu>0$ or $\mu=0$. Read a time-zero $N\times N$ square sum divided by $N$ and then by its raw standard deviation. Before the latter division the spectral weight, also giving raw variance, is
$$
 K_N(p_1)K_N(p_2){dp_1 dp_2 dp_3\over 2\sinh\omega},\quad
 K_N(p)=N^{-1}\Big|\sum_{k=0}^{N-1}e^{ikp}\Big|^2,\quad
 2\cosh\omega=2+(\mu/m)^2+4\sum_i\sin^2(p_i/2)
$$
with Haar angles. For $N=m$ the variance is comparable to $\log m$. Indeed $|p_{1,2}|\le 1/N$ has fixed positive kernel mass, giving the lower by integration from $(1+\mu)/m$ to one in $p_3$. For the upper integrate $p_3$ first at cost $C(1+\log^+(1/|p_1|))$, then use $\int K_N=1$, $K_N\le N$ (split at $1/N$). On $|p_{1,2}|\le1/m$, $1/m\le |p_3|\le 2/m$ the unnormalized weight is bounded below by a positive constant in a fixed positive physical band. Hence the logarithm in (1) is sharp on the structural inputs with or without a gap.

For $\mu=0$, $N=m^2$, the variance is comparable to $\log N$ by the same proof. Restrict instead to $|p_{1,2}|\le1/N$, $1/N\le |p_3|\le m^{-3/2}$. A fixed fraction of the normalized weight has $m\omega\to0$ uniformly even though each measure has no atom at zero. Thus unrestricted sheet extent can hide a static contribution. A separate common random sign would defeat deleting the exact invariant term. These controls are not Wilson counterexamples.

**Decision.** For a nonstatic match on these laws, test genuinely three-dimensional spatial smearings, or prove survival with at least the required growing raw norm and control its products. For example a plane average with bounded raw normalization cannot supply the missing nonzero positive-energy vector. The upper gives neither a physical gap nor agreement of unselected Wilson phase means. Arbitrary prior waiting followed by renormalization can magnify arbitrarily small weights.

[Finite checks](thin228.py) test the density subtraction, the shift and the transverse envelopes with and without mass. Same-family review only.

**Search.** Reused MA63 §§2–3, MT200 §§1–4 and [SP203](sparse203.md). Main code searches for Wilson sparse local, maximal correlation and disjoint paths returned no hits. The open Wilson matching PR search included #10131, #9868, #10114 and #10129. No input from them. For a recent contrast see Ruochen Ma, Abhijat Sarma and Cenke Xu, [Mermin-Wagner constraints on local decoherence](https://arxiv.org/pdf/2612.37790), §II, (5), (19)–(30). A product singlet, bounded-range symmetric circuit and bounded charge second moments give a finite-range zero-sum covariance and hence a gradient cost. Logarithmic annuli lower that cost. Their majority amplification further needs independent measurements from separated backward light cones. Wilson reflection supplies a common spectral measure but no such independence. The free control rules out a power gain on these inputs. No decoder, field-theory approximation or external theorem used.
