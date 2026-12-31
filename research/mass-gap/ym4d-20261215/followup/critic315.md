# VA315. A thermal row cut forced by a second vacuum

31 December 2026 UTC. Same-family working proof with [finite controls](critic315.py). Use [VE314 §§1–2](vacuum314.md) on [TC310 §§2–3](twocut310.md), including the geometric, stationary Gibbs, angular and pressure inputs there, and [VG264 §§1–3](vacuum264.md). No independent verification or empirical input.

## 1. One reading

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, the same finite positive coupling across all volumes at each cutoff. At large dyadic spatial side $n$ take $b=n/2$. Use both spatial half weights, integrated temporal links, the ordinary full physical transfer $T$, $R=T/\|T\|$ and $D_n=\operatorname{Tr}R^b$. As in [AH313 §1](holes313.md), take independent period-$b$ rows from $\nu(dx)=T^b(x,x)dx/\operatorname{Tr}T^b$ with Haar row reference and set
$$
 c(x,y)=\frac{T^b(x,y)}{\sqrt{T^b(x,x)T^b(y,y)}},\qquad
 H_\tau=E_{\nu^2}(1-c/\tau)_+ .
$$
Use the **fully marginalized** kernel. At any fixed $0<\tau\le1/\sqrt{2}$,
$$
 \boxed{\qquad\limsup_n H_\tau\le \frac{2\tau^8}{(1+\tau^8)^2}
 \quad\Longrightarrow\quad
 \operatorname{Var}(\Pi f)\le C_\tau (\ell/n)^2\operatorname{Var}(f).\qquad}       \tag{1}
$$
The conclusion holds eventually along the sequence on every stationary Gibbs law with joint invariant projection $\Pi$, for raw square integrable readings on dyadic even $\ell$-cubes, $\ell\le n$. At $\tau=1/\sqrt2$ the sufficient upper is $32/289$. No separate heat or ordered-level input is needed. For the conclusion, as usual with a limsup premise, the constant may be taken uniform on a tail by the contradiction argument below.

Use stationary time, then the unselected spatial limit at each cutoff, then the same tuning at inverse spacing $m=o(n)$ on the total buffered match of VG264 §3 with bounded raw second norms on fixed physical supports. This yields a simple vacuum there. Indeed VG264 (3) also bounds the positive band through energy $E$ by $C(\ell E/m)^2\|f\|_2^2$ after removing the exact atom. Pass fixed positive delays first and let the delay grow. This step excludes a new atom from positive levels collapsing in the limit. It needs no lower bound on the probability of a phase.

## 2. What a violation forces

The operator $C$ of kernel $c$ on $L^2(\nu)$ is conjugate to $R^b/D_n$ by the square root of the row density. Thus $0<c\le1$ by the Gram representation and $D_n^{-1}=\|C\|\ge E c\ge\tau(1-H_\tau)$. In particular the heat is bounded.

Suppose the bounded-reading conclusion [VM263 (1)](median263.md) fails along a subsequence. Use VE314 §§1–2 with this bounded heat, without its test (1). After extraction, write $D_n\to D$, $a=1/D$, $C_n=n^4(P_n-P_\infty)\to C_*$ in the ordinary cylinder and bulk pressures. There are two nonnegative unit vectors $u,v$ in $L^2(\nu)$ with
$$
 \|(C-a)u\|+\|(C-ay)v\|+\langle u,v\rangle=o(1),\qquad
 1\ge y\ge e^{-C_*/2}>0,\qquad y(D-y)^7\ge1 .                       \tag{2}
$$
Indeed take the top vectors of $L,H$ there, transported by the positive change of density. The mixed product tends to zero in Hilbert–Schmidt norm. Thus each vector is killed up to $o(1)$ by the other summand of $R^{b/2}$ and both have the displayed residuals for its square in the new units. This uses both positive vectors even if $y=1$, without subtracting one from the other. No symmetry restriction is needed so far.

