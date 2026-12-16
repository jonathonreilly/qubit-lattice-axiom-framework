# PH36. Signed Fisher zero estimates by averaging the contact order

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, physical36. Same-family exploratory argument. Use [PH35 §1](physical35.md) on the ordinary isotropic four-dimensional SU(2) Wilson torus. We bound one part of the critical signed zero sum without locating, matching or counting its individual charges. This removes an exponential loss on a class of positive transfers. The estimate on the remaining region for Wilson is open.

## 1. Which zeros have to be estimated?

Keep PH35's $n,b,V=n^3b,F_b,H=2\log F_b-\log F_{2b},X_b=\log\operatorname{Tr}\mathcal R^b$, $\alpha,\rho,s,B,f$. In particular $n\ge6$ and $b\ge4$ are even, $B=\alpha^{-1}(\log((1+s)/(1-s))+\pi/2)$, $f(w)=2\alpha^{-1}\operatorname{arctanh}(sw)$ and $\rho=\tanh(\alpha\beta/2)<s<1$. Put
$$
 K=2b,\qquad t=(\rho/s)^2,\qquad 0<p\le1,\qquad
 \theta=1-p+pt,\qquad 1-t\ge 2/K.
$$
Work on the squared disk. For each pair of zeros $\pm\zeta$ in $f(\mathbb D)$ with nonzero signed order take **one** entry
$$
 v=(\tanh(\alpha\zeta/2)/s)^2,\qquad
 d_v=2\operatorname{ord}_{\zeta}F_b-\operatorname{ord}_{\zeta}F_{2b}.
$$
Indeed both partitions are even. Multiplying a positive $j$-link out of $x$ by the central sign $(-1)^{\sum_{i<j}x_i}$ flips every plaquette and preserves probability Haar on these periods. Conjugate entries are both included when distinct. None is in $[0,1)$.

Define
$$
 \Phi(v)=\operatorname{Re}\int_0^t
       \frac{(1-p+p x/v)^{K-1}}{x-v}\,dx,\qquad
 \mathcal A=\{v: |1-p+p/v|>1\}.
$$
Then
$$
 \boxed{\quad
 \left| H(\beta)-\sum_{v\in\mathcal A} d_v\Phi(v)\right|
 \le C_p VB\log(2K)\,\theta^K .
 \quad}                                                     \tag{1}
$$
Since $X_b\le H(\beta)\le2X_b$, this estimates the actual normalized heat. All charges with
$$
 \cosh(\alpha\operatorname{Re}\zeta)\cos(\alpha\operatorname{Im}\zeta)
       \le 1-p                                             \tag{2}
$$
are discarded at the stated cost. To see this, before dividing the square by $s^2$, the expression inside the modulus in $\mathcal A$ is $1+2p/(\cosh(\alpha\zeta)-1)$. Its modulus is at most one exactly under (2). Restoring $s$ takes the convex combination with $1-p$ of weights $s^2,1-s^2$.

For a pair of opposite unit charges in $\mathcal A$ use any joining path $\Gamma$ avoiding $0,t$. Its cost is at most
$$
 t\int_\Gamma\frac{|1-p+pt/v|^{K-1}}{|v|\,|v-t|}\,|dv|.       \tag{3}
$$
Equivalently in inverse coordinates $\xi=1/v$ it is at most
$t\int |1-p+pt\xi|^{K-1}|d\xi|/|1-t\xi|$ along the image. On straight inverse segments the maximum of the base of the power occurs at an endpoint. The signed contributions may be kept together before taking absolute values.

### Proof

The logarithmic derivative $D(u)=\partial_u H(f(\sqrt u))$ is single-valued meromorphic on the disk. PH35 (2) gives $D(u)=O(u^{K-1})$ at zero. Write
$$
 D(u)=h(u)+\sum_v \frac{d_v}{u-v},
 \qquad |h(u)|\le CVB/(1-|u|),\qquad \sum_v |d_v|\le CVB.     \tag{4}
$$
For clarity, PH35's Jensen count inside the radius $3B$ gives the last bound. Its logarithmic derivative calculation before (3) gives the bound on the analytic remainder in the $w$ coordinate after subtracting all the disk poles. In detail, for $d=1-|w|$, each pole pulled back by $f$ differs from $1/(w-w_0)$ by $O(1/d)$ near its preimage $w_0$, by expanding $f'$ on $|w-w_0|\le d/16$. Outside this ball the local inverse estimate in PH35 bounds both terms by $O(1/d)$, also bounding a pulled-back pole with no disk preimage. The analytic term from the larger circle costs $O(V)|f'(w)|=O(VB/d)$. Combining the $\pm w_0$ poles and dividing by $2w$ proves (4) on $|u|\ge1/2$. The remainder is analytic at zero by evenness, so the inner bound follows by the maximum principle.

