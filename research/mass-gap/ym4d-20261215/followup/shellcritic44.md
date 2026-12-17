# SW44. Conditional first moments for packet lists

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, shellcritic44. Same-family adversarial reading of [SHL44](shell44.md) at [fda44979](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/fda449794c1fca79432287454992ddf421b03f3c), [MW44 §6](matching44.md), [WB43 §5](bccheck43.md) and [EH44 §2](exterior44.md). Conditional working argument on those local Wilson estimates. No independent or formal verification.

In the stationary Wilson law of EH44, fix $0<\delta<1/100$ and take any dyadic $r\to\infty$, $r\le\lambda^{37/36-\delta}$, $n/r\to\infty$. The original SHL44 window also allows its finite even tori. Take a **fixed** list $Z_i=\langle w_i,F^T\rangle$, $1\le i\le k$, with the deterministic supports, trees and $O(r^{-2})$ amplitude bounds there, with actual prefixes from a common root for different trees. Put $V_{ij}=\langle w_i,Pw_j\rangle$ at the actual cutoff and $\nu=N(0,V)$. No lower bound on $V$ is needed. Let $\mathcal E_D$ be the raw exterior in SHL44 (1) for a box containing all the readings with its stated margin. In the dual Lipschitz definition $W_1(\mu,\nu)=\sup_{\operatorname{Lip} f\le1,\ f(0)=0}(\mu f-\nu f)$ with Euclidean distance,
$$
 \limsup\ \mathbb E\,W_1(\mathcal L(Z\mid\mathcal E_D),\nu)
                  \le C_k D^{-2} .                                      \tag{1}
$$
Here $D$ is sufficiently large dyadic and fixed during the cutoff limit. The bound is uniform in the stated array class. In particular the unconditional $W_1$ tends to zero by sending $D\to\infty$ afterwards. Absolute first moments converge to their Gaussian counterparts even for moving arrays. There is no corresponding assertion about second moments.

**Test chosen from the exterior.** Work on a common tree. The stated changes of trees cost $o(1)$ in expected Euclidean norm, hence at most this much on the left of (1) by conditional expectation. Let $J$ be any finite-valued $\mathcal E_D$-measurable selector. For each $i$ take the compact potentials $h_i,l_i$ of SHL44 §4 for $w_i$, and $b_i=dh_i+d^*l_i$. On every support $dh_i=Pw_i$, using a common cutoff equal to one on an enlarged neighborhood of the union. For smooth $g_J:\mathbb R^k\to\mathbb R$ with common bounds on value and first two derivatives, the compact score gives
$$
 \mathbb E\left[g_J(Z)\langle b_i,F^T\rangle
       -\sum_j V_{ij}\partial_j g_J(Z)\right]=o_D(1).                    \tag{2}
$$
The error is uniform in the number of choices. This uses the **proof** of SHL44 (2). On each patch replace the listed cells in all $k$ readings. The change in the multiplier and in its gradient is bounded pointwise by a common derivative bound times the sum of the $k$ absolute reading changes. Thus MW44 (11)–(12) apply with the whole polarized energy, independently of $J$. Both raw interior variations and the independent normal derivative leave $J$ fixed. The chain rule on the substituted list gives the $k$ deterministic pairings against $dh_i$ and the moving path errors summed over just $k$ readings. All these estimates integrate in the original law with the derivative bounds taken before integration. No sum of errors over events of the selector occurs. In the elementary range of EH44 the same chain rule uses its direct first-norm bound for each of the $k$ derivatives. For an infinite exterior, approximate a finite selector by exterior cylinder selectors at fixed cutoff, where all readings are bounded. The dimensions and derivative bounds remain fixed. The shell estimate in SHL44 §4, after absorption at side $Dr$ with slack $\delta/2$, gives
$$
 \limsup\mathbb E|\langle b_i-w_i,F^T\rangle|\le C D^{-2}.              \tag{3}
$$
For the absorption, all selected coordinates are even relative to the corner. Thus the path to $x+e_i$ adds just the final link to the path to $x$, and the reflected base has coordinate $-x_i-1$ in $[-r+1,-1]$. The final link becomes the inverse edge, giving the conjugation of the inverse face and hence the minus sign. The sum of the two readings cancels total weight after the tree change. For that zero-total array the shell contains $O(D^4)$ side-$r$ cells at relative amplitude $O(D^{-5})$, so the term to absorb is $O(1/D)$ times the same-scale supremum. For a general array the relative amplitude would be $O(D^{-4})$, which explains the order in (3).

**Gaussian comparison.** Use the semigroup calculation of [HI39](heat39.md) with the credit there to Robert E. Gaunt, Frédéric Ouimet and Donald Richards. Choose any finite list of anchored unit Lipschitz tests and apply the selector to that list. Smooth each test by the same probability mollifier of radius $\epsilon=D^{-2}$, calling the result $f$. This changes each expectation by at most $\epsilon$. With $Y\sim\nu$ independent set
$$
 g_i(z)=\int_0^\infty e^{-s}\,
 \mathbb E_Y\,\partial_i f(e^{-s}z+\sqrt{1-e^{-2s}}Y)\,ds.
$$
Each $g_i$ is bounded by one with derivatives through order two bounded by $C_k(\epsilon^{-1}+\epsilon^{-2})$. Differentiate the expectation of $f$ in $s$ and integrate from zero to infinity to obtain
$$
 f(z)-\nu f=\sum_i z_i g_i(z)-\sum_{ij}V_{ij}\partial_j g_i(z).
$$
Indeed the noise derivative gives $e^{-2s}\sum_{ij}V_{ij}\mathbb E_Y\partial_{ij}f$ by ordinary Gaussian integration by parts on $Y=V^{1/2}G$ with standard $G$. The other derivative gives $-e^{-s}z\cdot\mathbb E_Y\nabla f$. These are integrable even when $V=0$. Apply (2) to each selected $g_i$, and (3) at unit value bound. The result for the original selected test is at most $2\epsilon+C_kD^{-2}+o_D(1)$ in absolute value after taking expectation, with $\nu$ applied at the same selected index.

Finally take a countable dense list for uniform convergence on compact sets, starting with zero. Such a list exists by equicontinuity and the common bound $|f(z)|\le|z|$ on each ball. At each cutoff choose the index maximizing the conditional difference among the first $N$ tests. The estimate is uniform in $N$ **before** taking the cutoff limit. Increase $N$ at that cutoff and apply monotone convergence. Density suffices since each conditional law almost surely has finite first moment. This gives (1). In particular the tails are uniformly integrable along the cutoff sequence by testing $(|z|-R)_+$ and using the uniformly bounded Gaussian second moments, then increasing $R$. This argument averages over the true exterior. It gives no estimate at a prescribed exceptional boundary.

**Verification and scope.** Analytic controls only. A linear test gives $g$ constant and tests the conditional mean. For $f(z)=\cos(a\cdot z)-1$, $|a|\le1$, at $z=0$ the right side is $1-\exp(-a^TVa/2)$ by integrating $(a^TVa)e^{-2s}\exp(-(1-e^{-2s})a^TVa/2)$, detecting a reversed sign on the covariance term. If $a$ is in the null space the term vanishes. A fixed-test estimate with a separate error on each exterior event would fail the uniform selection step. No independent computation of the Wilson inputs, matching or continuum spectral conclusion follows.
