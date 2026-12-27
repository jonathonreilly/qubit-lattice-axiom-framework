# OC227. Observed scalar dimension and a common late projection

27 December 2026 UTC. Same-family working proof for the stationary cylinders of [VT226 §§1–2](tower226.md). Use ordinary isotropic pure Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, fixed $0<\beta<\infty$, infinite time first on periodic spatial cubes of volume $V=s^3$. Take the true Perron-normalized physical transfer $P$ in stationary coordinates. Work throughout in the spatial translation invariant sector, optionally imposing signed spatial permutations and trivial spatial center character. Use the corresponding symmetry averages of contractible marks. Let $H$ be any fixed real even exact time-bond mark of [SA219p (5)](skew219p.md), $|H|\le1$, $Z_j$ its spatial average on bond $j$ and $X_j=f(Y_j)=\mathbb E[Z_j\mid Y_j]$ on row $Y_j$. Constants may depend on $H,\beta$. Write
$$
 S=I-P,\quad Q_t=1_{[0,t]}(S),\quad R_E=1_{[0,E]}(-\log P),\quad
 r=\operatorname{rank}R_E,\quad 0<E\le1 .
$$
Zero ratios have infinite energy. All counts include the Perron state when in range. Sections 2 and 3 use different notions of dimension. Only §3 tests arbitrary incoming directions.

## 1. A relative bound near rare values

For any integer $T\ge1$ put $a=\sqrt{V/T}$. For every positive weight on $[-1,1]$ with $\operatorname{Lip}(\log w)\le a$,
$$
 \boxed{\quad
 \mathbb E\, w(X_0)\exp\!\left(ca^2\max_{0\le j\le T}|X_j-X_0|^2\right)
 \le C\mathbb E\,w(X_0).\quad}                                      \tag{1}
$$
No minimal probability of a value interval appears. This uses the **exterior** form of [VT226b (4)–(5)](tower226b.md). Its two nonnegative exterior row functions can differ, with cost the product of their second norms. Indeed normalize each one separately in the operator bound there and in Hölder over colors.

First prove (1) for $Z$. Write $D_k=a\max_{0\le j\le T}|Z_{kT+j}-Z_{kT}|$ and $A=\mathbb E\,w(Z_0)e^{cD_0^2}$. On $D_{-1},D_1\le2D_0$,
$$
 w(Z_0)\le e^{3D_0}\sqrt{w(Z_{-T})w(Z_{2T})}.
$$
Now drop the event. Given the inner slab of bonds $0,\ldots,T$, replace the two outer square roots by their conditional means on $Y_0,Y_{T+1}$ respectively. The sides are independent given the slab by the finite row factorization. Each mean has squared norm at most $\mathbb E w(Z_0)$. Use the exterior Gaussian maximum bound with these ends. Integration of the tail costs $C\mathbb E w(Z_0)$ for sufficiently small fixed $c>0$. If $D_k>2D_0$ for a neighbor $k=\pm1$, then
$$
 w(Z_0)e^{cD_0^2}\le w(Z_{kT})\exp(D_k+cD_k^2/4)
 \le \tfrac14 w(Z_{kT})e^{cD_k^2}
$$
when $D_0$ is larger than a fixed constant. Bounded $D_0$ costs $C\mathbb E w(Z_0)$. By stationarity the two exceptional terms cost at most $A/2$ together. All quantities are finite at fixed parameters, so absorb them.

At $T=1$, reflection and conditional Jensen on the previous bond, independent of the next given their common row, give
$$
 \mathbb E\,w(Z_0)e^{cV|Z_0-X_0|^2}
 \le \mathbb E\,w(Z_0)e^{cV|Z_0-Z_{-1}|^2}\le C\mathbb E w(Z_0).
$$
This applies to every weight above since $a\le\sqrt V$. On $\sqrt V|Z_0-X_0|\le K$, $w(X_0)\ge e^{-K}w(Z_0)$ and fixed large $K$ retains at least half the weighted mass. Thus $\mathbb E w(Z_0)\le C\mathbb E w(X_0)$. Under weight $w(Z_0)$, on $D_0\le u$ replace it by at most $e^u w(Z_j)$ at any $0\le j\le T$. For $u\ge1$ the weighted mass of $a\max_j|Z_j-X_j|>u$ is therefore bounded by
$$
 C(e^{-cu^2}+(T+1)e^{u-cTu^2})\mathbb E w(Z_0).
