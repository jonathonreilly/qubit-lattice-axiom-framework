# RD164i. Entropy between a full Wilson cube and its exterior

22 December 2026 UTC. OpenAI Codex. Working argument on [RT163i (1)](return163i.md), [WG164i (1)](ward164i.md) and the Wilson Gibbs filling. Verification pending. Use the stationary four-dimensional SU(2) laws in RT §1. A complete cube $X$ has radius $r$, its outer tangential surface $Y$ has radius $R$ about the same center. All links are observed. Write $\mu_X,\mu_Y$ for the marginals, $\pi=\mu_X\otimes\mu_Y$, $P$ for the joint and $k=dP/d\pi$. Both marginals are probability measures.

## 1. Two directions of comparison

Fix $0<\eta<1/40$, $0<\epsilon<1$. For a sufficiently large constant $D_0$ and all large $\beta$, uniformly for integer radii
$$
             \lceil\beta^{1/5}\rceil\le r,\qquad
             D_0 r\le R\le \beta^{1/2-\eta},
$$
we obtain
$$
 \boxed{\qquad
       D(P\Vert\pi)+D(\pi\Vert P)\le C_{\epsilon,\eta}
                                     (r/R)^{8-\epsilon} .
 \qquad}                                                           \tag{1}
$$
One can include the **whole exterior** from $Y$ out, with its actual law, on the second side. The same kernel is used to extend both measures by conditional independence. Both divergences decrease on restriction. The statement includes the nonlinear interior and arbitrarily unlikely link configurations. It estimates entropy and does not bound the full second moment of $k$.

The following version will be useful. Give $Y$ a positive measure $\zeta$ of mass at most one satisfying, for every fixed $0<a<1$ and some fixed $b>0$,
$$
             \zeta(E)\le C_a\mu_Y(E)^a+e^{-\beta^b}                 \tag{2}
$$
on every measurable set. Then each of the following integrals is at most $C(r/R)^{8-\epsilon}$ with constants also depending on (2):
$$
 \int D(k(\cdot,y)\mu_X\Vert\mu_X)\,d\zeta(y),\qquad
 \int D(\mu_X\Vert k(\cdot,y)\mu_X)\,d\zeta(y).                      \tag{3}
$$
Require absolute continuity here or take the actual everywhere-defined filling. The latter has the required crude bound also off null sets. The same assertion holds on exchanging $X,Y$ and imposing (2) on $X$, with absolute continuity for that version.

## 2. A fixed ratio, with two different tails

Take $R=Dr$ for a large fixed integer $D$. We allow any fixed finite moment order below, choosing $D$ accordingly **before** increasing $\beta$. For $\theta<1$ as close to one as desired,
$$
 P(A)\le C\pi(A)^\theta+e^{-\beta^{b_0}},\qquad
 \pi(A)\le C P(A)^\theta+e^{-\beta^{b_0}}                            \tag{4}
$$
for some fixed $b_0>0$. Indeed use RT (1) with separate padded observations on the cube and surface and the same cutoffs on the single records, with a smaller internal margin. On products integrate the marginal comparisons over sections, using level sets and concavity as in [CA159i §3](curl159i.md). In the Gaussian input the whitened cross norm in Hilbert–Schmidt is $O(1/D)$ by [RP159i §3](return159i.md). Thus both likelihoods have any prescribed fixed moment for large $D$ by the covariance eigenvalues $1\pm\rho_j$, with $\sum\rho_j^2=O(D^{-2})$ [as in CV159i §2](change159i.md). Observation separately on each list preserves the event comparisons. Take all powers sufficiently close to one and lower $b_0$ to absorb the finitely many exceptions. Also $\|P-P_*\|_{\rm TV}+\|\pi-Q_*\|_{\rm TV}=o(1)$ for WG's two laws by RT (1), using its leading constant tending to one in the forward direction and taking the power to one afterwards.

For any radii here the crude bound $|\log k|\le C\beta R^3$ holds by changing the outer tangential pins in the finite filling, counting affected faces in the exponent and normalizer and averaging. Thus all log costs are polynomially bounded. Testing (4) on $k>e^t$ and $k<e^{-t}$ gives exponential tails in $t\ge0$ under **both** measures up to the additive error. In particular for any fixed $p<\infty$
$$
            \int|\log k|^p(dP+d\pi)\le C_p .                        \tag{5}
$$
For the positive tail use also $P(k>e^t)=u$, $\pi(k>e^t)\le e^{-t}u$. Either $u\le2e^{-\beta^{b_0}}$ or $u\le C'e^{-t\theta/(1-\theta)}$. Delete the values with $k>H=\exp(\beta^{b_0}/10)$, setting them to zero in $K$. Then
$$
       0\le K\le k,\quad \int(k-K)\,d\pi\le C e^{-c\beta^{b_0}},
       \qquad \int K^4\,d\pi\le C                                  \tag{6}
