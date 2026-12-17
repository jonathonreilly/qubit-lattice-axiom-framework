# CC46. A componentwise spectral bound for all bounded local marks

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, compactcritic46. Same-family working derivation and adversarial reading. No independent or formal verification. The proof uses the two-level transfer of [DT40 §2](diagonal40.md), [GA30.3](activation30.md) and the vacuum comparison of [CE43 §§1–2](cone43.md). The small-excess hypothesis $X\le1/2$ in [TC46 (2)](thcritic46.md) suffices by $B\le8\exp h_{n/2}(n)$, but only sublinear long log heat is used here. No continuum matching, vacuum uniqueness or mass bound is assumed for the spectral conclusion.

## 1. Uniform statement before reconstruction

Use the ordinary isotropic four-dimensional pure Wilson SU(2) law, probability Haar, half trace, positive coupling, infinite time at finite even spatial side $n$ first. Let the inverse spacing $m$ and $L=n/m$ both tend to infinity. Use stationary coordinates, $R=T/\lambda$ at the true Perron top, $H=-m\log R$ on positive spectrum, and the full physical heat. Assume
$$
                 B=Z_{n/2}=\operatorname{Tr}R^{n/2},\quad \log B=o(L) .       \tag{1}
$$
For every fixed $D<\infty$ take **all** complex gauge-invariant marks $|F|\le1$ with link endpoints in $[0,Dm]\times[-Dm,Dm]^3$. Put $g=V(F)$, the stationary prediction on the initial slice. Fix a spatial axis $i$ and write $U_i$ for a one-step unitary spatial translation with $V(U_iF)=U_i g$. Let $\nu_g$ be the joint spectral measure of $H$ and $p=m\operatorname{Arg}U_i$ at $g$, taking arguments in $(-\pi,\pi]$. Discard zero eigenvalues of $R$ throughout. For each fixed $A<\infty$ and $\delta>0$,
$$
 \sup_F \nu_g\{0\le E\le A,\ |p|\ge E+\delta\}\le e^{-c_{A,\delta} L} .            \tag{2}
$$
Here and below such an exponential estimate holds for all sufficiently large cutoffs with a positive constant depending on the fixed thresholds. In particular for arbitrary integers $h$ with $h/m\to u\in\mathbb R$ and $t>0$,
$$
 \limsup_{m\to\infty}\sup_F
    \|(1-U_i^h) R^{\lfloor mt\rfloor}g\|\le |u|/(e t).           \tag{3}
$$
This includes odd displacements. The estimates are absolute in the original mark bound. No conclusion is drawn for vectors divided by a vanishing projection norm.

## 2. Two different Gram matrices

Choose any sequence of these marks. Write $Q$ for ordinary Wilson probability on the $n^4$ torus, $\theta$ for reflection through time zero with link reversal, and $U_\pm$ for translations by $e_0\pm e_i$. For real $x,y>0$ let $a=\lfloor mx\rfloor$, $b=\lfloor my\rfloor$, and set
$$
 v_a=R^a U_i^a g,\qquad K_m(x,y)=Z_n Q[(\theta\overline{U_+^b F}) U_+^aF]
                  =Z_n Q[(\theta\bar F) U_-^b U_+^a F].
$$
For any list of mesh displacements in $(0,L/4]$ the matrix $K_m(x,y)$ dominates $\langle v_b,v_a\rangle$ as a quadratic form for large cutoffs. Indeed enclose any linear combination $C$ of the shifted marks in one time interval $[0,w]$ with $w<n/2$. For its transfer insertion $K_C$ normalized by $\lambda^w$,
$$
 \|K_C1\|^2\le \|K_C R^{n/2-w}\|_{\rm HS}^2
             =Z_n Q[(\theta\bar C)C] .
$$
The first term retains the column of the unit Perron vector. The last identity expands the squared norm by reflection. This is [CE43 (2)](cone43.md) at zero delay. It is not necessary that the weighted torus pairing tend to the stationary pairing. Charged traces can remain in the former even if all ordinary neutral excitations disappear from the trace.

