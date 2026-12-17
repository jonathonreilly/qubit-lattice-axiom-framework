# NC45. A shell bound for nearly dependent Wilson packets

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, crcheck45. Same-family adversarial research on [CR45](critic45.md) and [MW45](matching45.md), drafts with SHA-256 starting 4e388c696a05 and 1dd393592a2a respectively. This is conditional on their local estimates and the cited earlier inputs. No independent review or formal standing.

## 1. A weakening of the covariance hypothesis

Use the ordinary isotropic four-dimensional Wilson SU(2) probability with product probability Haar, half trace and action $\lambda^2\sum_f(1-\operatorname{Re}U_f)$. Use the stationary time limit first, at every even spatial side $n$, and the actual Perron normalization. Fix $0<\delta<1/100$. Take dyadic $r\to\infty$, $r\le\lambda^{13/12-\delta}$, $n/r\to\infty$. Use the lists, deterministic arrays, actual signed trees with common root, orientation shifts, and exterior of CR45 §1. In its (1) and its single-list reflected conclusions, including (2), one can replace the lower covariance bound by
$$
                   V\ge c\,\lambda^{-\delta/2} I,\qquad c>0.             \tag{1}
$$
Use the positive buffer, whole color vectors, common color invariance and survival requirements there for the reflected conclusions. For a word treated as a single bounded selection, impose (1) on the entire stack. The proof below uses the enlarged-window costs in CR45 §7. Without MW45 use the original $37/36-\delta$ window instead.

The difficulty is already present for one vector of coefficients $w$ with a large coexact component. Whitening by $V^{-1/2}$ gives covariance identity but increases the amplitude allowance to $C A/r^2$, $A=\lambda^{\delta/4}$. Simply scaling the error of [SHL44 §4](shell44.md) gives $CA D^{-2}$ at fixed $D$. Growing $D$ with $\lambda$ could violate the period margin. Moreover weak compactness of the previous step profiles in ordinary $L^2$ is lost. We treat both issues using the **projected** norm. All counting forms below are on the infinite lattice, on the embedded lift wherever paired with links.

## 2. Localizing a large coexact potential

Consider any whitened row, still denoted by $w$ after combining contributions at their oriented linear bases. Then $P=dd^*\Delta^{-1}$, $\|Pw\|_2\le C$ and $|w|\le C A/r^2$ on a box of diameter $Cr$. Write
$$
 J=d^*w,\qquad h=\Delta^{-1}J,\qquad l=d\Delta^{-1}w,\qquad
                         w=dh+d^*l .
$$
Each component of $J$ sums to zero, and
$$
          |\langle J,b\rangle|\le\|Pw\|_2\|db\|_2
                                \le C\|\nabla b\|_2                 \tag{2}
$$
for finitely supported one-forms $b$, since $db$ is in the range of $P$. Use the scalar lattice Green bounds of [SH40 §2](shield40.md), with further fixed differences by the same annuli. In maximum norm at distances $|x|\ge C_1 r$ from an origin in the support,
$$
 |\nabla^j h(x)|\le C_j r^2 |x|^{-3-j},\qquad
 |\nabla^j l(x)|\le C_j A r^2 |x|^{-3-j}\qquad (0\le j\le 2).       \tag{3}
$$
Indeed in the first pairing subtract the value of the differentiated kernel at the origin of the source and multiply by a smooth cutoff equal to one on the source and supported at radius $O(r)$. Its gradient costs $O(|x|^{-3-j})$ pointwise on $O(r^4)$ sites. The second bound just uses the absolute sum of $w$. Everywhere the two potentials cost $O(A/r)$ and their first differences $O(A\log(2r)/r^2)$ as in SHL44.

Here is an elementary correction to the second bound of (3) where the cutoff changes. Write $u_i=(-1)^{i-1}l_{\widehat i}$ with complements in increasing order, and $\partial_i^- f(x)=f(x)-f(x-e_i)$. For $i<j$,
$$
 (d^*l)_{\widehat{i,j}}
      =(-1)^{i+j-1}(\partial_i^-u_j-\partial_j^-u_i).