$$
Together with the bound for $D_0$ this gives Gaussian tails for the required maximum. The weight change to $w(X_0)$ costs at most $e^{a|X_0-Z_0|}$, absorbed by Cauchy and the one-step estimate. Integration proves (1), reducing $c$.

One consequence strengthens [VL220x (4)](lag220x.md). For $\rho_s(z)=\sqrt V\,\mathbb E e^{-\sqrt V|X_0-z|}$ and absolutely continuous $F$ on $[-1,1]$,
$$
 V\mathcal E(F(f))\le C\int |F'|^2\rho_s\,dz,\qquad
 \mathcal E(v)=\langle v,Sv\rangle.                                \tag{2}
$$
Indeed use Cauchy along the increment $\Delta=X_1-X_0$. On its segment $V|\Delta|\le C\sqrt V e^{-\sqrt V|X_0-z|+cV\Delta^2}$ and (1) applies. If $\Pr(X_0\le z<X_B)\ge p>0$ throughout an interior interval $(l,u)$, take $F'=\mathbf1_{(l,u)}/\rho_s$. Then $2p\int F'\le\mathbb E|F(X_B)-F(X_0)|\le\sqrt{2B\mathcal E(F(f))}$, giving $\int_l^u \rho_s^{-1}\le C B/(Vp^2)$. If $B\le KV$ and $X_0$ converges in law to $\nu$, this requires
$$
              \int_l^u \frac{dz}{d\nu_{\rm ac}/dz}\le C K/p^2.
$$
Indeed $\rho_s\,dz\to2\nu$ against compactly supported interior tests, and the reciprocal integral is the supremum of $2\int\phi\,dz-\int\phi^2\,d\mu$ over continuous compactly supported tests for the corresponding measure $\mu$. This follows by completing the square and density if $dz/d\mu\in L^2(\mu)$, and by the unboundedness of integration against Lebesgue measure on these tests otherwise. The older exponential-moment allowance for a multiplier of $\nu$ can matter. A density proportional to $|z|\log(e/|z|)$ on $(-1,1)$ fails this reciprocal test through zero while multiplication by $\log(e/|z|)$ has a finite small exponential moment and makes the reciprocal locally integrable.

## 2. The vacuum test needs only the dimension seen by one row histogram

Fix sufficiently large $M$ and $h=M/\sqrt{VE}$. Use cells $I_i=[ih,(i+1)h)$ with masses $\pi_i=\Pr(X_0\in I_i)$ and normalized indicators $e_i=\mathbf1_{I_i}(f)/\sqrt{\pi_i}$, omitting empty cells. One may discard any set of cells $U$ of total mass $\delta$. Put
$$
 n=\sum_{i\notin U}\|R_E e_i\|^2,\qquad L_0=\sqrt{VE}/(1+n).
$$
This is a trace against the projection on the retained cell indicators, at most $r$. At any $0<d\le1$ there is a real $1$-Lipschitz $g$ with $g(0)=0$, $\|g-\mathrm{id}\|_\infty\le d/4$ and
$$
 \boxed{\quad V\mathcal E(g(f))\le C\big(e^{-cdL_0}+\delta\big).\quad}  \tag{3}
$$
One can upper bound $n$ by $e^2\sum_{i\notin U}\Pr(X_t\in I_i\mid X_0\in I_i)$ at $t=\lceil1/E\rceil$, since $P^t\ge e^{-2}R_E$.

To prove (3), let $\eta_i=\sum_j e^{-|i-j|}\pi_j$. Retain as good those $i\notin U$ with $\pi_i\ge\epsilon\eta_i$ for small fixed $\epsilon>0$. Set $T=\lceil A/E\rceil$ and $J_i=I_{i-1}\cup I_i\cup I_{i+1}$. For good $i$, (1) with $w(z)=e^{-|z-ih|/h}$ shows
$$
 \Pr(X_0\in I_i,X_T\in J_i)\ge\pi_i-Ce^{-cM^2/(A+1)}\eta_i.
$$
Here $M\ge\sqrt{A+1}$, $w\ge e^{-1}$ on $I_i$ and $\mathbb E w(X_0)\le e\eta_i$. The same probability is at most $(\|R_E e_i\|+e^{-A})\sqrt{\pi_i e\eta_i}$ by the spectral split. Choose $A$ large after $\epsilon$, then $M$ large. This forces $\|R_E e_i\|\ge c_\epsilon>0$, so there are at most $Cn$ good cells.