There is a cut of the row space with limiting side masses at least $ay,a$ respectively and integral of $c$ across it tending to zero. For $S=\{v>d\}$, $T'=S^c$, take $d\downarrow0$ sufficiently slowly that the errors in (2) are $o(d)$. Since $c\le1$, $\int v\,d\nu\ge\sqrt{ay}-o(1)$ and $\int u\,d\nu\ge\sqrt a-o(1)$ by their quadratic forms. The part of the first integral off $S$ is at most $d$, the part of the second on $S$ is at most $\langle u,v\rangle/d$. Cauchy gives the mass bounds. To make the crossing small as well, first choose $h\downarrow0$ so slowly that all errors in (2) are $o(h^{\lceil1/h\rceil})$. Among $d=h,h^2,\ldots,h^{\lceil1/h\rceil}$ choose one with $\nu\{hd<v\le d\}\le h$ by disjointness, as in [RA313 §2](repeat313.md). Outside that layer on $T'$, use $1_S\le v/d$ to get
$$
 \int_{S\times T'}c\,d\nu^2\le h+ayh+\|(C-ay)v\|_2/d=o(1).
$$

## 3. Price the larger square

Pass to limiting side masses $p\le q=1-p$ in increasing order. We have $p\ge ay$, $q\ge a$. Write $s=ay$, so $a^8\le s(1-s)^7$ by (2). The two cross rectangles cost $2pq$ in limiting $H_\tau$. The larger square has kernel integral at most $aq$ in the limit, by the operator norm on its indicator. Jensen gives
$$
 \liminf H_\tau\ge 2pq+q^2(1-a/(\tau q))_+ .                      \tag{3}
$$
If $p\ge1/8$ the first term alone exceeds the proposed threshold. Otherwise $a^8\le p q^7$ by monotonicity up to $1/8$. Put $x=(p/q)^{1/8}$, so $a\le q x$. The right side of (3) is at least
$$
             \frac{2x^8+(1-x/\tau)_+}{(1+x^8)^2}.
$$
It increases strictly on $[\tau,1)$ and decreases strictly on $(0,\tau]$. On the latter interval the derivative multiplied by $(1+x^8)^3$ is $-16x^{15}+(15x^8-1)/\tau<0$, since $\tau^8\le1/16$. Thus equality throughout is necessary. This forces $x=\tau$, $a=q\tau$, $p=s=ay$, and $y=\tau^7<1$.

## 4. The endpoint requires a second period

The smaller side must be $S$ since $p<a$. Its complement carries vanishing $v$ in second norm since $v\le d$ there. Its square has limiting kernel integral $p^2$. Indeed $\int_S v\,d\nu\to\sqrt p$ by the lower bound and Cauchy, so $v=1_S/\sqrt p+o_{L^2}(1)$ and $\langle v,Cv\rangle\to p$. On the larger square the integral of $(1-c/\tau)_+$ vanishes and the mean is at most $a/q=\tau$ in the limit. Thus on the two squares $c$ approaches $1,\tau$ respectively, and on the cross rectangles zero, in second norm by boundedness. In particular
$$
 \operatorname{Tr}R^n=D_n^2 E c^2\to D^2(p^2+\tau^2 q^2)=1+y^2.
$$
In VE314 notation the mixed quartic words are nonnegative, $\|H\|^4\to y^2$, $\|L\|\to1$. Hence $\operatorname{Tr}L^4\to1$. For the one-cell deletion $A$, $L=A^{16}$, the nonleading absolute powers of order $64$ therefore have vanishing sum, and those of order $32$ have bounded sum. At order $48$ they have vanishing sum by Cauchy. Use the secant **before** bounding the shortened trace by a power of the earlier excess in [VP263 (4)](vac263.md), with first shortened fraction $3/4$ and the other two $1/2$, taking hard deletion by the finite-penalty limit as in [CV309 §2](collision309.md). The three successive upper bounds on pressure deficits in $n^4$ units are $0,2\log(D-y),6\log(D-y)$ in the limit. Here $\operatorname{Tr}A^{32}\le D_n-\|H\|^2$ and $\|A\|\to1$. Consequently
$$
 y\ge e^{-C_*/2}\ge(D-y)^{-3}=\tau^3>\tau^7 ,
$$
a contradiction. Equivalently the rank-two limit in Hilbert–Schmidt norm gives [ER313 (1)](rank313.md) with $r=2$, forcing $C_*=0$. The first contradiction uses only three secants. This proves the bounded-reading assertion, so the median argument of VG264 §3 gives (1).

## 5. Scalar variant

With **strict** limsup in (1) one may replace $c(x,y)$ by $E_g c(x,gy)$ before taking the positive part. Here $g$ is uniform over spatial translations, signed spatial permutations and flat center flips. Keep the full ordinary diagonal law and denominator. We give the argument since a symmetry average could otherwise collapse the two vectors in (2) onto one.

Before choosing the threshold in TC310 §2, smooth its VM263 §2 cell average by an additional independent displacement in each of the four coordinates, the difference of two uniforms on $\{0,\ldots,\ell-1\}$. These are deterministic averaging weights. They preserve the symmetries and strict margins for $\ell/n\to0$. VM263 (4) holds by Jensen and invariance of the projection under translations. VM263 (2) continues to hold for all stride-$\ell$ shifts on the torus by Jensen and the same bounded multiplier killing the origin. It now holds also for **every** shift. In one axis convolution with the first uniform fills each stride block with constant weight $w_i/\ell$, with $w_i$ the original tapered weights. Their total variation including the endpoints is $O(\ell/n)$ by the first of the two stride uniforms in VM263 §2. Thus the filled weights change in sum norm by $O(\ell/n)$ under a displacement of at most $\ell$, by telescoping unit shifts. The remaining convolution contracts this error. Use bounded readings and add the four residual shifts.

In TC310's threshold average include also the group average of disagreements of all cell pairs, translating the second member by $g$. Each image is just a translated cell, since the readings are symmetrized and a flat flip on a local box is a vertex gauge. The same deterministic threshold can therefore enforce the original conclusions and this extra averaged disagreement $o(1)$. The number of cells is fixed, and the average over $g$ costs no group-size factor. In VE314 this gives
$$
 E_g\|L g H g^{-1}\|_{\rm HS}^2=o(1).
$$
Indeed the mixed quartic trace on the ordinary $n^4$ torus requires an unmarked cell and a relatively translated marked one. Its mass in Perron units is the ordinary probability times the bounded $Z_n$.

Return to the two nonnegative norm eigenvectors of $L,H$. The last display gives $E_g\langle u,g v\rangle=o(1)$ by the positive limiting norms. Each group average has norm bounded below separately, by the projection argument of VE314 §4. Explicitly for $v$ all its translates have the same residual at $y$ for $R^b$. Their averaged rank-one projections $M$ have trace $1-o(1)$ in the spectral subspace $[y/2,1]$ of rank at most $2D_n/y$. Hence $\|E_g g v\|^2=E_g\langle v,g v\rangle\ge\operatorname{Tr} M^2\ge (1-o(1))^2y/(2D_n)$, and similarly for $u$. Normalize both averages. They satisfy (2) after the same change of density, now also for the averaged kernel by commutation. The diagonal law is invariant and the averaged kernel has norm $1/D_n$ by the invariant top vector. Sections 2–3 give the strict version. The endpoint proof used the full second moment and is not asserted for this average.

## 6. An alternative using twelve ordinary circles

Take $k\ge2$ independent ordinary period-$b$ circles. Keep two opposite rows $(x_i,z_i)$ of each. Given the rows use independent coins to join vertices $i,j$ with probabilities
$$
 U_{ij}=\frac{2W_{ij}}{1+W_{ij}^2},\qquad
 W_{ij}=\frac{K(x_i,z_j)K(x_j,z_i)}{K(x_i,z_i)K(x_j,z_j)},
 \qquad K=T^{b/2}.
$$
Reuse each row pair for all incident edges. Denote the connected probability by $G_k$ and mean edge density by $\alpha$. An alternative sufficient test for the conclusion of (1) is
$$
              \liminf_n\alpha\ge1/2,\qquad
              \liminf_n G_{12}\ge7/8 .                                \tag{4}
$$
This costs 12 independent circles and at most 144 half-period kernel entries per graph, apart from sampling and evaluating those entries. No exact diagonal angle evaluation or conditional replication is required.

By [the fixed-pin calculation (1)](sources313.md), $E(U_{ij}\mid x_i,x_j)=c(x_i,x_j)^2$. Indeed the conditional midpoint laws have densities $K(x,z)^2/T^b(x,x)$. Interchanging the two midpoints multiplies the joint density by $W_{ij}^2$ and preserves $U_{ij}$, so symmetrizing gives the integral of $W_{ij}$ against the original law. Thus $\alpha=\operatorname{Tr}R^n/D_n^2\le1/D_n$. In particular the first test in (4) bounds the heat. Under a violation use the cut of §2. Since $c^2\le c$, the probability of even one cross edge is $o(1)$ at each fixed $k$, by the union bound. Conditioning only on first rows does **not** make the edges independent. A connected graph with no cross edge needs all $k$ independent first rows on one side, so along that subsequence
$$
                       \limsup G_k\le p^k+q^k .                         \tag{5}
$$
For the underlying fixed-kernel argument compare Jan Hladký and Gopal Viswanathan, [§1.1 (3) and its following proof](https://arxiv.org/pdf/2305.03607#page=3), [journal version](https://doi.org/10.1002/rsa.70098). Their separating set has exactly zero cross weight. Here both the row spaces and cuts vary and the cutoff limit precedes any increase of $k$.

In (4) we have $D\le2$. Put $r=D-1-y\ge0$. The ordinary list has the top and another weight tending to $y$ by VE314 §2. Squaring the remaining sum bounds the sum of the remaining squares, so
$$
        \tfrac12(1+r+y)^2\le 1+r^2+y^2,\qquad
        (1+r)^{-7}\le y\le(1-\sqrt r)^2 .
$$
The last upper uses $r+y\le1$. Hence $r<3/4$. Indeed $(1-z)^2(1+z^2)^7$ decreases for $\sqrt3/2\le z\le1$, by the sign of $-8z^2+7z-1$. At the left end it is below $(3/22)^2(7/4)^7<1$. Consequently
$$
 p\ge y/D\ge 1/[1+(1+r)^8]>1/89,
 \qquad p^{12}+q^{12}\le (1/89)^{12}+(88/89)^{12}<7/8,
$$
contradicting (4) by (5).

Alternatively $\limsup_{k\to\infty}(\liminf_n G_k)^{1/k}=1$ suffices by itself. A positive lower limit at one $k$ bounds the heat since a connected graph requires at least $k-1$ edges, hence $G_k\le k\alpha/2$. Then a violation gives (5) on one subsequence for every fixed $k$ with the same $p,q$, and the root limsup is at most $q<1$. Taking $k$ to infinity first would fail. At each fixed cutoff the positive continuous kernel on the compact row space makes the coin probabilities uniformly positive, which suffices for connectivity tending to one by a union over vertex cuts. That lower bound can vanish with the cutoff.

## 7. Tests and limits

* On three equiprobable atoms take the reset transfer with retention $1/4$ at period $b$, so the half-period matrix has diagonal $2/3$ and off-diagonal $1/6$. Here $c=1/2$ off diagonal, $H_{1/2}=0$, $\alpha=1/2$, $D=3/2$, and the VE314 score is $(1/4)(5/4)^7>1$. Edges between equal initial rows are certain. Every coin has probability at least $32/257$ since $1/16\le W_{ij}\le16$. Any disconnection must isolate at least one of the at most three nonempty initial-row classes from all the others. For $k=12$ its probability is at most
$$
   3\sum_{j=1}^{11}\binom{12}j (1/3)^j(2/3)^{12-j}
                       (225/257)^{j(12-j)}<1/8 .
$$
This passes (4) even though a strict ordinary purity margin above half fails. Its physical energy is $(m/b)\log4\to0$. A fixed positive energy instead gives retention tending to zero, passing both tests as well. A massless grid of [TC310 §5](twocut310.md) has $D\le e^{1/32}$, hence $H_{1/\sqrt2}\le 1-E c^2\le 1-e^{-1/16}<32/289$. No edge follows.
* A reset bit with any strictly positive stationary masses, even tending arbitrarily fast to zero on one atom, has both thermal masses tending to half as retention tends to one. Its cross angle tends to zero by AH313 §3. Thus $H_\tau\to1/2$ and $\limsup G_{12}\le2^{-11}$. Redrawing the two initial pins independently for **each** edge would turn this into an independent graph with edge probability approaching $1/2$, connected with probability above $7/8$ by a union over vertex cuts. That substitution would accept the collapsing sign. With a fixed nonzero but arbitrarily tiny spectral overlap of such a sign, a long normalized wait can still isolate it. These controls make no Wilson realization claim.

[CR50 (1)](crit50.md) tests a projected angle on independent stationary rows at a logarithmic physical period under polynomial projected heat, for bounded local predictions. Here the probability law uses the ordinary thermal diagonal at a growing physical half-side, with raw units including rare events. AH313 and RA313 use the two signs of a nearly top eigenfunction. Here the second nonnegative vector may have a strictly lower eigenvalue. The deletion pressure prices its smallest possible thermal mass. Main and open PR queries for Wilson row graph connectivity vacuum, thermal overlap Cheeger, scalar pressure two cuts and stationary angular transfer Gibbs graph gave no matching proof. The [October recovery index](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/62429dd7f70578d7b838ff1293c3f452254e7c56/.claude/science/toe-ruleset-20261021-recovery/INDEX.tsv) returned by the first PR query concerns other Wilson uses.

**Decision.** Test (4) on the same ordinary long rectangles as the unselected match. Keep the marginalized halves and the common row pairs. The row cuts rule out an inference from connectivity with $k$ taken large at fixed cutoff. The interacting Wilson bounds (1) or (4), total interacting identification, unconditional simplicity and a physical edge remain open.
