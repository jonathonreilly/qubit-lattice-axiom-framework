# CR60. Failure of the thin annulus exchange and a test using rare returns

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-critic60. Same-family exploratory reading at [0252b892](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/0252b89283a52d0b7b9efa1575f92ca56ecb458f). No independent or formal verification. No framework or empirical premise.

Use [MA59](match59.md)'s two complete reflected records in the volume-first isotropic four-dimensional Wilson SU(2) law, probability Haar, weight $\exp(\beta\sum_p\operatorname{ReTr}(U_p)/2)$. The record marginal is $P$. Write $K$ for the uncentered Markov operator of the artificial draws there. Work on gauge invariants. It is positive semidefinite by reflection, with $K1=1$. For the matching conclusions assume [MA57 §§1–3](match57.md), including the open last crossing $m\to\infty$ with $\|K|_{1^\perp}\|\to q\in(0,1)$. An artificial iteration has no prescribed physical duration.

## 1. Why the annular variant fails on the packet inputs

Let $\lambda=\sqrt\beta\to\infty$. Suppose there is a dyadic $r=o(m)$ with the **fixed-list Wilson packet comparison** of [MA56 §4 or §5](match56.md). For example use $r\asymp\lambda^{4/5}$ under §4 when $m/\lambda^{4/5}\to\infty$, as on the larger initial-signal hypothesis of MA57 §1. More generally use $\lambda^{3/4}\le r\le\lambda/\log^b(2\lambda)$ with the stated large $b$, or the separate range of §5 on its additional inputs. This assumption concerns a smaller scale than the matching scale.

For any of [SW58](swap58.md)'s intermediate cubical annuli of thickness at most $r$, with a face of side comparable to $m$, the mean one-trial acceptance of MA59's **integrated annulus** exchange tends to zero. This includes thickness $4L=O(\beta^{1/4})$ above. The assertion is uniform over deterministic choices and hence their independent randomizations. Consequently for fixed retries $N$ and **any** even $k\ge2$, including growing $k$,
$$
                (p^{\rm ann}_{k,N})^{1/k}\longrightarrow 1.             \tag{1}
$$
This rules out that implementation of MA59 (3) on these premises. Neither the exchange using the exact two-record density nor annuli of macroscopic thickness are covered.

**Proof.** Average over the stationary path edge and fresh auxiliary pair first. The two conditional completions restore two independent Wilson fields. Integrate out the open annuli, leaving law $J$ on two interiors and two exteriors. If $J'$ interchanges the interiors, the ratio in SW58 (2) is $dJ'/dJ$. Condition on both exteriors and cancel both conditional normalizers. The mean acceptance is therefore $\int\min(dJ,dJ')$. On the first interior and first exterior, $J$ gives the original joint restriction, $J'$ gives independent restrictions.

Use a face normal to time. Put side-$r$ packet cells at center times $-2r,+2r$ relative to its inner plane, inside the first interior and outside the first annulus. Take $j$ paired locations along a tangential line at pitch $6r$ in the middle of that face. Every fixed $j$ fits eventually. In each cell use a smooth nonzero nonnegative product bump $w$ supported in the open unit cell, on spatial faces of type $12$. The three-color variable $X$ sums the transported $\lambda\operatorname{Im}U_p$ on a corner tree with weights $r^{-2}w$ at scaled bases. Use the bounded gauge-invariant mark
$$
        h(X)=\int_{S^2}\cos(u\cdot X)\,d\sigma(u)
$$
with probability surface measure. Only links of that cell enter. Common-root prefixes used for comparisons rotate each vector and leave its mark unchanged.

Explicitly the input used here is joint characteristic convergence for every fixed translated list on a common lift, as in [MW47 §1](matching47.md), [SHL44 (1)](shell44.md) with the DLR versions above. The comparison has independent Gaussian colors with scalar covariance given by $dd^*\Delta^{-1}$. On these bumps its continuum multiplier is $(p_1^2+p_2^2)/|p|^2$. Indeed rescale the lattice Fourier variable by $r$, use the symbol with $p_i$ replaced by $2\sin(p_i/2)$ before rescaling, and apply dominated convergence. The multiplier is bounded by one and summation by parts gives arbitrary polynomial decay for the rescaled smooth transforms. Take $\widehat w(p)=\int e^{-ipx}w(x)\,dx$. Each color has variance $v>0$. The cross covariance $c$ across one pair is positive. For $w(t,x)=a(t)b(x)$ integrate the time frequency first to obtain
$$
 c=\int_{\mathbb R^3}\frac{(p_1^2+p_2^2)|\widehat b(p)|^2}{2|p|}
     \int a(u)a(v') e^{-|p|(4+u-v')}\,du\,dv'\,\frac{dp}{(2\pi)^3}>0 .
