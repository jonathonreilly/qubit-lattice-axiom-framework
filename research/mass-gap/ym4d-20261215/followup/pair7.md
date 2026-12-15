# Two finite records on the same Wilson torus

OpenAI Codex lead with audit and color workers. This uses the [quantized switch](bin7.md) twice. It replaces oracle prediction scores by a Hellinger affinity of an actual **finite joint distribution**. Neither conditioning one circle on a second copy nor replacing a physical row by a thermal power is necessary. All probabilities below are normalized. No lower bound of the required scale on this affinity is known.

Take (B7.1) with $4j\le m$ and use the original link bins without tree gauge, one common partition for all links, no erasures. Let $J$ be the joint law of the two identically oriented slab records at times $0,m$ on **one** Wilson circle. For spatial translation $g$ translate only the second record and define
$$
 A(g)=\sum_{b,c}\sqrt{J(b,c)J(b,gc)},\quad
 D=M_{2m-4j}/M_{2m}-1,\quad
 E=2(1-e^{-2jG/m})+72n^3\,3^{-j}.
$$
Translate everything in the second slab including temporal links. The finite sum need not be economical to evaluate. For a rectangular partition function write $Z(t;n^3)$ with the coupling held fixed. If $q\ge2$, $q^3\mid n$, $n/q\ge3$ and $g=(n/q,n/q^2,n/q^3)$, then
$$
 A(g) \le 8\,\frac{Z(2m q^3;(n/q)^3)}{Z(2m;n^3)}
            + 6\sqrt{2D}+4\sqrt{E}.                              \tag{P7.1}
$$
In particular the errors tend to zero at each fixed positive aspect under bounded $G=\log(M_m/M_{2m})$, $j=\lceil6\log n\rceil$ and $\beta\ge2400$ eventually. Log convexity gives $D\le e^{4jG/m}-1$. The limit precedes growing $q$. The factor eight is paid **per use** of (P7.1).

## Exact comparison of the two collars with independent conditional samples

Take $T$ normalized by its top eigenvalue, with positive normalized ground vector $\psi$ on the finite lattice. This uses compactness, symmetry and the strictly positive Wilson kernel. Equivalently maximize the Rayleigh quotient, replace a maximizer by its absolute value and apply the kernel. Put $\pi=\psi^2 dx$ for spatial Haar $dx$ and
$$
 k_l(x,y)=T^l(x,y)/(\psi(x)\psi(y)).
$$
These are reversible Markov densities against $\pi$. On the circle the central slices $(x,z)$ have law $k_m(x,z)^2\pi(dx)\pi(dz)/M_{2m}$. The two complementary half arcs are independent given $(x,z)$ and have the same bridge law after reversing one. For one half arc the reference experiment grows two independent length-$j$ arms from $x,z$ by this Markov chain to $a,b$. Given these endpoints retain the actual bridges, drawing the intervening temporal links inside the arms with their Wilson conditional laws. Factorization of the transfer, or direct integration over all temporal links outside the arms, gives the actual density of the two arms against this reference as
$$
           R=\frac{k_{m-2j}(a,b)}{k_m(x,z)}.
$$
There is no need for a pointwise lower bound on the denominator. The mean of $R$ conditional on the centers is one. Its second moment **averaged over the physical centers** is
$$
 \frac{1}{M_{2m}}\int k_{m-2j}(a,b)^2
 k_j(x,a) k_j(z,b)\,d\pi(x)d\pi(z)d\pi(a)d\pi(b)=1+D,              \tag{P7.2}
$$
by stationarity at both ends. The $k_m^2$ cancels exactly. This is for one half. Squaring the averaged second moment for two halves sharing centers would be unjustified.

Use distance $H(P,Q)=\|\sqrt P-\sqrt Q\|_2$. The squared distance for a half at fixed centers is at most the conditional chi-squared divergence. For products of two conditionally independent halves squared distances add as an upper bound by multiplying affinities. Integrating gives distance at most $\sqrt{2D}$ for the actual experiment including centers versus the reference with four independent arms. In the latter, each collar depends only on its own center conditional on the pair. Replace each such kernel by the **actual single-collar law given its own center** $K_x$. The cost per collar is at most $\sqrt{2D}$ by marginalizing to that center and its collar, since preserving the law of the centers and a common other kernel leaves this distance unchanged. Binning contracts distance. Thus $J$ is within $3\sqrt{2D}$ of $J_*$ obtained by drawing the physical pair and using $K_x K_z$ independently. This accounts for the conditioning cost of using the two records already present on a single circle.

## What the bins preserve

Divide each spatial configuration by the finite action of all flat spatial signs, writing $[x]$ for the orbit. Denote the quotient marginal by $\nu$ and the square root of the density of the quotient pair against $\nu\otimes\nu$ by $h([x],[z])$. Every row is unit in $L^2(\nu)$ almost surely. The kernel is symmetric. The conditional distribution of $[z]$ given $x$ depends only on $[x]$ since multiplying every slice by a common flat sign preserves the law. The same holds for $K_x$ since the bins ignore signs. Passing from $z$ to $[z]$ contracts Hellinger distance. Consequently $F(x)=h([x],\cdot)$ meets (B7.1) and has expected squared increment at most (R2). Its integrated conditional variance given the record is at most $E$.

