# VM108. Testing phase means with finite Wilson medians

20 December 2026 UTC. Working argument on [PE55 (1)–(2)](period55.md) and [MI107 §§1–4](mixtures107.md), same family, separate contexts. Their phase, reflection, symmetry, locality and extension assumptions remain inputs. No empirical premise or identification of a physical running.

## 1. A finite comparison for every generating product

Use ordinary four-dimensional isotropic pure Wilson SU(2), probability Haar, at each fixed coupling with a translation invariant infinite-volume law first, decomposed into the ergodic phases $i$ of MI107. Separately use the stationary time law $P_s$ on an even periodic spatial cube, with actual top $\lambda_s$, normalized transition $R_s$ and row probability $\pi_s$. Write
$$
 d=\log\lambda_s-s^3 p,\qquad \eta=1-e^{-d},
$$
with $p$ the infinite-volume log partition per site. By PE55, $0\le d\le14G_s(s/2)/s$ where $G_s(t)=\log\operatorname{Tr}R_s^t$. Also for any larger even $L$,
$$
 d\le\log\lambda_s-(s/L)^3\log\lambda_L+
                  14(s/L)^3G_L(L/2)/L .
$$
Thus upper certificates may use only finite quantities.

Take a real local invariant reading $F$ with spatial and temporal widths at most the even stride $w\ge2$. This can itself be a product. Let $c_i,b_i$ be its mean and standard deviation in phase $i$, with integrated second moment bounded by $B^2$. Place $J^3$ spatial copies at stride $w$ strictly inside the half-side box of PE55, $J$ of order $s/(4w)$ when $s/w$ is large. Let $\bar F$ be their mean at one common time interval $[0,w]$, $M$ any population median under **$P_s$**, and $B_\pm=\{\pm(\bar F-M)\ge0\}$. The phase extension reproduces this record and has standard deviation for $\bar F$ at most $C b_i/J$ by MI107 §4.

The following two ways of obtaining a uniform lower bound $r$ on both phase-extension event probabilities are independent. For each event take the better bound, then the smaller over the two events. If $r>0$, writing $V$ for the variance over phases of $c_i$, we get
$$
       V+|\mu F-M|^2=\int|c_i-M|^2\,d\rho(i)
                  \le C B^2(1-r)/(J^2r).                        \tag{1}
$$
Indeed apply one-sided Chebyshev to the side opposite the phase mean. In particular under $m=1/a\to\infty,\ w=O(m),\ s/m\to\infty$, $J^2r\to\infty$ suffices. Apply separately to real and imaginary parts. For vacuum simplicity use the MI107 hypotheses on a total generating family with convergence of reflected returns at fixed positive physical times. This tests each whole product. If the raw product second moments are unavailable but the factors have uniformly integrable squares, clip the factors first for a two-factor pairing, estimate the error by Cauchy in the mixture, then take the clipping level to infinity after the scale limits.

### A. Compression on the low modes

For either event $B_*$ put $b_*(x)=P_s(B_*\mid X_0=x)$. On flat-neutral gauge invariant rows set $\Pi=1_{[0,\gamma)}(I-R_s)$ for $0<\gamma<1$, and take the least eigenvalue $c_*$ of $\Pi M_{b_*}\Pi$ on its range. This is a finite-dimensional compression by compactness. If $\eta<\gamma$, a valid lower bound is
$$
 r_*=\sin^2\left([\arcsin\sqrt{c_*}
           -\arcsin\sqrt{\eta/\gamma}-\arccos(e^{-wd/2})]_+\right).    \tag{2}
$$
Here take the positive part of the **angle before squaring the sine**.

Indeed the phase extension of PE55 has nonnegative row square-root density $\ell_i$ of unit norm with $\langle\ell_i,(I-R_s)\ell_i\rangle\le\eta$, by PE55 at one step. Its angle to the normalized $\Pi\ell_i$ is at most $\arcsin\sqrt{\eta/\gamma}$. Lift both to $[0,w]$ by evaluation at the starting row. The full extension square-root density $u_i$ has angle to $\ell_i$ at most $\arccos(e^{-wd/2})$ by Jensen and the forward entropy bound of PE55. The angle of a unit vector $v$ to the space supported outside $B_*$ is $\arcsin\|1_{B_*}v\|$, with the obvious convention for a full event. This is at least $\arcsin\sqrt{c_*}$ on the lifted compressed space. The triangle inequality proves (2).

For the first nonconstant loss $g=1-\lambda_2^0/\lambda_s$ in the neutral sector, taking $\gamma=g<1$ retains only constants and gives $c_*\ge1/2$. Consequently $wd\to0$ and $\limsup 2\eta/g<1$ suffice for all such tests. The loss $g$ may itself vanish arbitrarily fast. When a slow factor is invisible to the events, a larger compression may work even if the ratio test fails.