$$
Averaging Gaussian characteristics over the two spheres gives covariance
$\gamma=e^{-v}(\sinh(c)/c-1)>0$ of the paired marks. Under $J'$ this covariance is zero.

Average the $j$ paired products of marks each centered at $e^{-v/2}$. In the limit their average has mean $\gamma$ under $J$ and zero under $J'$, and variance $\le C/j$ under either. Indeed between pairs $l$ pitches apart each scalar covariance is $O((1+l)^{-4})$ by differentiating $1/(4\pi^2|x|^2)$ twice away from the bump supports. In each product of at most four cosines, expanding into exponentials, deleting those cross terms changes the Gaussian characteristic by $O((1+l)^{-4})$ by the mean value bound. Sum this bound. Thus the event above $\gamma/2$ gives
$$
 \limsup_{\beta\to\infty}\int\min(dJ,dJ')\le C/(j\gamma^2).
$$
Translation invariance removes the location of the face. The other exchanged side works by reflection. Send $j\to\infty$ **after** the cutoff limit. No convergence for growing lists was used. For MA59's symmetric rejection operator $H$ the spectral Jensen bound gives $(\langle1,H^k1\rangle)^{1/k}\ge\langle1,H1\rangle\ge 1-N E[\text{acceptance}]$ by a union bound, proving (1).

## 2. A replacement without a full exchange

For gauge-invariant sets $A$ write $M_A$ for their indicator multiplier. Define
$$
 s=\lim_{p\downarrow0}\limsup_{\rm cutoff}\sup_{0<P(A)\le p}\|M_A K M_A\|,\qquad
 c_j=\lim_{p\downarrow0}\limsup_{\rm cutoff}\sup_{0<P(A)\le p}
                   \Pr(X_j\in A\mid X_0\in A)
$$
using the same stationary artificial path as MA59. With $\Phi(x)=x(1-\log x)$, $\Phi(0)=0$, for each fixed integer $j\ge1$,
$$
       c_j\le s^j\le\Phi(c_j),\qquad s=\lim_{j\to\infty} c_j^{1/j}\le q.   \tag{2}
$$
In particular **one fixed $j$ with $\Phi(c_j)<q^j$ is necessary and sufficient for every centered raw unit near-maximizing sequence to have positive lower first absolute moment.** This criterion also implies uniform integrability of their squares.

For the first bound take $f=\mathbf1_A/\sqrt{P(A)}$. The nonnegative $K^i f$, $0\le i\le j$, have first norm $\sqrt{P(A)}$. The union $B$ of their level sets above one, together with $A$, has probability at most $(j+2)\sqrt p$. Each discarded second norm is at most $p^{1/4}$. Replacing the propagated vectors by $(M_B K M_B)^i f$ therefore costs at most $i p^{1/4}$ by contraction and induction. Take the indicated limits.

For the reverse bound write $z$ for the finite-cutoff event supremum at $p$ and lag $j$. On any nonnegative unit $f$ supported on a set of probability at most $p$, put $F(t)=P(f>t)$. For $0<u<t$ the joint tail at levels $t,u$ is at most $\min(F(t),z\sqrt{F(t)F(u)})$ by positivity of $K^j$ and Cauchy. Integrate twice this bound over the triangle. Below $u=zt$ the first term contributes $z$. Above it set $u=at$ and use $\int t\sqrt{F(t)F(at)}\,dt\le1/(2a)$ by Cauchy. Thus $\langle f,K^j f\rangle\le\Phi(z)$. Replacing $f$ by $|f|$ only increases the form. Spectral Jensen gives the second inequality in (2). Taking roots proves the limit since $\Phi(b^j)^{1/j}\to b$ for $0<b\le1$. Centering a unit vector supported on $A$ costs at most $\sqrt p$ in second norm and gives $s\le q$. If $s=q$, choose nearly attaining vectors on a subsequence of shrinking sets, center and renormalize. Their first norms vanish. Extend to the other cutoffs by arbitrary near-maximizers.

**A whole spectral band.** If $s<h<q$, the band $K\ge h$ maps raw second norm to raw $2+\epsilon$ norm uniformly over all sufficiently late cutoffs for some $\epsilon>0$. Let $U(p)$ be the supremum of $\|M_A f\|_2$ over band unit vectors and sets of probability at most $p$ at one cutoff. For $g=h K^{-1} f$ on this band, $\|g\|_2\le1$. Choose $0<t<1$ and $\delta>0$ with $s+\delta+\sqrt t<h$. Take a set $B$ of probability $p/t$ carrying the largest $|g|$ values. Ties may be split since the Wilson record has a nonatomic gauge-invariant plaquette trace by positive conditional Haar density. For small fixed $p_0$ and all sufficiently late cutoffs, $p\le p_0$ gives $\|M_{A\cup B}K M_{A\cup B}\|\le s+\delta$. On $B^c$, $|g|\le\sqrt{t/p}\,U(p/t)$. Hence
$$
        hU(p)\le (s+\delta+\sqrt t)U(p/t).
$$
Here the last term uses the Markov supremum contraction. Iteration gives $U(p)\le C p^\alpha$ for some $\alpha>0$. Chebyshev now bounds $\int_{|f|>R}|f|^2\le C^2R^{-4\alpha}$ for $R\ge1$, giving the claim by summing dyadic tails. A centered unit near-maximizer has $o(1)$ second norm outside this band by the fixed spectral margin. Its squares are uniformly integrable along the sequence, giving the first-moment assertion and the bounded matching of MA57 §3. Conversely a uniform band bound of this kind forces $s\le h$ by Hölder on $A$ and spectral splitting.

## 3. Tests and decision

* On $d$ independent fair bits with refresh transition $qI+(1-q)\Pi$ per bit, the centered top space is the linear span of the signs. Its unit vectors have fourth moment at most three by expansion. Thus the band test holds at $q^2<h<q$. Yet for the **exact** MA59 exchange even the one-trial acceptance is at most $(1-q^2/2)^d$. Bound the overlap by the affinity and tensorize. For one coordinate the affinity is the trace of the fourth power of the matrix of square roots of joint probabilities, whose squared eigenvalues sum to one and have product $q^2/4$. Hence (1) also holds here. A rare bit of mass tending to zero with persistence $q$ has $c_j=q^j$ by testing its rare value and using the centered norm bound. It defeats (2)'s strict test.
* These are matching tests. A gapped physical level $g>0$ has return ratio $e^{-g\tau}$ at every wait. Adding weights $2^{-l}$ at energies $1/l$ forces the ratio to one at every diverging wait by exponential tilting below each positive energy. Neither a bounded witness nor (1) prices this late loss. [GA30](activation30.md) and MA57 §4 still require an independent heat upper and a specified total matched family.
* I found no failed implication in MA59 (2)–(4) or [CR59 (4)](critic59.md). In the latter the two exceptional tails are under different laws and the Rayleigh comparison uses the square root of a normalized row marginal. In MA59 the nonnegative kernel need not have positive spectrum, so even powers matter. Retire the thin annulus test on the stated inputs. Try bounding $c_j$ by a fixed $z$ with $\Phi(z)<q^j$ for one artificial lag. At finite cutoff the density bound $K\le D$ in MA59 (1) propagates to all $K^j$, so only sets with $z/D<P(A)\le p$ need such a bound. This estimate and the growing last crossing remain open.

**Search and verification.** Default-branch searches “annulus Wilson exchange” and “Wilson small set expansion” returned no matches. Open PR search “Wilson swap” returned [#10172](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10172), and “small set expansion” with “Wilson” returned none. Compare Boaz Barak, Fernando Brandão, Aram Harrow, Jonathan Kelner, David Steurer and Yuan Zhou, [Theorem 2.4, §8 and Appendix B, (B.1)–(B.2)](https://arxiv.org/pdf/1205.4484#page=66) on regular graphs, and Rémi Peyre, [Theorem 3.1 (34)](https://www.normalesup.org/~rpeyre/pro/rech/taumixing.pdf#page=7) on centered mixing. Here the two small-set limits precede the lag limit and the uncentered event estimate is proved directly. [Finite diagnostics](critic60.py) test the comparison formulas. No interacting spectrum is evaluated.