Use the **independent reference** $(\nu K)\otimes(\nu K)$ here, each factor including its latent orbit and observed record. Against this reference the latent correlated pair with the two conditional records has density $h^2$. Given just the records the density is $\mathbb E[h^2\mid b,c]$. Let $v$ be its nonnegative square root. Conditional expectation in the two separate factors gives commuting orthogonal projections. Hence
$$
 \|h-\mathbb E[h\mid b,c]\|_2^2\le 2E,\qquad
 \|h-v\|_2^2\le 4E.
$$
For the second inequality, condition on the records. The mean square distance to the root mean square is $2v(v-\mathbb E[h\mid b,c])$, at most twice the variance by nonnegativity. This comparison would in general fail with a signed amplitude.

Translation on the second factor preserves this reference by equivariance. Thus the affinity of $J_*$ with its translate is within $4\sqrt E$ of
$$
 \Phi_Q(g)=\int h([x],[z])h([x],[gz])\,d\nu([x])d\nu([z]).
$$
Indeed replacing either unit vector costs at most $2\sqrt E$. Replacing $J_*$ by $J$ costs at most $6\sqrt{2D}$ by the same unit-vector estimate. This part of the proof works for **every** translation.

## The eight closing signs

Let $u_x(z)$ be the nonnegative square root of the full opposite conditional density against the full marginal $\mu$. Exact signs (vertex coboundaries) are pure gauge, so the row is unchanged by them on either argument separately. Flat signs modulo exact signs on the spatial torus have eight classes, represented by the three independent seam flips. Indeed the three periods determine a flat sign up to a vertex primitive obtained by path integration. The conditional full marginal along an orbit is uniform by invariance. Hence
$$
 h([x],[z])^2=\tfrac18\sum_a u_x(az)^2
$$
with the eight representatives $a$. Bound the Euclidean norm by the sum in both factors of $\Phi_Q$. Change variables by the first sign and use translation invariance of the sign classes modulo coboundaries. This yields
$$
 \Phi_Q(g)\le\sum_a\int u_x(z)u_x(agz)\,d\mu(x)d\mu(z)
       =\sum_a\frac{\operatorname{Tr}(T^{2m}U_{ag})}{M_{2m}}.     \tag{P7.3}
$$
The trace identity follows from the two copies of the kernel $T^m$ and symmetry. It uses a **sum**, not an average. Without sign information the factor can matter. For instance on eight uniformly weighted labels transmitted perfectly, the quotient affinity is one while the identity contribution averaged over closing signs is only $1/8$.

It remains to bound each numerator after restoring the common top power. Use [the pinned notebook, Lemma 147](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L7283-L7300) with the following extension. A closing sign inserts plaquette signs on the temporal seam, multiplying the trace term only. They form a closed binary two-cochain since the sign system is flat. In fact **any** closed plaquette signs on that skew lattice suffice.

Use the triangular basis from that lemma with $t=2m$, namely
$$
 (t,n/q,n/q^2,n/q^3),\ (qt,0,n/q,n/q^2),\
 (q^2t,0,0,n/q),\ (q^3t,0,0,0).
$$
Cut in spatial direction 1. On the sliced cylinder denote the tangential two-cochain by $b_k$ and the mixed one-cochain by $a_k$, in binary additive notation. Then $\delta a_k=b_{k+1}+b_k$, with $b_N=\tau^*b_0$ for the closing translation $\tau$ and $N=n/q$. Changing tangential link signs by $\lambda_0=0,\ \lambda_{k+1}=\lambda_k+a_k$ up to layer $N-1$ makes every tangential cochain $b_0$ and leaves just the seam $c=\sum_{k=0}^{N-1}a_k$. Since $\delta c=\tau^*b_0+b_0$, the closing sign times translation preserves the signed spatial weight. The transfer remains positive semidefinite by the ordinary Wilson crossing kernel flanked by positive half weights, with gauge averaging. The closing unitary can therefore be dropped for an upper bound. This replaces the first period by a pure spatial one and the remaining cocycle by pullback of $b_0$.

Repeat for directions 2 and 3. Later translations have zero components on the previously separated axes and the surviving cochains are pulled back from the remaining coordinates, so these changes introduce no earlier legs. Only the time coordinate remains and its two-cochain vanishes. The final bound is precisely the ordinary rectangle $Z(q^3t;(n/q)^3)$. This proves (P7.1).

The [checks](pair7.py) include a conditional sampling control and a loss-of-information example. In particular dropping the bin error could manufacture a spurious signal by recording nothing. A sufficient scale and the remaining construction assumptions are given in [the finite growth argument](aligned7.md).