If $h(u)=\sum_{j\ge0}h_j u^j$, the contact therefore proves a collective inverse moment bound
$$
 \left|\sum_v d_v v^{-j-1}\right|=|h_j|\le CVB(j+1)
 \qquad(0\le j\le K-2).                                    \tag{5}
$$
Use the coefficient circle of radius $1-1/(j+2)$. Individual summands can grow exponentially. In particular, adding absolute costs for all early pairs before using the contact can be expensive.

For every $0\le k\le K-1$ subtract the first $k$ Taylor terms from $h$ and from every pole. The removed terms sum to zero. The pole remainder is $(x/v)^k/(x-v)$. Average these **identities** over $k$ with binomial weights of parameters $K-1,p$. This gives the integrand in (1) for all the poles and the following analytic remainder at $0\le x\le t$, by Cauchy's formula with $R=1-1/K$,
$$
 \oint_{|u|=R}\frac{h(u)}{u-x}(1-p+p x/u)^{K-1}\frac{du}{2\pi i}.
$$
The circle integral of $|du|/|u-x|$ is $O(\log(2K))$, by splitting at angle $1/K$ and using the chord bound elsewhere. From (4) the cost integrated in $x$ is at most
$$
 CVBK\log(2K)\int_0^t(1-p+p x/R)^{K-1} dx
 \le C p^{-1}VB\log(2K)\theta^K ,
$$
since $R^{-K}$ is bounded. The same identity holds with an arbitrary polynomial of degree at most $K-1$ taking value one at one, using its coefficients as the averaging weights in both kernels.

For $v\notin\mathcal A$, $|v|\ge p/(2-p)$ and $\operatorname{Re}(1/v)\le1$. Consequently $|x-v|\ge |v|(1-x)$ and
$|1-p+p x/v|\le(1-x)(1-p)+x=1-p+p x$. Each such charge costs at most
$C_p\theta^K/[K(1-t)]$ after integration. Now (4) proves (1).

Finally, the primitive of the $k$th pole remainder from 0 to $t$ has real part
$$
 \log|1-t/v|+\operatorname{Re}\sum_{j=1}^k(t/v)^j/j.
$$
Its differential is the real part of $t(t/v)^k\,dv/[v(v-t)]$. Binomial averaging proves (3), with the real primitive extending across intervening real points other than $0,t$. No choice of a common complex logarithm on the path is needed.

## 2. The physical period and a lower test on Wilson

Take [MC35 (9)–(11)](matching35.md) with its D15 and BL27 hypotheses, $a=1/m$, $n\asymp m^{1+h}$, $h>1$, $L=n/m$, and even $b$ with $ab\sim A\log L$ for fixed $A>0$. Write $\gamma=\limsup\log(2+\beta_m)/\log m\le4$. For a fixed real $c$ use
$$
 \alpha=(\log m-c)/\beta_m,\qquad s=1-(1-\rho)/\log L .
$$
Then $1-t\sim4e^c/m$, $B=O_c(\beta_m)$, and the entire error in (1) is at most
$$
 L^{\,3+(4+\gamma)/h-8p e^c A+o(1)}.                         \tag{6}
$$
At $c=0$ the loss compared with PH35's zero-free exponent is a factor $p$ in the decay rate. In return no estimate on the zeros satisfying (2) is required.

There is a signed obstruction even for strips with asymptotic width ratio one. Let $q$ be MC35's fixed squared norm and $E_q=\log(4/q)/4$. MC35's orthogonal vector of norm at most one and return $q/4$ at $4m$ gives
$X_b\ge\frac12(q/4)^{b/(4m)}$ by one eigenvalue. Thus for any fixed $p>0$ in the stated range and any fixed $c$ such that
$$
 8p e^c A>3+(4+\gamma)/h+A E_q
$$
one has eventually
$$
 \sum_{v\in\mathcal A} d_v\Phi(v)\ \ge\ \tfrac14(q/4)^{b/(4m)}.       \tag{7}
$$
This is a lower bound on the signed sum after cancellation. It requires no assumed asymptotic beta function. The strict inequality may require $c>0$, so the conclusion is not asserted for all parameters at $c=0$.

Conversely if the larger of the exponent in (6) and an upper exponent for the active signed sum is $e<0$, then
$e^{-ab E_1}\le e^{X_b}-1$ gives $\liminf E_1\ge-e/A$ in physical units on the whole gauge-invariant vacuum complement. For each $0<d<-e/A$, eventually every vector $v\perp\Omega$ there obeys
$$
 \langle v,\mathcal R^{j+k}v\rangle\le e^{-dak}\langle v,\mathcal R^jv\rangle
 \qquad(j,k\ge0).