$$
In particular subtracting a backward gradient from $u$ leaves $d^*l$ unchanged. Write $R=Dr$ with $D$ sufficiently large. In $s x_i\ge R/8$ with $s=\pm1$ take
$$
 p_{i,+}(x)=-\sum_{k=1}^\infty u_i(x+k e_i),\qquad
 p_{i,-}(x)= \sum_{k=0}^\infty u_i(x-k e_i).
$$
Use the matching sign. The sums converge absolutely, and the backward $i$ difference is $u_i$. For another direction $j$, commute its difference with the sum and replace $\partial_j^-u_i$ by $\partial_i^-u_j$ plus the signed curl. The latter is a component of $-dh$ outside the source, up to sign. Since $|x+sk e_i|\ge (|x|+k)/2$, (3) gives, with $a=(i,s)$,
$$
 |p_a(x)|\le C A r^2 |x|^{-2},\qquad
 |\nabla^-p_a(x)-u(x)|\le C r^2 |x|^{-3}.                            \tag{4}
$$
The same bounds with an additional $|x|^{-1}$ hold for first differences, allowing a margin of several sites. On an overlap of distinct slabs $a,b$, continue outward on ray $a$. Both potentials tend to zero along this ray. Their derivative difference is bounded by twice the second bound in (4), since that ray stays in both slabs. Summing back gives
$$
                         |p_a-p_b|\le C r^2 |x|^{-2}.               \tag{5}
$$
In (5) it matters that both primitives were normalized at infinity.

Choose a smooth partition sampled at scale $R$, subordinate with margins to the eight slabs, summing to one on $0.45R\le |x|\le1.1R$ and zero off $R/3<|x|<2R$. Such weights result from scaled smooth box cutoffs and normalization on a neighborhood of the annulus. Put $p=\sum_a\chi_a p_a$. On the annulus, $\nabla^-p-u$ costs $C r^2/R^3$ by (4)–(5), using the zero sum of the partition differences to subtract any one active primitive. Globally on the enlarged shell, first and second differences of $p$ cost $C A r^2/R^3,C A r^2/R^4$ by (3)–(4) and the product rule. Define $\tilde l$ by replacing $u$ by $u-\nabla^-p$. Thus $d^*\tilde l=d^*l$ everywhere and $|\tilde l|\le C r^2/R^3$ on the cutoff annulus with a fixed margin.

Now multiply $h,\tilde l$ by one common cutoff $\eta$ equal to one up to $R/2$ and zero beyond $R$, with differences $O(R^{-1})$. For $b=d(\eta h)+d^*(\eta\tilde l)$,
$$
 b=w\ \text{on the inner region},\qquad
 |b-w|\le C D^{-4} r^{-2}\ \text{on the shell},                    \tag{6}
$$
with zero error elsewhere. Indeed only the commutators remain there. In particular the shell constant is independent of $A$. The compact potentials divided by $A$ satisfy the size and first-difference requirements of CR45 §3 and MW45 (10). The full $b/A$ has the required face amplitude as well. Against the one common score tree the error in (6) costs at most $C D^{-2}$ in upper-limit first norm by the **ordinary** amplitude estimate on side $Dr$ with slack $\delta/2$. Only fixed $D$ enters the cutoff limit. The infinite sums above are deterministic coefficients. No Wilson links outside the embedded region are used.

## 3. Checking the differential comparison and its costs

I retraced CR45 §§2–4 against [BC43 §2](cross43.md), [WB43 §§3–5](bccheck43.md), [MW44 §§1–2,6](matching44.md), [EH44 §2](exterior44.md), SH40 (8)–(10) and MW45 §§2–5. The following details are important for rescaling.