### B. Repeated blocks

For $h>0$ define $K_h v(x)=E_{P_s}[e^{-h1_{B_*}}v(X_w)\mid X_0=x]$. A second lower bound is
$$
                 r_*=\sup_{h>0}\frac{[-\log\rho(K_h)-wd]_+}{h}.      \tag{3}
$$
For $N$ blocks with consecutive shared endpoints, PE55 (2) on the **entire** segment against the subprobability $\ell_i(X_0)\ell_i(X_{Nw})P_s$ and entropy duality give
$$
 \langle\ell_i,K_h^N\ell_i\rangle
   \ge \exp[-N(wd+h\,\Pr_i(B_*))].
$$
Stationarity supplies the mean count. Independence of these blocks under the extension is unnecessary. Take norms and $N$th roots, then the spectral radius formula. A finite upper $\|K_h^N\|^{1/N}$ in place of the radius also suffices. No self-adjointness of the insertion is required.

## 2. Controls and next test

* In a symmetric two-state chain with flip probability $q<1/2$, extensions pinned forever to the two states have $d=-\log(1-q)$ in the path entropy comparison, hence $2\eta/g=1$. Opposite means with zero within-phase variance persist. This shows why the strict margin matters on the path inputs. In contrast, an independent slow switch invisible to an iid fair sign measured at the refreshed block end gives both conditional half probabilities $1/2$ and $\rho(K_h)=(1+e^{-h})/2$, even with arbitrarily slow switching.
* Finite expectations cannot replace medians under just these hypotheses. Let the stationary bad-state mass be $0<\rho<1/2$ with transition probabilities $q\rho,q(1-\rho)$ from good and bad. Adjoin an independent sign $Y$ of one-step correlation $e^{-E/m}$, $E>0$, and take $q=o(1/m)$. Pin good forever, leaving $Y$ stationary. The comparison holds at $d=-\log(1-q\rho)$, $\eta/g=\rho$. The reading $1_{\rm bad}Y$ vanishes in the extension. Its stationary return at $t\sim mT$ is $\rho[\rho+(1-\rho)(1-q)^t]e^{-Et/m}\to\rho e^{-ET}$. Medians of the reading and its two-time product are zero. These are path-law controls, not Wilson examples.
* A fixed positive difference of the limits of two median reflected returns at distinct positive delays would give a nonstatic vector under (1) for those products and a matched strongly continuous reconstruction. Finite medians alone need not give positive Gram matrices. For Wilson first bound the two event compressions for a pair of disjoint conditional bumps and their two reflected products, testing the same scale and normalization. The physical energy upper and identification of the full theory remain separate questions.

There is also a short-running application without the above spectral condition. Assume [MC106 §1](match106.md) for every pair of phases and their equal mixture, including the **raw** Markov and reversal properties for the mixture. This extra hypothesis cannot be inferred merely by taking a mixture of Markov laws. At $m\le\beta^{0.250025}$ tending to infinity and for a fixed smooth local invariant $f$, use $U=m^4\beta f$. At a fixed separated physical translate the mixture covariance is the mean of the two phase covariances plus $(E_iU-E_jU)^2/4$. MC106 gives the same limit with each of the three actual centerings. Hence the scaled phase means differ by $o(1)$ for any such sequence, uniformly over the phases if the hypotheses apply to arbitrary sequences. At the maximal scaling the unscaled difference is $o(\beta^{-2.0001})$. Expanding finite separated words around one such phase centering then gives their common ordered limits. This uses the short-running input with a gapless comparison and gives no positive physical edge.

**Source trail.** Tomohiro Nishiyama, [Theorem 1(a), (8), Remark 1 and §II.D](https://arxiv.org/pdf/2010.13548#page=2), pp. 2, 4–8 including the finite approximation (60)–(64), compares moments by Hellinger distance. Xabier de Juan and Santiago Mazuelas, [Theorems 3.1–3.2 and Appendices A.1–A.2](https://arxiv.org/pdf/2510.07867#page=5), pp. 5, 14–16, use displaced quantiles and Chebyshev. I. Kontoyiannis, L. A. Lastras-Montaño and S. P. Meyn, [Proposition 2 proof, (14)–(15)](https://faculty.eng.ufl.edu/meyn/wp-content/uploads/sites/671/archive/spm_files/Papers_pdf/markovISIT05.pdf#page=5), use conditioning and convexity on paths. No independent-sample, contamination or countable-state theorem is invoked here. Main and open PR searches for Wilson phase variance, pressure and vacuum uniqueness supplied no theorem used here.