$$
This is uniform in the waiting time, overlap and cutoff-dependent vector. In a matched reconstruction with convergence of vacuum-subtracted translated Gram forms on a dense generating family, first pass at fixed physical times, then use the spectral theorem and density. A second zero direction would violate that inequality. A bound with $0\le e<1$ instead suffices for [GA30.5](activation30.md) and only the phasewise consequences of MC35 under its hypotheses. Neither the needed central estimate nor physical identification follows from (1).

## 3. Why a signed filter can matter

Consider a product of $3n^3$ symmetric two-state transfers with eigenvectors constant and alternating, and eigenvalues
$$
 \cosh^4(Dz/2),\qquad R_0^{-4}\sinh^4(Dz/2),\qquad D=R_0/2.
$$
Use $R_0=1$ except on a fixed number $J$ of factors with distinct parameters near 2. These are comparison models outside Wilson theory. Their real kernels are strictly positive. The partition at period $b$ is entire and bounded in modulus by $\exp(2b|z|\sum D)\le\exp(6V|z|)$ for large $n$, by the positive coefficient majorant. Every eigenvalue ratio starts with $(z/4)^4$, giving the precise PH35 (2) coefficient. Put $\beta=2\log m$, $\alpha=1/2$, $p=1/2$, $c=0$ and take $s$ as in §2. The unit factors have no zeros in the open strip. A near-2 factor at period $b$ or $2b$ has zeros with
$$
 |\tanh(R_0 \zeta/4)|=R_0 .
$$
For $R_0=2$, put $w=\tanh(\zeta/4)$ and $\xi=w^{-2}$. The double-angle formula gives $|1+\xi|^2=|\xi|$, so
$$
 |(1+\xi)/2|\le(1+\sqrt5)/4<1.
$$
This persists with strict slack for all nearby $R_0$ in the closed strip $|\operatorname{Im}\zeta|\le\pi$. Indeed the level sets there stay in a common compact region away from zero since the modulus tends uniformly to one at large absolute real part. The level equation written with $\sinh,\cosh$ has no pole solutions. Scaling $\xi$ by $s^2$ preserves the strict bound. Hence $\mathcal A$ is empty, and (1) bounds $X_b$ by $L^{3+4/h-4A+o(1)}$. The actual unit factors have physical energy tending to 8 and the near-2 factors have energy tending to infinity.

For this same choice of disk both PH35 (1) and its arbitrary pairing estimate (1a) can cost $\exp(\Omega(b))$ even though (1) here gives a vanishing upper bound when $4A>3+4/h$. To verify the count, near angle $\pi/2$ the roots are
$$
 \zeta(R_0,y)=4 R_0^{-1}\operatorname{arctanh}(R_0 e^{iy}),
 \qquad y=(2j+1)\pi/(4b)\ \text{or}\ (2j+1)\pi/(8b).
$$
At the center the imaginary coordinate $4\arctan(R_0)/R_0$ decreases strictly in $R_0$ and the angular derivative is real nonzero. This is a bi-Lipschitz chart on a small closed rectangle. Use a smaller rectangle in its interior. Uniformly there the only possible roots for the near-2 parameters come from the larger chart, since $y$ is recovered modulo $2\pi$ by the argument of $\tanh(R_0\zeta/4)$. The two angular grids are disjoint and separated by at least $\pi/(8b)$. Fix $J$ distinct parameters in the smaller interval. In PH35's original unsquared disk this supplies at least $c_0 J b$ distinct unmatched zeros, each of modulus $\le r_0<1$ and distance at least $c_J/b$ from every opposite charge for large $b$. The constants $c_0,r_0$ are independent of fixed $J$.

Each such zero costs at least $-\log((1/2+r_0)/(1+r_0/2))>0$ in $G(1/2)$. Choose $J$ large enough to exceed $4b\log2+b$ in total. In (1a) if any such charge is paired, its length is at least $c_J/b$ and its minimum modulus at most $r_0$, hence its weighted cost is exponential. If none is paired the displayed $G$ loss persists. The mechanism also explains why a single copy in a finite diagnostic need not defeat the contact term.

### Retaining the full leading exponent

One can even take $p\uparrow1$ in a family that defeats both estimates on the original disk. The constants of (1) are uniform for $p\ge1/2$ by its proof. Start afresh with $3n^3$ unit factors and append $J=\lceil\delta^{-2}\rceil$ factors, where $\delta=1/\log m$. Keep $\alpha=1/2$, $\beta=2\log m$, $s$ and $b$ as above. For equally spaced $\delta_j\in[\delta,2\delta]$ including the endpoints put
$$
 H_0=2\arctan(2),\qquad D_j=H_0/(\pi-\delta_j),\qquad
 \lambda_{j,+}=\cosh^8(D_jz/2),\quad
 \lambda_{j,-}=2^{-8}\sinh^8(D_jz/2).