Writing $G$ for the good set and $W_{ij}=e^{-|i-j|}$ gives $\pi\le\mathbf1_{G\cup U}\pi+\epsilon W\pi$. Choose $\epsilon\sum_j e^{-|j|/2}<1/2$ and iterate. The kernel $\sum_{k\ge0}\epsilon^k W^{k+1}$ has uniformly bounded column sums even weighted by $e^{|i-j|/2}$, by the triangle inequality. Thus $\sum_{\operatorname{dist}(i,G)>b}\eta_i\le C(e^{-b/2}+\delta)$, using infinite distance to the empty set.

For $dL_0$ sufficiently large set $b=\lfloor c_0 dL_0\rfloor$ with $c_0$ small. Set $g'=0$ on the cells within $2b$ of $G$ and one elsewhere. The removed length is at most $(4b+1)h Cn\le d/4$. A change needs either a starting cell farther than $b$ from $G$ or a jump of at least $bh$. In the former case (1) at $T=1$ charges $V|\Delta|^2$ at most $C\eta_i$ in expectation on cell $i$. In the latter it charges at most $Ce^{-cVb^2h^2}$ in all. Sum and use the pair formula. Bounded $dL_0$ permits $g=\mathrm{id}$ by (1).

Consequently [VT226 (1)](tower226.md) holds with $e^{-cdL_0}+\delta$ in place of its exponential, by its reversible maximal argument applied to $g(f)$. On the identification inputs of VT226 §3, for $0<q_s<1$,
$$
 L_0\to\infty,\quad \log^+(1/(Vq_s))=o(L_0),\quad\delta=o(Vq_s)
 \quad\Longrightarrow\quad
 \|1_{(0,q_s]}(S)f\|^2\longrightarrow\operatorname{Var}_\rho(\xi(H)).
                                                                    \tag{4}
$$
Indeed the norm above $q_s$ is at most $d/4+\sqrt{C(e^{-cdL_0}+\delta)/(Vq_s)}$. Take sides first, then $d\downarrow0$. The finite vacuum is simple. The right side uses the original ergodic decomposition, without selecting a component. Empty discard is always allowed. Modes invisible to this histogram pay nothing here.

## 3. The same late spectral projection for all incoming directions

Here use the bounded selfadjoint bond operator $B$ denoted $X$ in [BT226 §§1–3](bond226.md), after stationary conjugation. It differs from the actual row multiplier $M_f$. We use two estimates of that note,
$$
 \|(B-M_f)Q_t\|\le C\sqrt{V^{-1}+t},\qquad
 |\langle v,[F,[F,P]]v\rangle|\le {C\over V}\sum_i l_i^2(Wp(v))_i, \tag{5}
$$
where $F=F_0(B)$, $l_i=\operatorname{Lip}_{I_i} F_0$, $p_i(v)=\|\mathbf1_{I_i}(B)v\|^2$ and now $W_{ij}=e^{-\gamma|i-j|}$ for fixed $\gamma>0$. Use continuous piecewise linear $F_0$ and $h=M/\sqrt{VE}$, increasing $M$ if necessary. The second estimate comes from the tilted kernel blocks of BT226 (3)–(4). It applies even to $v$ outside a low band.

Fix small $\alpha>0$. Let $b_i$ equal one on the closed cell, taper linearly across its neighbors and vanish elsewhere. Call $i$ active if some $v\in\operatorname{ran}Q_{\alpha E}$ gives a **nonzero** $y=b_i(B)v$ with $\mathcal E(y)\le(E/4)\|y\|^2$. Denote this set by $D$, $k=|D|$ and $L=\sqrt{VE}/(1+k)$. Normalizing one witness per active cell gives $\|R_E y\|^2\ge1/2$ for each unit witness since $1-e^{-E}\ge E/2$. Within each residue class modulo three they are orthogonal. Thus $k\le6r$. This counts positions occupied by some low direction and need not count the multiplicities within them.

For inactive $i$ use
$$
 \mathcal E(Fv)=\operatorname{Re}\langle F^2v,Sv\rangle
                  +\tfrac12\langle v,[F,[F,P]]v\rangle .
$$
With $F=b_i(B)$, bound the first term by $(E/8)\|Fv\|^2+(2/E)\|FSv\|^2$ and use (5). For $v\in\operatorname{ran}Q_{\alpha E}$ this gives
$$
 p_i(v)\le C M^{-2}(Wp(v))_i
          + C\alpha^2\sum_{|j-i|\le1}p_j(Sv/(\alpha E)).             \tag{6}
