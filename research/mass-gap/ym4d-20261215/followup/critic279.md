# CR279. Accumulated loss along fresh conditional paths

29 December 2026 UTC. Working obstruction to a growing-depth extrapolation of [CE278 (5)](split278.md), using [RP278 (2)](reciprocal278.md) and the positive bits of [CR278 §2](critic278.md). [Decimal controls](critic279.py). Same-family work. The example has no asserted Wilson locality.

## 1. A fixed fraction of the initial rare population

Let $R=tI+(1-t)vv^*$ on two points, $v=(\sqrt{1-u},\sqrt u)$, $u=t^j=j^{-2}$ and $K=\sqrt R$. Both kernels are strictly positive. Thus the stationary rare probability is $u$ and the circular probability is $(2u-u^2)/(1+u)$. Put $H=\log(1/u)$, $Z=1+u$, and take $k$ equal arcs of integer length $a\ge2$ on one half of the period, with $2ka=j$ and $H=o(k)$. For instance $j=4n^2$ permits either $a=2$ or $a=n$, the latter giving $k=\sqrt j$.

For the fresh law $\mu$, true circle $\omega$ and read $W$ of RP278, every fixed $0<s<1$ gives
$$
 \log E_\mu W^{-s}=-\left(\frac{c_s}2+o(1)\right)uH,\qquad
 c_s=1-\frac{2^s}{1+s}>0,\qquad
 \log Z+2k E_\omega\log\ell=(1-\log2+o(1))uH.                   \tag{1}
$$
Strict convexity of $2^s$ gives the sign. Each edge has the same factor $\ell$ evaluated at that edge.

**Proof.** Set $x=t^a=1-\delta$, $A=R^a$, $L=R^{j-a}$, $g_i^2=R^j_{ii}$ and $\ell_{ih}=L_{ih}/(g_i g_h)$. Multiplying the edge densities gives
$$
 E_\mu W^{-s}= Z^{-s/2}\frac{g^*B^kg}{Z},
 \qquad B_{ih}=A_{ih}\ell_{ih}^{1-s}.                            \tag{2}
$$
In fact the conditional transition is $A_{ih}L_{ih}/g_i^2$, so the remaining factors of $g$ telescope. Here $g^2=(1-u+u^2,2u-u^2)$ entrywise and
$$
 \ell_{00}=1+\frac{\delta u^2}{xg_0^2},\qquad
 \ell_{11}=1+\frac{\delta u(1-u)}{xg_1^2},\qquad
 \ell_{01}=\frac{(1-u/x)\sqrt{u(1-u)}}{g_0g_1}.
$$
Since $\delta\sim H/(2k)=o(1)$,
$$
 \frac{I-B}{\delta}=
 \begin{pmatrix}
 u+O(u^2)&-2^{(s-1)/2}\sqrt u(1+O(u))\\
 -2^{(s-1)/2}\sqrt u(1+O(u))&(1+s)/2+O(\delta+u)
 \end{pmatrix}.
$$
Its larger eigenvalue tends to $(1+s)/2$. Dividing the determinant by that eigenvalue gives the other as $u(c_s+o(1))$. The corresponding unit vector has second coordinate $O(\sqrt u)$ by the second row, hence squared overlap $1-O(u)$ with $g/\sqrt Z$. Both eigenvalues of $B$ are eventually positive. Thus the log quotient in (2) equals $k\log(1-\delta u(c_s+o(1)))+O(u)$, proving the first estimate. In $\sum_{ih} A_{ih} L_{ih}\log\ell_{ih}/Z$ the common diagonal contributes $O(\delta u^2)$, the rare diagonal $\delta u(1+o(1))$, and the mixed terms together $-\delta u(\log2+o(1))$. This proves the last estimate.

## 2. Replication and scope

Use $N=\lfloor1/(uH)\rfloor$ independent bits with the same schedule. Moments multiply and the CE278 information difference adds. The product heat at $j$ tends to one, while the moment tends to $e^{-c_s/2}$ and the difference tends to $1-\log 2$. In particular $e^{-c_{1/2}/2}<(9/10)^{1/4}$ since $2c_{1/2}=2-4\sqrt2/3>1/9>\log(10/9)$. With $N=\lfloor1/(u\sqrt H)\rfloor$ instead, the moment tends to zero and the difference diverges, still with $Z_j^{\rm prod}\to1$. Even $Z_{j-a}^{\rm prod}\to1$ since $t^{j-a}=u/x$ with $x\to1$. A depth factor on this small heat increment can matter. In both cases $\log Z_2^{\rm prod}\le N\log2$ and the first physical excitation has energy $mH/j\to\infty$ if $j/m\to A_0\in(0,\infty)$.

At $s=1/2$ the second moment tends to one in either product. Indeed (2) at $s=1$ lies between $Z^{-3/2}$ and $Z^{-1/2}$ by keeping the Perron term and using $g\ge v$, then by contraction. For the second multiplicity the relative variance of one read grows as $\exp((c_{1/2}+o(1))\sqrt H)$. The variance of the average of $B_0$ independent reads divides by $B_0$, each read requiring $k$ conditional transitions of the entire product. This leaves intact the absolute-error guarantee in CE278.

Conversely an extra independent bit with $t=e^{-1/m^2}$ at the same period, of arbitrarily small positive stationary mass, multiplies the heat by $2-o(1)$. By Jensen and CE278 (4) it multiplies the fresh moment by at most $2^{-s/2}+o(1)$ and by CE278 (1) adds at least $\log2-o(1)$ to the information difference. Spatial differences in [GA30](activation30.md) alone can miss a static factor.

**Decision.** Retire lower bounds approaching one as $Z_j\downarrow1$ uniformly in growing depth for these fresh powers over the stated class. Keep the fixed four-arc RP278 test or change the path law. At the actual isotropic four-dimensional SU(2) tuning the physical Wilson estimate, nontrivial total interacting match, vacuum simplicity and physical edge remain open.

**Source comparison.** Constantinos Daskalakis, Nishanth Dikkala and Nick Gravin, [Testing Symmetric Markov Chains From a Single Trajectory, Lemma 5 (Kazakos), Claim 1 and their proofs in Appendix B](https://proceedings.mlr.press/v75/daskalakis18a/daskalakis18a.pdf#page=8), use a last-step recursion for the affinity of finite Markov laws and the spectral radius of the entrywise geometric mean. Here the two stochastic matrices are $A_{ih}v_h/v_i$ and $A_{ih}\ell_{ih}g_h/g_i$. Their entrywise geometric mean is diagonally similar to $B$ at $s=1/2$. The terminal weight in (2) is essential, and the two stochastic matrices generally lack symmetry. The calculation supplies its own boundary factors and uses no symmetric-chain testing guarantee. Default-branch and open-PR searches for Wilson Markov projection reciprocal transfer and Wilson conditional bridge second moment endpoint found no matching estimate.