$$
by integration to that level, choosing $\theta>4/5$. The deletion is of joint mass, with no estimate replacing $k$ by $K$ in an unbounded square.

For fixed large $D$,
$$
              \limsup_\beta \|K-1\|_{L^2(\pi)}\le C_1D^{-4} .        \tag{7}
$$
Indeed the dual supremum of $2\int f(K-1)d\pi-\int f^2 d\pi$ at $|f|\le M$ misses at most $C/M^2$ in the square by (6). At fixed $M$ transport to the two Gaussian observation laws using (6) and the two variation estimates. Their unrestricted supremum is bounded in the limit by WG (1). Now increase $M$ at this fixed $D$. Only the WG constant enters $C_1$. These sequence bounds are uniform in the allowed radii, by applying them to any violating sequence. Restricting the inner list to its own surface by conditional averaging preserves (6)–(7) with the same mass cost.

## 3. Composing without magnifying an exceptional set

Fix small $\xi>0$, then $D$ sufficiently large in §2 that $\rho=D^{-4+\xi}$ dominates (7) strictly. Use $n=\lfloor\log_D(R/r)\rfloor$ steps, from the cube at $r$ through tangential surfaces of radii $Dr,\ldots,D^n r$, and a final ordinary extension to radius $R$ if needed. Take $D_0=D$. These are Markov transitions by the finite filling, in either order. Interpret densities as integral operators from the next marginal to the previous one. Each exact step is a contraction preserving constants and their orthogonal complements. Its deleted version is a contraction too by domination. Use $K_i$ from (6) on each of the $n$ steps, and let $P_i^0$ be projection off constants on its domain. The signed operator
$$
                       B_i=K_i P_i^0
$$
has Hilbert–Schmidt norm $\le\rho$ by (7). Its difference from the exact centered kernel has integrated absolute value at most $2C e^{-c\beta^{b_0}}$, since removing the row mean costs at most the same again.

The composition of exact centered steps has kernel $k-1$ after the final extension. Replace them by the $B_i$'s. The resulting kernel $b_*$ has second norm $\le\rho^n$, including the final contraction. The integrated absolute error is at most $C n 2^n e^{-c\beta^{b_0}}$: telescope one factor at a time and bound absolute row and column integrals of every other centered factor by two. For the deleted step this follows by subtracting the row mean of a substochastic kernel whose column integrals are also at most one. Therefore
$$
        k-1=b_*+e_*,\qquad \|b_*\|_{L^2(\pi)}\le\rho^n,\qquad
        \|e_*\|_{L^1(\pi)}\le C e^{-c'\beta^{b_0}} .                 \tag{8}
$$
In particular no $n$-fold factor larger than one multiplies the desired main term. Here $n=O(\log\beta)$. The log moments (5) hold for the full ratio as well. Apply (4) at the first step and extend the joint and product by the common remaining transition, using level sets for the conditional event. This gives (4) at the long ratio with the same constants.

## 4. Entropy and changes of marginal

On $1/2\le k\le 2$ the symmetric entropy integrand $(k-1)\log k$ is $\le C|k-1|^2\le C'(|b_*|^2+|e_*|)$ by (8) and boundedness of $|k-1|$ there. The complementary set has both $\pi$ and $P$ masses $O(\rho^{2n})$. Indeed $|k-1|>1/2$ up to endpoints there, so first use (8) for $\pi$, then integrate $|b_*|+|e_*|$ on this set by Cauchy. The exponential error is negligible compared with $\rho^{2n}$. Apply (5) on that set with arbitrarily large fixed $p$. This gives $C_p\rho^{2n(1-1/p)}$ for the entropy sum. First take $\xi$ small and $p$ large to obtain (1) with slack, using $D^n> R/(Dr)$.

Each conditional divergence in (3) is nonnegative, bounded by a polynomial everywhere by the filling bound and has bounded $p$th moment under the corresponding ordinary marginal by conditional Jensen and (5). Its ordinary mean is at most (1). For such a function $f$, of mean $u$, integrate (2) for its level sets up to the polynomial bound. On $[0,1]$ integrate $\min(1,u/t)^a$, costing $O_a(u^a)$. Above one use $\min(u/t,C_p/t^p)^a$, bounded by $C_p^{a\delta}u^{a(1-\delta)}t^{-a(1-\delta+p\delta)}$ for any small fixed $\delta>0$, choosing $p$ large enough for integrability. The integrated exception stays exponentially small. Taking $a$ near one, $\delta$ small and using the slack in (1) proves (3), including its exchanged version. This calculation does not require a bounded density ratio for the changed marginal. An arbitrary fixed pin need not satisfy (2).