$$
Summing first without weights shows $D$ cannot be empty for large $M$ and small $\alpha$. Next multiply by $e^{\gamma\operatorname{dist}(i,D)/2}$ and sum. The supremum of the weighted sum of $p_i(v)$ on the low unit ball is finite at fixed side by boundedness of $B$. Active cells contribute at most one. The other terms cost at most $C(M^{-2}+\alpha^2)$ times that same supremum, since $Sv/(\alpha E)$ stays in that ball. Absorption bounds the supremum by two. This is what permits arbitrary linear combinations and arbitrarily small supports.

As in §2 flatten the identity within $\lfloor c_0 d L\rfloor$ cells of $D$, $0<d\le1$, using the identity for bounded $dL$. For the resulting $F=F_0(B)$, $\|F-B\|\le d$. By (5) and the exponential weight, for every unit $v$ in the low band and every real $u$,
$$
 |\langle e^{iuF}v,[F,[F,P]]e^{iuF}v\rangle|
 \le \varepsilon,\qquad \varepsilon=C V^{-1}e^{-cdL}.
$$
Indeed the rotation preserves **all** $p_i(v)$, and the exponential moment bounds the sum of $(Wp(v))_i$ outside the flattened cells by $C e^{-cdL}$. For a unit $v\in\operatorname{ran}Q_a$ with $a\le\alpha E$, the nonnegative function $\mathcal E(e^{iuF}v)$ starts at most at $a$ and has absolute second derivative at most $\varepsilon$. Taylor at either sign bounds its initial derivative by $\sqrt{2a\varepsilon}$. Taking the supremum of the selfadjoint form of $i[S,F]$ yields
$$
 \|Q_a[S,F]Q_a\|\le\sqrt{2a\varepsilon},\qquad
 \mathcal E(Fv)\le C a+\varepsilon .                               \tag{7}
$$

Let $0<b\le1/V$ and let $N$ be the number of **distinct** spectral points of $S$ in $[b/2,b]$ in the chosen sector. Suppose for each mark under test
$$
 L\to\infty,\qquad \log(2+N)+\log(1/(Vb))=o(L).                   \tag{8}
$$
Take $t$ at the midpoint of a longest empty subinterval there. Its length is at least $b/(2(N+1))$. Use any $b\le a\le\alpha E$. Between $Q_a-Q_t$ and $Q_t$ the commutator estimate in (7) bounds the off-diagonal block of $F$ by $2(N+1)\sqrt{2a\varepsilon}/b$. Indeed integrate $e^{-uS}(Q_a-Q_t)[S,F]Q_t e^{uS}$ over $u\ge0$. The integral is the desired block by differentiation and the two exponentials together cost at most $e^{-ub/(2(N+1))}$. Higher levels cost $\sqrt{(Cb+\varepsilon)/a}$ by (7) with incoming energy at most $b$. Thus
$$
 \|(I-Q_t)M_f Q_t\|
 \le C\sqrt{V^{-1}+b}+d+
 {2(N+1)\sqrt{2a\varepsilon}\over b}+
 \sqrt{(Cb+\varepsilon)/a}.                                        \tag{9}
$$
Take $a=\min(\alpha E,b e^{\sqrt L})$, so $a/b\to\infty$. Pass to the limit at fixed $d$, then $d\downarrow0$. By adjoints and polynomial approximation, this **same** $Q_t$ commutes asymptotically in operator norm with every continuous function of every fixed finite list satisfying (8). No mark enters the choice of $t$. This conclusion applies to normalized inputs after any prior wait. It does not bound the dimension left orthogonal to observed functions.

In particular $r\log(2+r)=o(\sqrt{VE})$ suffices for $b=V^{-1}\exp(-\sqrt{\sqrt{VE}/r})$, improving the fourth-root condition of [VT226b §6](tower226b.md) at genuinely late times. Here $N\le r$ eventually. If only a higher cut tending to zero is needed, $r=o(\sqrt{VE})$ suffices. Take $b=(r+1)\sqrt{E/V}=o(E)$, $a=\sqrt{bE}$, $F=B$, and $\varepsilon=C/V$ directly from (5) and the rotation argument. In (9) we may take $d=0$ for this choice of $F$, with $b\le a\le\alpha E$ eventually, and $(r+1)\sqrt{a/V}/b=(b/E)^{1/4}\to0$.

## 4. How the tests can fail