$$
The new factors start at order $8b$ in the normalized trace and cost $O(b\log^2 m)$ extra in its unnormalized exponential type. Thus the order-$4b$ coefficient and the type bound used above still hold.

The relevant roots satisfy $\tanh(D_j\zeta/2)=2e^{iy}$ for the two grids $(2l+1)\pi/(8b)$ and $(2l+1)\pi/(16b)$. The quotient $(1+2e^{iy})/(1-2e^{iy})$ has argument of absolute value
$$
 H(y)=\pi-\arctan(4|\sin y|/3)\ge H_0
$$
and absolute log modulus at most $\log 3$. Since $D_j<1$ eventually, only the principal branch can be in the strip $|\operatorname{Im}\zeta|<\pi$. There $|\operatorname{Re}\zeta|\le2$ and $\pi-2\delta\le|\operatorname{Im}\zeta|<\pi$. Consequently $\operatorname{Re}\cosh(\zeta/2)\le\delta\cosh(1)<2\delta$. Taking $p=1-2\delta$ discards every one of these roots by (2) and yields $X_b\le L^{3+4/h-8A+o(1)}$.

On $|y-\pi/2|\le c_1\sqrt\delta$ with $c_1>0$ sufficiently small, $H(y)-H_0=O(c_1^2\delta)$, so the depth below the top edge is between $\delta/2$ and $2\delta$. Since
$$
 1-|\tanh(\zeta/4)|^2=
 \frac{2\cos(\operatorname{Im}\zeta/2)}
 {\cosh(\operatorname{Re}\zeta/2)+\cos(\operatorname{Im}\zeta/2)},
$$
the original disk moduli after division by $s$ are $1-\Theta(\delta)$. The map from $(D,y)$ to $\zeta=2\operatorname{arctanh}(2e^{iy})/D$ has independent imaginary and real derivatives at $(H_0/\pi,\pi/2)$. All upper strip roots approach this chart because $H$ has a strict minimum there on the positive sine half. The two grids are disjoint, and $\delta/J\gg1/b$, so these roots are distinct and separated from opposite charges by $\gtrsim1/b$, also after mapping to the disk. At least order $Jb\sqrt\delta$ such roots each cost $\gtrsim\delta$ at $1/2$ in PH35. Hence the old unpaired log loss exceeds the contact by order at least $b/\sqrt\delta$. Pairing even one of them in PH35 (1a) costs at least $\exp(\Omega(b\delta))$ including its prefactor $r^{4b}$. This comparison only concerns these estimates on the specified disks. It illustrates the distinction between many unmatched zeros and their effect on physical heat.

**Falsification tests.** Adjoin one more two-state factor with eigenvalues $\cosh^8(z/2),\sinh^8(z/2)$. The order-$4b$ coefficient is unchanged, but its physical energy $-8m\log\tanh(\beta/2)\sim16/m$ tends to zero. Its log heat tends to $\log 2$, so the active sum cannot be omitted when (6) tends to zero. An overlap squared $L^{-12}$ with that mode plus a unit fast weight at physical energy tending to 8 can pass a fixed early test. After physical waiting time $3\log L$ the ratio over one more physical unit tends to one. A static extra sign has exact ratio one. Finally the massless Bose control of GA30, with the zero oscillator already removed, contributes at least a constant times $(L/\log L)^3$ to log heat. The stronger vanishing test excludes both obstructions, whereas GA30.5 alone permits a single hidden sign.

## 4. Search, verification and next estimate

The branch search used PH35 (1)–(8), MC35, GA30, [CP34](period34-common.md) and [the round 35 source record](sources35.md). GitHub default-branch searches for “signed zeros Taylor”, “Blaschke Fisher heat”, “Fisher zeros Wilson symmetry thermal” and open PRs for “Fisher zeros” and “pressure Wilson thermal” returned no matching result. Literature search revisited David Gamarnik's [graph interpolation discussion](https://arxiv.org/pdf/2011.04915), pp. 1–3, and Yannick Meurice and coauthors' [finite-size Fisher zeros](https://arxiv.org/pdf/1210.6969), pp. 1–3. For the elementary binomial idea in Euler–Knopp summation see Paul Erdős, [On a high-indices theorem in Borel summability](https://www.renyi.hu/~p_erdos/1956-06.pdf), p. 265. No summability theorem or empirical zero location enters.

[Finite diagnostic](physical36.py) and [output](PHYSICAL36.txt) test the pole restoration and its derivative in rational arithmetic, the loss on individual inverse moments, the angular control and a tiny delayed overlap. Finite tests give no uniform Wilson estimate or independent verification. Next estimate the remaining signed contributions in (3) with $\operatorname{Re}\cosh(\alpha\zeta)>1-p$, including those close to the real path. An absolute count from PH35 (4) is still extensive there.