There is a fixed $c=c(D)>0$ such that, at fixed real $y$, the values at the **mesh points** $x=a/m$ have a holomorphic interpolation in
$$
                        c<\Re x<L/2-c
$$
of modulus at most $B^2$. The same holds with the two variables exchanged. Use $e_0+e_i$ as the transfer direction for $x$. The shift $U_-^b$ is tangent to its levels. Thus both insertions still fit in slabs of width $w'=O((1+D)m)$ in two-level steps, independent of $b$. Pad through adjacent even levels when necessary. The two gaps have lengths $mx+O(w')$ and $n/2-mx+O(w')$. Choose $c$ large enough that their real parts exceed $2w'$ throughout the strip. Choose one lifted ordering and put the fixed tangential closing translation in the complementary gap. Integer displacements then give the correct torus expectations, with no parity change of the slab. The $e_0-e_i$ argument for $y$ has the same geometry.

For the bound, in the notation of CE43 §2 let $S$ be the positive two-level transfer, $W=\operatorname{Tr} S^{n/2}$. Dropping the closing unitary in the auxiliary axial reading and using period monotonicity gives $W\le\lambda^n Z_{n/2}^2$. For dyadic exponent $q$ largest with $qw'\le n/2$, allocate $n/(2q)-w'<w'$ of each following gap to its slab. GA30.3 bounds each padded insertion in Schatten $q$ by $W^{1/q}$. Each remaining real gap length $l$ gives Schatten $n/(2l)$ norm $W^{2l/n}$, with imaginary powers contractive and the original closing shift retained. The reciprocal exponents sum to one. Divide by $\lambda^n$, since $Z_n$ is already included in $K_m$. This gives the asserted uniform strip bound, also for arbitrarily large imaginary displacements. This uses the trace proof of CE43 (3) on the available strip, beyond its local derivative disc.

## 3. A two-variable interpolation with exponential accuracy

The following construction avoids assuming bounded heat, a continuum limit of $K_m$, or a common complex interpolation in both transfer directions. Fix
$$
 0<r<r'<r''<1/\sqrt2,\qquad a_0>0,\qquad
 k=\lfloor\lambda_0 L\rfloor,\qquad t=\lceil mk/a_0\rceil/m .
$$
The constant $\lambda_0>0$ will be sufficiently small and fixed. We will take $N=\lceil C k\rceil$ for any fixed $C\ge1$. There are constants $K,\rho>0$ independent of $C$ and a function $P_m(x,y)$, polynomial of separate degrees at most $N$ in the two logarithms $\log(x/t),\log(y/t)$, satisfying
$$
 \begin{split}
 |K_m(x,y)-P_m(x,y)|&\le e^{-\rho N+o(N)}
       &&(x,y\text{ mesh points in }[t e^{-K},t e^K]),\\
 |P_m(x,y)|&\le e^{o(N)}
       &&(|x-t|,|y-t|\le r't).
 \end{split}                                                        \tag{4}
$$
All errors are uniform over the marks. The two bounds are different in kind. A power of $L$ in the first error alone would fail for the order-$k$ differences below.

Choose $2\arcsin r''<\alpha<\pi/2$. In either log variable use the interval $[-K,K]$ and the ellipse with foci $\pm K$, semiaxes $K\cosh\rho,K\sinh\rho=\alpha$. For $K$ sufficiently large the principal logarithms of the disc $|x/t-1|\le r'$ lie inside the ellipse of parameter $\rho/2$, with room to spare. Indeed their real parts are bounded independently of $K$, their imaginary parts at most $\arcsin r'$ by tangency, and $K\sinh(\rho/2)\to\alpha/2$. Fix $K$ that large, also large enough for the real nodes needed below. On the larger closed ellipse
$$
 t e^{-K\cosh\rho}\cos\alpha\le\Re(t e^z)\le t e^{K\cosh\rho}.
$$
Take $\lambda_0$ small enough that the upper bound is below $L/4$ and the lower exceeds $c$ eventually. Thus for each real mesh coordinate, the slice in the other log variable extends holomorphically with bound $B^2$ on the larger ellipse. The same holds when the roles are interchanged. Since $\log B=o(L)$, $B^2=e^{o(N)}$.

We need interpolation nodes on the *actual* physical mesh even when $L\gg m$. In the normalized variable $z/K$ start with Chebyshev roots $\cos\theta_j$, $\theta_j=\pi(j+1/2)/(N+1)$, $0\le j\le N$. Replace each angle by $\epsilon+(1-2\epsilon/\pi)\theta_j$, $\epsilon=m^{-1/2}$. Round the corresponding $x=t e^z$ to a nearest mesh point inside the interval. In $z/K$ this costs $O_K((mt)^{-1})=O(1/(mN))$ for fixed parameters. Denote the new nodes in $[-1,1]$ by $u_j$.

Their interpolation norm in supremum norm is $e^{o(N)}$. To verify this, use the cosine difference factorization into two sines. Before rounding the mean-angle sine only increases and the half-difference sine shrinks to at least $1-2\epsilon/\pi$ times its previous value by concavity. The new separations are at least $c'\epsilon/N$ before rounding. Rounding loses at most a further relative $O(1/(m\epsilon))=o(1)$. Thus uniformly in $i$,
$$
 \prod_{j\ne i}|u_i-u_j|\ge e^{-o(N)}(N+1)2^{-N},
$$
using the derivative of the monic Chebyshev polynomial at its roots. Conversely
$$
 \sup_{i,\ |u|\le1,\ u\ {\rm real}}\prod_{j\ne i}|u-u_j|\le 2^{-N}e^{o(N)} .
$$
Indeed the empirical distribution with any one node omitted tends to the image of $d\theta/\pi$ on $[0,\pi]$ by cosine. Along any maximizing subsequence with $u$ convergent, truncate the logarithm of the distance from below, take the limit of the continuous integrals, then remove truncation. The limiting integral is $-\log 2$ even at an endpoint. This follows from $2|\cos\phi-\cos\theta|=|e^{i\phi}-e^{i\theta}|\,|e^{i\phi}-e^{-i\theta}|$ and the zero circular average of $\log|1-e^{i\theta}|$ (or the double-angle sine integral). Summing the Lagrange basis bounds proves the interpolation norm assertion. Simply rounding the unmodified Chebyshev nodes could create collisions.

Use the tensor interpolant from the grid of these nodes in both variables. The Chebyshev series of each available slice has degree-$l$ coefficients bounded by $2 B^2 e^{-\rho l}$, by circle integration after the map $z=K(w+w^{-1})/2$. Truncation and the interpolation norm therefore give error $e^{-\rho N+o(N)}$ on the real interval. Apply this first with the other coordinate an arbitrary mesh point and then at the interpolation nodes, paying one further interpolation norm. This proves the first part of (4). At each second-coordinate node the degree-$l$ coefficient of the first interpolant is bounded by $e^{o(N)-\rho l}$, since the uniform interpolation error also bounds the coefficient error up to factor two. Interpolate this coefficient in the second coordinate using the same norm estimate. Interchanging coordinates gives the other bound on each tensor coefficient. Together the bounds are
$$
                  |a_{lj}|\le e^{o(N)-\rho\max(l,j)} .
$$
Inside the smaller ellipse the degree-$l$ Chebyshev polynomial is bounded by $e^{\rho l/2}$. Since $(l+j)/2\le\max(l,j)$, summing the tensor series proves (4). This use of the maximum allows a radius arbitrarily close to $1/\sqrt2$.

## 4. Exponential exclusion on the original spectral measures

Fix $b_0>a_0/r$. Take any fixed $0<h_-\le h_+$ with $a_0h_+<r'-r$. For every mesh step $h\in[h_-,h_+]$, use the same signed binomial coefficients of order $k$ at the points $t+jh$, $0\le j\le k$, on both sides of the Gram inequality. These points fit inside the real comparison interval and below $L/4$. Their discs of radius $rt$ fit in the second domain of (4). The spectral theorem yields
$$
 \begin{split}
 \int e^{-2tE}|1-e^{(-E+ip)h}|^{2k}\,d\nu_g
 &\le \Delta_{h,x}^k\Delta_{h,y}^k K_m(t,t)\\
 &\le h^{2k} e^{o(N)} (k!)^2(rt)^{-2k}
                          +4^k e^{-\rho N+o(N)}.                   \tag{5}
 \end{split}
$$
For the second inequality integrate the order-$(k,k)$ derivative of the interpolant over the $2k$ increments, using Cauchy's estimate on those discs. The mesh error costs the square of the absolute coefficient sum. Thus
$$
       \nu_g\{E\le a_0,\ |1-e^{(-E+ip)h}|\ge b_0 h\}\le e^{-c_1 L}.   \tag{6}
$$
Indeed divide by $e^{-2ta_0}(b_0 h)^{2k}$. The first term is at most $e^{o(k)}(a_0/(r b_0))^{2k}$ by Stirling. In the second choose $C$ sufficiently large that $\rho C>2+\log4+2|\log(b_0h_-)|+1$. This absorbs the mesh error uniformly. All constants, including $C$, precede the limit, so $o(N)=o(k)$.

First exclude high principal frequencies uniformly. Choose $a_0>A$, any admissible $r,b_0$, and $h_-=\eta/2$, $h_+=\eta$ with $\eta$ sufficiently small that $(a_0+b_0)\eta<1/2$ and the radius condition holds. Average (6) over the consecutive mesh steps in this interval. For $|p|\ge 16\pi/\eta$ the mean of the phases $e^{iph}$ has modulus at most $\pi m/(M|p|)\le1/2$ eventually, where $M\ge m\eta/3$ is the number of steps. This is the geometric sum bound on $|p|\le\pi m$. Thus the mean squared distance from one is at least one. Since the squared distance is at most four, a fixed positive fraction of the steps have $|1-e^{iph}|\ge1/2$, hence satisfy the test in (6) for $E\le A$. Averaging costs a constant independent of $m$.

In the remaining compact region $E\le A$, $|p|\le16\pi/\eta$, each point with $|p|\ge E+\delta$ satisfies $\sqrt{E^2+p^2}>\sqrt2 E$. Choose $0<r<1/\sqrt2$, $a_0>E$ and $a_0/r<b_0<\sqrt{E^2+p^2}$. A neighborhood satisfies the same strict inequalities. On a smaller neighborhood choose a sufficiently small fixed interval $[h_-,h_+]$ as above, so $|1-e^{(-E+ip)h}|/h>b_0$ throughout, by uniform convergence at zero on compact sets. One mesh step in this interval suffices. Use a finite subcover and absorb the fixed constants to obtain (2).

For (3) discard $E>A$ at squared cost $4e^{-2\lfloor mt\rfloor A/m}$ and use $|1-e^{ihp/m}|\le |h|(E+\delta)/m$ on the remaining good band, with $h$ now the integer in (3). Let $A\to\infty$ and $\delta\downarrow0$ and use $\sup_{E\ge0}Ee^{-tE}=1/(et)$. This conclusion applies to every positive time without a minimum buffer depending on the size of the mark.

## 5. Reconstruction and scope

On any total span of these positive-buffer vectors with matched translation matrix elements the strongly commuting time generator $H$ and momenta $P_i$ obey $H\ge\max_i|P_i|$ in the joint spectral calculus. Indeed extract joint measures in all axes by (2) and multiply by the positive buffer factor, which makes the energy tails tight. Their limiting Fourier–Laplace transforms are the matched ones, by rounding translations on compact bands. These determine the measures by Fourier uniqueness and polynomial density in $e^{-E}$. Thus the forbidden spectral projection kills each generating vector and hence the entire completion. In particular $e^{-tH+b\cdot P}$ is a contraction for $\|b\|_1\le t$. This is a componentwise bound. It gives neither $H\ge|P|_2$ nor continuous rotations nor a lower edge at zero spatial momentum.

A useful form for small signals uses $0<d_m\le1$, $d_mL\to\infty$, $\log B=o(d_mL)$. Apply (2) with inverse spacing $m/d_m$ and side $d_m L$. The transfer, raw measure and heat stay fixed. Then
$$
 \sup_F\nu_g\{E\le A d_m,\ |p|\ge E+\delta d_m\}
                 \le e^{-c_{A,\delta}d_m L}.                       \tag{7}
$$
Here even the physical support may grow as $D/d_m$ in the original units. Thus division by a band weight $\ge e^{-o(d_m L)}$ still gives vanishing relative leakage there. For band-restricted reweighting by any waiting factors $e^{-2s_m E}$ the same follows if the reweighted band mass satisfies this lower bound. The estimate does not constrain an arbitrarily faint signal after normalization or a level with exactly zero momentum. In particular a stationary, spatially constant hidden bit with energy $L^{-2}$ passes this test.

**Compactness interface.** Suppose separately that for each integer support bound and positive dyadic buffer $t$ there exist finite $\varepsilon$-nets of uniformly bounded cardinality at each cutoff for the buffered unit marks. Use actual marks as centers (doubling the radius if needed). Take a sequence of radii decreasing to zero, pad the finite lists, and extract a subsequence on which all the labeled center Gram entries converge. A countable family of additional bounded local words and products can be included by the same diagonal argument. For any extra family having joint limiting Gram entries with these centers, its member at a fixed buffer is within $\varepsilon$ of a center in the limiting Gram space. Indeed take the minimum of the finitely many squared distances *before* the limit. There need not be one center index that eventually works at every cutoff. This proof works also after further subnets or a common ultralimit and does not assert convergence of arbitrary labels along the original subsequence. In particular alternating the signs of the constant mark defeats such convergence. Conversely each point in the closure of one list of centers over all radii for the same support and buffer is realized by a single sequence of marks. Choose a Cauchy sequence of centers approaching the point, and switch at successively later cutoffs where all pairings of that center with the first finitely many labels and itself are within the prescribed decreasing errors. This gives the asserted limiting vector by norm and density.

One can use a raw algebra continuous in translation without losing any of this buffered span. Add forward four-dimensional box averages of each center of all positive dyadic widths $\eta$ to the countable extraction, and use just those averaged generators, their signed permutations, dyadic translates, conjugates and products for the regular algebra. For dyadic $m$ the shifts are eventually exact. A physical displacement $u$ changes a generator by at most $C\|u\|_1/\eta$ in supremum norm by counting the boundary fraction. Thus this algebra has continuous translates after completion. By (3) and its time analogue (use $1-e^{-sE}\le sE$), each averaged center approximates its original at fixed buffer $t$ up to $4\eta/(et)$ in limiting norm. Uniformity over all shifts in the average follows by extracting converging subsequences of the bounded physical displacements. Hence the regular algebra generates the entire buffered span under this additional net assumption. No assertion of raw translation continuity for every unaveraged mark is needed. Local sequences with uniformly integrable squared moduli also enter the buffered span whenever the joint limits exist, by truncation in raw second norm and contraction of $V$ and $R$. These arguments add neither unbuffered contact vectors nor an identification of all physical observables.

**Sources and controls.** I read the active goal, part and research index on the working branch, including the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md), and the cited transfer proofs there. The respective GitHub blob identifiers for CE43, DT40 and GA30 started with 75eb6e25, da2b34f0 and b18b9ebe. The method uses the proof of the two-diagonal local estimate in CE43 with a different interpolation and mixed differentiation. A search of current default-branch code and open PRs for “momentum cone” and “spectrum condition” with “Wilson” returned no relevant match (the PR result concerned flavour). The background search in CE43 §5 is reused. No outside spectral or continuum assertion is a premise. The [finite diagnostic](compactcritic46.py) and [output](COMPACTCRITIC46.txt) test phase deletion, mesh collisions, the loss from two separate analytic continuations and a high-frequency alias. They cannot establish the analytic inequalities or the required long-heat bound. All these proofs and the transfer inputs await independent review.