* For a unit cell array, let $V'$ be the symmetric chart reference and $W$ the cutoff discrepancy, $B=E(W)$ as in WB43 §4. In the derivative of the path sum at $A_{\rm chart}$ minus that at $V'$, the changed face against a path insertion costs $O_{\log}(\sqrt M B/\lambda)$ in the energy dual. This uses $\|Y(A_{\rm chart})-Y(V')\|_2\lesssim B$ in counting norm. The changed path against the face derivative costs the same by the single-path bound. The changed face derivative costs $C M^{-2}\|W\|_2\|v\|_2/\lambda\le CB/\lambda$ for $E(v)=1$. For the remaining double insertion, group by the **later** occurrence $z$ in the telescope with the later suffix fixed at $V'$. The earlier path sum is at most $C_{\log}\sqrt M$ times the energy of its argument. The later sum costs $C_{\log}M$ times the energy of the other argument, by BC43 (4)–(5) on the whole descendant sum. Coincident insertions use the same bound. This gives $O_{\log}(M^{3/2}B/\lambda^2)$, also for a repeated geometric link. Together with BC43 (6) this proves the needed second-norm dual control from $\|B\|_{L^2}\lesssim1$. No fourth moment is required.
* In particular the true reading can remain inside the test throughout MW44 (2). Holding the gauge parameters fixed gives a raw link tangent by SH40 (10). The projected normal differentiation instead holds the raw links fixed and charges the frame derivative by SH40 (8). Thus in CR45 (7) the velocities need only be evaluated, with no derivative of the chart success indicator. Adding all independent projected normals to one raw sample realizes their marginals. If the augmented product of the raw Jacobian and these columns differs from the deterministic covariance by less than half its minimum eigenvalue, the least raw singular value is at least that half divided by the column matrix norm. This bad-rank event is bounded in **raw** probability by the augmented failure probability. Polynomial column bounds suffice.
* The inverse cutoff in CR45 §4 is made on this raw Jacobian. For fixed list size all first and second raw derivatives have polynomial bounds even after whitening, by counting path occurrences. The divergence identity for the cutoff right inverse uses the Wilson density relative to product Haar, with absolute logarithmic derivative $O(\lambda^2)$ per direction. Thus it is enough to smooth at an inverse polynomial width. The Gaussian semigroup then costs only a logarithm for the first derivative of the Stein vector. Every finite exterior selection is fixed in both differentiations. The conditional supremum can therefore be taken at each cutoff as in CR45 §4, with no exceptional-boundary denominator.

For precision on powers, divide all rows and their compact potentials by $A$. After restoring scale, the score and tree changes cost at most $A$ times their unit bounds, the directional derivative errors at most $A^2$ times. These statements concern the actual multiplier with bounded value and polylogarithmic gradient in the whitened variables. Equivalently evaluate its composition with multiplication by $A$ on the divided list and pay the chain-rule factor explicitly. The chart integration error in MW44 (2) is uniform for unit multipliers with polynomial first derivatives. For the shell apply (6) directly.

At $r\le\lambda^{9/10}$ the elementary and intermediate errors of CR45 §3 cost at most $O_{\log,D}(\lambda^{-1/5})$ before rescaling, since $r^4/\lambda\le\lambda^{-1/5}$ in the elementary case and $(r^{3/4}+r^{1/2})/\lambda$ applies in the other. From $\lambda^{9/10}$ through $\lambda^{37/36-\delta}$ use CR45 (8), whose two powers are at most $-19\delta/8$ and $-1/36-15\delta/4$. For the larger window take $r\ge\lambda$, $N=r/M$ as in MW45. In CR45 §7 the two costs in MW45 (9) have powers at most $-21\delta/8,-9\delta/8$. The two in MW45 (13) have powers at most $-3\delta,-21\delta/8$. The actual derivative and frame prices are bounded up to logs by
$$
       N^3/\lambda+\lambda^{\delta/4} N^2\sqrt M/\lambda ,
$$
of powers at most $-1/4-9\delta/4,-1/12-11\delta/8$. Here the true prefix meets only $O_{\log,D}(N)$ patches per cell. The larger $N^5/\lambda$ from summing every prefix in every patch would fail. The score uses the common raw averaged transport only up to the summed compact $b$, so its conversion has no extra hat factor. All the powers remain strictly negative even with $A^2$ and fixed log losses. The same argument applies to a bounded positive-definite whitened covariance with eigenvalues in a fixed compact subset of $(0,\infty)$.

This proves CR45 (1) for the whitened list. Total variation is unchanged under an invertible deterministic linear map, also for each conditional law. Hence the comparison holds at the original covariance in (1) above.

## 4. Reflection without bounded profiles

For the spectral problem whiten each list separately. Its matrix acts on the packet indices times identity on whole color vectors, so the Borel reading in the new variables remains invariant. For smooth compact test one-forms $b$, consider
$$
            \mathcal J_r(b)=r^{-1}\sum_x J(x)\cdot b(x/r).
$$
For any real row combination $t$ of a whitened list, $\|Pw_t\|_2=|t|$. By (2),
$$
        |\mathcal J_{r,t}(b)|\le |t|\,r^{-1}\|\nabla_{\rm lat} b(\cdot/r)\|_2 .
$$
The right side tends to $|t|\|\nabla b\|_2$ and is bounded by $C|t|\|b\|_{C^1}$ after a fixed compact cutoff. Diagonal extraction gives distributional limits $j_t$ supported in a fixed buffered box, with zero total in every component and divergence zero. Indeed the discrete current annihilates lattice gradients, and $r$ times the forward difference of a sampled smooth scalar approximates its gradient with error $O(1/r)$ also in rescaled first differences. Likewise coordinate reflection acts on these currents with its continuum sign. The shifted bases from reflecting the oriented cochains are exact in the discrete pairing and the mesh shifts vanish on smooth tests by the same estimate.

The dual norm of the gradient bound gives
$$
            \|j_t\|_{\dot H^{-1}}^2=
           \int|\widehat j_t(\xi)|^2|\xi|^{-2}\frac{d^4\xi}{(2\pi)^4}
                   \le |t|^2.                                      \tag{7}
$$
Each such current belongs to the completion in [LE44 §2](localedge44.md) on a slightly larger buffered box. Convolve with smooth compact approximate identities, preserving divergence zero and converging in (7) by dominated convergence. To represent any resulting smooth compact solenoidal vector $j$ on a box as $d^*f$, use induction on dimension $d$. In dimension one it vanishes. Integrate the first $d-1$ components over the last variable $s$ to obtain a compact solenoidal vector $\bar j$ in dimension $d-1$. If $d^*\bar f=\bar j$ there, take a smooth compact function $\alpha$ of $s$ of integral one in the same interval, use the tangential components $\alpha(s)\bar f$, and put
$$
      f_{d i}(x',s)=-\int_{-\infty}^s
                     [j_i(x',v)-\alpha(v)\bar j_i(x')]\,dv
                    \qquad(i<d).
$$
With antisymmetry and $(d^*f)_i=-\sum_k\partial_k f_{ki}$ the first components are exact. The last follows by divergence and compact support.

For a reflected list and a translated forward list with gap $k/r\to T\ge0$, the covariance between rows is the current pairing with the scalar Green kernel, since $P=d\Delta^{-1}d^*$. The supports stay separated by the two buffers. With smooth cutoffs to these boxes the kernel tested by $\mathcal J_r\otimes\mathcal J'_r$ is
$$
                         r^2 G_{\rm lat}(x-y).
$$
In rescaled variables it tends to $G_{\mathbb R^4}((x-y)/r)$ off the diagonal, including rescaled first differences in each slot and mixed differences. Use SH40 §2 Fourier annuli of radius $s$ and the smooth periodic remainder. For $a$ differences, $0\le a\le2$, the bound per rescaled annulus after $m$ integrations by parts is $C_m(rs)^{2+a}(1+s|x-y|)^{-m}$, also at $s=1$ for the remainder. The tails sum uniformly on the separated compact boxes with $m>4$. On the finitely many intermediate rescaled annuli use bounded convergence of the rescaled symbols, uniform for phase points on compact sets. Translations converging in physical units are harmless.

Two applications of (2) bound the absolute pairing against a compact kernel $B$ by
$$
              C r^{-2}\|\nabla_{x,{\rm lat}}\nabla_{y,{\rm lat}} B\|_2.
$$
Apply the inequality in the second slot to each first-slot difference, then sum squares. On $O(r^8)$ site pairs this is controlled by the supremum of the rescaled mixed difference. A smooth compact limiting kernel is approximated together with these derivatives by finite sums of separated smooth functions, for instance by Fourier series on a larger torus with smooth cutoffs. This proves convergence of the pairing by the extracted distributional limits. The continuum pairing is exactly the LE44 reflected covariance by the smooth approximation above and the same tensor bound in gradient norm.

Let $Q$ be the matrix in (7) for the limiting rows. The joint comparison limit consists of the one Gaussian field tested on the two separated current lists plus independent Gaussian noises of covariance $I-Q$ on their respective sides. It is nonsingular. A null combination would require the two disjoint currents to sum to zero, hence to vanish separately, and both independent noise combinations to vanish. Each side alone has covariance identity. Thus the comparison covariance of the joint whitened list is eventually bounded above and below along this subsequence. Apply §§2–3 to this joint list, attaching the usual common prefixes to the separately invariant readings. The resulting unconditional total variation convergence permits arbitrary bounded Borel selections.

Weak-star convergence of selected functions in the fixed marginal Gaussian spaces by itself gives no convergence of joint products. Here the nonsingular joint density relative to the product is integrable, so approximate it in first norm by finite sums of products before passing to both weak-star limits. Haar averaging gives an invariant representative. The limiting mark is averaged over its own noise and centered. It is a compact square-integrable singlet in LE44. Its norm and fixed-time returns, including $T=0$, are those of the extracted predictions in the limit. LE44 §§3–4 now give the uniform $C_K E^8$ limiting upper bound, a first even power at least eight for each survivor and CR45 (2) by log convexity at fixed waits followed by the large-wait limit. For sharpness translate the **whole tree** of the [EH44 §3](exterior44.md) sinc example forward a fixed positive physical time as in LE44 §4, since its original corner was at time zero.

## 5. Scope and diagnostics

For example, add a bounded-amplitude coexact array $d^*l_0$ to $\lambda^{-\delta/4}v$ where $v$ is a smooth packet with strictly positive limiting projected variance. The latter term alone sets the covariance. The coexact packet may be read in a different actual frame with the same root. Equation (1) allows a discontinuous test at the small linear scale. At exact cancellation the argument fails. Two copies of one identical packet have a diagonal joint law, and the parity construction in CR45 §6 shows the loss of joint control possible for a singular stack with small perturbations. The phase claim there uses fixed words generating a countable raw algebra and a shift beyond every fixed exterior radius before taking that radius large. It cannot yield a bound on conditional expectations at a prescribed rare boundary. Hidden invariants, noncontractible marks and charged sectors remain separate. No estimate here reaches the positive stationary MC35 calibration.

I used [the round 45 digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md), [the previous handoff](sources44.md) and the passages cited above. Targeted main and open-PR searches for “Wilson coexact shell” returned no matches. A literature screen led to Johanna Jensén, [Wilson loops in lattice gauge theories](https://www.doria.fi/bitstream/handle/10024/185052/jens%C3%A9n_johanna.pdf?isAllowed=y&sequence=2#page=26), p. 23 Lemma 3.24 and §3.6, on the co-derivative Poincaré lemma and Hodge dual. Support of an exact primitive alone gives no amplitude estimate for an approximate primitive on this annulus. The signed difference and ray proof here is elementary. No Abelian Wilson comparison is used.

[Small exact controls](crcheck45.py) test the adjoint signs, outward sums, a failed uncorrected shell and the inflation margins. They give no asymptotic verification. The next mathematical step is to compare two different actual transports of the **identical** linear packet at their first nonzero nonlinear scale. This has zero projected difference and lies outside (1).