* Reproduce a hidden-spectrum check with the two-well chain of [VT226 §5](tower226.md), $V=\ell^2$, $B$ multiplication by $(i-\ell)/\ell$ on $0,\ldots,2\ell$ and $H$ the mean of this reading on the two adjacent rows. Then $\|B-M_f\|\le1/\ell$. The second part of (5) follows directly from the nearest-neighbor entries, since jumps have size at most $V^{-1/2}$. At $E=1/25$ there are two levels for large $\ell$. Write $g=1-\lambda_2\asymp4^{-\ell}$. The norm of the projection of $B1$ onto the second level tends to one by symmetry, variance tending to one, energy $O(1/V)$ and the fixed third-level loss. Tensor with independent hidden fair sign chains. Both $n$ in §2 (the observed trace) and its histogram law are unchanged. The active count in §3 stays bounded since $I-P_{\rm base}\otimes P_{\rm hidden}\ge S_{\rm base}\otimes I$. Expanding any witness in a hidden eigenbasis gives some nonzero base witness under the same bound, with input still in the base low band.
* Set $b=1/V$. Give hidden signs ratios $\exp(-2^j g/4)$, $0\le j<J$, where $2^J g/4>2/V$. For **every** $t\in[b/2,b]$, take $k=\lfloor-4\log(1-t)/g\rfloor$. The binary digits supply a hidden eigenvector of ratio $e^{-kg/4}$. Tensoring with the base vacuum puts it in $Q_t$, tensoring with level two puts it outside since $-\log(1-g)>g/4$. Thus the norm on the left of (9) stays near one at every cut. Dropping the distinct-spectrum condition from (8) fails for the operator hypotheses. These are comparison chains only. The unaugmented two-well chain itself passes (8) yet has a static limiting sign. A finite check on the spacing construction uses $\ell=2$. The odd block is $\frac1{16}\bigl(\begin{smallmatrix}15&1\\4&11\end{smallmatrix}\bigr)$ by the two edge conductances, giving $g=(3-2\sqrt2)/16$. Already $J=8$ gives $2^Jg/4>1/2$.
* For a gapped product of independent signs of ratio $e^{-M_*/m}$ the centered norm after $\lceil mt\rceil$ is at most $e^{-M_*t}$. Below the first level $r=1$. For the free massless Bose comparison with the zero oscillator omitted and dispersion comparable to $|p|$ at small grid momentum, opposite momenta yield order $V$ scalar pairs below every fixed small positive threshold after cubic averaging. A single coordinate independent of this factor sees none of those excitations.

**Use and next test.** At each fixed cutoff test the normalized histogram returns of §2 and the vanishing left side of (4) on the same sides, for the determining family and invariant-space inputs of VT226 §3. A principal unresolved estimate is the late vanishing even with small observed dimension. The positive edge still needs a separate upper, for example $o(V)$ scalar rank on each compact interval in $(0,2M_*/m)$ in lattice units under [SR225 (1)](scalar-rank225.md) with [GA30](activation30.md). Then at $\beta_m\asymp\log m$ a common $M_*>0$ and simple vacuum would give contraction by $e^{-M_*t}$ on the entire centered local space after $\lceil mt\rceil$ steps, including every normalized surviving vector after arbitrary earlier waits. Passage to a nontrivial interacting total match of those laws requires convergence of the vacuum, centered norms and fixed physical time pairings and strongly continuous limiting time. No such upper, late vanishing or construction has been shown.

**Search and comparison.** Main code queries on Wilson vacuum projection, Wilson low rank and spectral projection commute returned no files. Open PR queries on Wilson vacuum, mass gap spectral projection and Yang Mills gap included #10114 and #10135. No result from them enters. For the weighted step compare Matthias Keller and Felix Pogorzelski, [Agmon estimates for Schrödinger operators on graphs](https://arxiv.org/pdf/2104.04737), Theorems 3.1–3.2 and proofs, especially pp. 17–20. Their Rellich estimate absorbs a weighted gradient using an eikonal inequality under a Hardy lower bound, with solution and domain hypotheses. Here (6) uses a directly tested local form and geometric summation on the value line. For a trace alternative compare Evans M. Harrell II and Joachim Stubbe, [Trace identities for commutators, with applications to the distribution of eigenvalues](https://arxiv.org/pdf/0903.0563), §2, Theorem 2.2 and proof. Splitting into inside and outside blocks cancels internal terms in a trace. Rotation in (7) avoids summing over the multiplicities. Neither external theorem is used. [Finite controls](observed227.py) check the two-well restriction, the hidden grid and the distinction between observed returns and total heat. No independent verification or priority claim.
