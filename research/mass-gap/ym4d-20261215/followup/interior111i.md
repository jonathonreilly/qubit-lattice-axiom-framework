# IN111i. A relative interior comparison with the exterior retained

20 December 2026 UTC. OpenAI Codex, owner-assigned label GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [OA64 §2](outside64.md), the additive cutoff and plane differentiation in [AP106 §2](alternative106.md), [CT111i](crossing111i.md) and [VS111i §3](speed111i.md). See the [second test](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round111i.md). Independent verification open.

Use the **entire** isolated spatial row of CT111i, a three-dimensional periodic Wilson SU(2) probability $\mu$. Write $d$ for additive exterior difference, $P=dd^+$ on faces for the periodic orthogonal curl projection. All scalar maps on coloured variables act on each colour separately. Set
$$
 \lambda=\sqrt\beta,\quad 2\le L\le\beta^{1/1000},\quad
 r=\lceil\beta^{1/32}\rceil,\quad s\ge 1000r\ \text{even},\quad
 b_*=L^3+\log(2\beta),\quad \varepsilon=\beta^{-1/45}.
$$
Take $\beta$ sufficiently large. The small powers here allow deliberately crude chart bounds. In each row prescribe **one or two** cubes with at most $L$ vertices per side anywhere on the torus. All the following bounds hold for any prescribed constant $A>0$, with threshold depending on $A$.

There is an enlarged probability space $\pi$ carrying a standard normal $z$ on periodic faces in three colours, a row $x$ and a nonnegative weight $w\le 2$. Under $w\,d\pi$ the row has law $\mu$. Outside a set of $\pi$-probability at most $e^{-A b_*}$ we have
$$
 |w-1|\le C\varepsilon,\qquad
 \Pi_G X=A_G z,\qquad
 W_G(x)\le (|A_G z|+1)^2                                       \tag{1}
$$
for every connected graph in either cube. Here $X$ consists of the scaled principal logarithms of the links in the frames specified below. $\Pi_G,A_G,W_G$ are as in CT111i. For independent rows at a crossing $G$, each with that cube among its prescriptions, let $K_G,T_G$ be (1),(2) of CT111i. On pairs of good rows,
$$
   |K_G(x,y)-T_G(z,z')|\le C\varepsilon\,T_G(z,z')+e^{-A b_*}.
                                                                    \tag{2}
$$
Constants multiplying $\varepsilon$ can be absorbed by taking $\beta$ larger in the strict power margins below. These are local comparisons for chosen cubes. The choice can change from row to row. No simultaneous assertion over every position in space is used.

## 1. A plane estimate with growing moment order

Consider one sheet of crossing faces with the same first coordinate direction as time and at one time within the row. Bring the imaginary vectors $\lambda\operatorname{Im}U_p$ to a common origin by prescribed paths in the lower slice of length at most $C r$. Use a consistent orientation for each type. For real coefficients $a_e$ on these crossings put $m=\|a\|_2$. For every positive odd integer $k$,
$$
 \left\|\sum_e a_e\lambda\operatorname{Ad}_{G_e}\operatorname{Im}U_{p_e}
       \right\|_{L^{2k}}
 \le C k m+C k^2 r\|a\|_1/\lambda .                              \tag{3}
$$
Here $G_e$ is the lower prefix to the base of the face. The norm of the vector sum is gauge invariant. We track the $k$ dependence since any fixed moment in AP106 or [AR106](annulus106.md) would leave an error too big for (2).

Gauge the crossing links to identity. As in AP106 §2 the law of the two slices $D,E$ has density proportional to
$$
 K(D,E)R(D,E),\qquad
 K=\prod_e \exp[\beta(\operatorname{Re}(D_e E_e^{-1})-1)] ,
$$
with $R$ positive semidefinite. Indeed include the two spatial half weights in $R$, with the projected transfer to power $s-1$ between them. The unprojected convolution is positive by the tensor series. The gauge projection commutes with the symmetric transfer by simultaneous vertex gauge invariance. Integrating the remaining crossings yields that projected return. The product density is symmetric. The choice of time here is just a spatial direction of the isolated row.

In one Cartesian component the lower and upper prefix sums have the form $S=b(D)\cdot Z$, $T=b(E)\cdot Z$, $Z_e=\lambda\operatorname{Im}(D_e E_e^{-1})$, up to a common sign. The prefix coefficients have $|b_e|=|a_e|$. Write $X_*=\|S\|_{2k}=\|T\|_{2k}$. By OA64 (2), scaled face chords have $2k$-norm at most $C\sqrt{k}$. Telescoping prefix differences along paired paths, each differing link bounded by the unscaled crossing chord, gives
$$
 Y_*=\|S-T\|_{2k}\le C k r\|a\|_1/\lambda
$$
by Hölder at order $4k$.

Differentiate $K$ along the curves that left multiply each link of $D$ by $\exp(t b_e(D)/\lambda)$ and each of $E$ by $\exp(u b_e(E)/\lambda)$, with frozen coefficients. The integral against $R$ of the mixed derivative of order $(k,k)$ at zero is nonnegative. Indeed apply identical finite differences to the two arguments of the Gram kernel, multiply by $R$, integrate and take the limit. This uses compactness at each finite $k$. The first log derivatives are $-S,T$ with consistent signs. A log derivative of total order $j\ge2$ has magnitude at most $\lambda^{2-j}\sum |a_e|^j\le m^j$ by differentiating each quaternion product.

In the derivative divided by $K$ the singleton term is $-S^k T^k$ because $k$ is odd. If $b$ of the $2k$ labelled derivatives occur in nonsingleton blocks there are at most $\binom{2k}{b} b^b\le(2e k)^b$ such partitions. By Hölder the other terms therefore have total expected absolute value at most $\sum_{b=2}^{2k}(2e k m)^b X_*^{2k-b}$. Also $|E(S^{2k}-S^k T^k)|\le kY_* X_*^{2k-1}$ by factoring the difference of powers. Thus $X_*\le Ck(m+Y_*)$, since otherwise division by $X_*^{2k}$ leaves a geometric series and the last error summing to less than one. Combining three coordinates proves (3).

## 2. The conditional mean in an interior window

Enlarge the prescribed cubes to $L$ vertices per side first. Around one or both cubes use patches of side comparable to $r$ with a margin at least $r$ around the tested faces. For definiteness, use a cube of radius $4r$ around a vertex of each if their chosen vertices have sup distance above $10r$, and otherwise one of radius $16r$ around the first vertex. In the former case the two patches are disjoint with no common or adjacent vertices. Take as the central set $C$ the faces of the two tested cubes, enlarging them to one bounding cube of side at most $3L$ in vertices if they intersect. With one prescription simply take its faces. No restriction is made on untested faces.

On each patch fix a spanning tree consisting of a tree on its boundary surface and a forest attaching every interior vertex to that surface. Both have depth $O(r)$, for instance use shortest paths on the surface and straight interior columns to one face. Tree links become identity. The surface frames depend only on boundary data. Condition on the exterior links including all tangential boundary links. Every face using a link with an interior endpoint belongs to the patch. Conditional on the exterior, the remaining non-tree links inside have product Haar reference. This follows by changing the interior vertex variables along the forest, leaving boundary frames fixed. The exterior can be restored by undoing these changes. Only the interior vertex gauges were integrated. Tangential links outside the surface tree retain their actual boundary values.

Work with scaled principal logs $X$ after this change, with tree values zero, and $F=dX$ on patch faces. Let $P_f$ project onto all additive patch curls, $P_0$ onto curls with tangential boundary links zero, using one projection per patch. In the conditional **linear Gaussian** law of energy $|F|^2/2$ and Lebesgue on free interior readings the curl has covariance $P_0$ and mean
$$
                      m_0=(P_f-P_0) F .                           \tag{4}
$$
Indeed the affine curl image has this minimum norm point, independent of free values. Zero-boundary gradients are removed exactly by the interior forest. A curl-free field is a gradient by path interchanges, constant in potential on the connected boundary if tangential values vanish. This also proves injectivity of the free linear section. Curl spaces with zero boundary embed in the periodic image by extension by zero.

For a unit central face $e$, let $c=(P_f-P_0)e$. We have
$$
                  \|c\|_2\le C r^{-3/2},\qquad \|c\|_1\le C .     \tag{5}
$$
Use the additive cutoff of AP106 §2 inside the patch at a fixed small fraction of $r$. Specifically $e=d h+d^* l+q$ with $h,l$ supported away from the boundary and $|q|\le C r^{-3}$ on $O(r^3)$ cells. This follows by cutting off $d^*\Delta^{-1}e,d\Delta^{-1}e$ in the infinite cubic lattice, where $\Delta=dd^*+d^*d$. The first Green differences on that shell are $O(r^{-2})$ by the Fourier shell bound there, and the cutoff differences are $O(1/r)$. The $dh$ term belongs to the smaller image and $d^*l$ is orthogonal even to the larger. Projecting the residual proves (5).

Write $u=K_0 b_*$ with $K_0$ arbitrarily large. Except with probability $\le e^{-c u}$ every patch face has scaled chord at most $C\sqrt u$ by OA64 and the polynomial patch count. In this event every tree-gauge link has $|X_e|\le C r^2\sqrt u$. Each tree circuit has length $O(r)$ and a filling with at most $C r^2$ squares by commuting paths to a corner. On each face
$$
                |F_p-\lambda\operatorname{Im}U_p|\le C r^4 u/\lambda
$$
in this frame by the product remainder of CT111i. In $c^t F$ split by orientation and plane of first direction. Within each sheet, transporting to its own origin along $O(r)$ links changes the weighted imaginary sum in this frame by at most $C r^3u/\lambda$ times the sheet coefficient one-norm. Use the norm of that transported vector, which is independent of the choice of frame. Take $k$ odd between $u$ and $u+2$ in (3). Summing the sheet norms costs at most $C\sqrt r\,\|c\|_2$ in the first coefficient and $\|c\|_1$ in the second. By Markov at $2k$ with an absolute factor above the norm and a union bound, except with probability $e^{-c u}$,
$$
 \max_{p\in C}|(m_0)_p|
        \le C(u/r+u^2 r/\lambda+r^4 u/\lambda)\le C u/r .        \tag{6}
$$
The projection (4) uses the true logarithms to evaluate a quantity determined by the boundary alone. No Gaussian assertion about the exterior was used.

## 3. Relative density including the normalization

Declare an exterior good if (6) holds and its conditional true probability of the face-chord event of §2 is at least $1-e^{-c'u}$. The discarded probability is $\le e^{-c'u}$ by Markov, decreasing $c'$ as needed. Fix a good exterior. A realization in the face-chord event gives $|F|\le C r^{3/2}\sqrt u$ by the product bound. Hence the minimum in (4) has this norm bound too. In the linear conditional Gaussian the probability that $|F|$ exceeds a larger fixed multiple of $r^{3/2}\sqrt u$ is at most $e^{-c'u}$ by the standard normal squared norm exponential moment in $O(r^3)$ dimensions.

For any set of additive tree readings every link is a circulation with a filling of size $O(r^2)$. In particular $|X_e|\le C r^2 |F|$. Restrict to the chart
$$
                      \max_e |X_e|\le C_0 r^{7/2}\sqrt u .
$$
Choose $C_0$ large enough that this holds in both preceding typical sets. This is inside the principal chart. In both the true and the Gaussian conditional law the omitted mass is at most $e^{-c'u}$. On this chart the true log density differs from the Gaussian one, up to a constant independent of the free variables, by at most
$$
 C r^3\big[(r^{7/2}\sqrt u)^3/\lambda+(r^{7/2}\sqrt u)^2/\beta\big]
                  \le C\beta^{-1/16}.                            \tag{7}
$$
Indeed use the chord expansion squared for each face and the log Haar factor $2\log(\sin t/t)$, $t=|X_e|/\lambda$, per free triple. Including fixed face terms renormalizes the constant. Integrating over the chart and using **both** omitted mass bounds fixes the constant, giving density ratio $1+O(\beta^{-1/16})$ there.

Let $Y$ be the list of additive curls in $C$. For a periodic standard Gaussian the comparison list $Y_*=(Pz)|_C$ has covariance $\Sigma=P|_{C,C}$. Under the conditional linear Gaussian the covariance is $\Sigma_0=P_0|_{C,C}$, and the mean is $m=m_0|_C$. On the direct sum of the central cube curl spaces,
$$
 \Sigma\ge \Sigma_0\ge c L^{-2} I,\qquad
             \operatorname{tr}(\Sigma-\Sigma_0)\le C L^3/r^3 .    \tag{8}
$$
Indeed restrictions take values in these spaces. Extend any central curl by taking the open cube least-norm potential and setting the other edges zero. Its norm is at most $C L$ times the curl norm by VS111i §3. The extensions on vertex-disjoint cubes realize both prescriptions and vanish near patch boundaries. Their curls have norm at most $C L$ times the joint prescribed norm. This bounded right inverse gives the lower covariance bound by duality. The upper order follows from inclusion by zero extension. For the trace use (5) squared per central face, since a restricted periodic curl is in the patch image and $\langle e,P e\rangle\le\langle e,P_f e\rangle$ by the supremum over unit curls.

Compare the Gaussian densities on $|\Sigma^{-1/2}Y|\le C_2\sqrt u$ with inverses taken on the indicated image. The log ratio has magnitude at most
$$
 C\left[(1+u)L^5/r^3 + L^{5/2}u^{3/2}/r+ L^5 u^2/r^2\right]
                  =O(\varepsilon).                              \tag{9}
$$
Whitening makes the covariance deficit positive with trace $\le C L^5/r^3$ by (8). Use $-\log(1-x)\le2x$ for small $x$ and the inverse geometric series. The whitened mean norm is at most $C L^{5/2}u/r$ by (6),(8). The region omitted has probability at most $e^{-c'u}$ for both Gaussians by dimension $O(L^3)$ and the normal squared norm test. For clarity $r^{27/2}u^{3/2}/\lambda=O(\beta^{-0.073})$ in (7), and the middle term in (9) is $O(\beta^{-0.024})$ at the maximum side, with strict slack for logarithms.

Discard from the true law bad exteriors, chart failures and points outside the whitened ball. The total mass discarded is at most $e^{-c'u}$ by (7)–(9). The resulting $Y$ sublaw has a density $f$ relative to $Y_*$ bounded by $1+C\varepsilon$. Moreover
$$
                |f-1|\le C\varepsilon
        \quad\text{except on comparison mass at most }e^{-c''u}.
$$
For the lower bound integrate the unrestricted conditional Gaussian densities over good exteriors on the ball. This gives at least $1-C\varepsilon$ there. The lost Gaussian chart mass in this mixture has integral at most $e^{-c'u}$, hence relative density at most $e^{-c'u/2}$ except on that much comparison mass by Markov. Apply (7) to the retained part. This step prevents an integrated error of order $\varepsilon$ from being charged as a rare large error.

Construct $\pi$ by drawing $z$ standard and an independent flag for the discarded part, with its actual mass $\delta$. On that flag sample the discarded row conditionally on discard, with weight one. Otherwise set $Y=Y_*$, sample the retained row conditionally on that list, and put $w=f(Y_*)/(1-\delta)$. Use dummy values on null-density fibres. All spaces are finite-dimensional standard Borel, and additional independent variables can realize the conditional samples. This proves the weight assertion. On good rows $X$ and $d^+z$ have exactly the same curls in each central cube, so their difference there is a gradient. This yields the identity in (1). We can make all exceptional probabilities $\le e^{-A b_*}$ by choosing $K_0$ sufficiently large throughout.

## 4. Crossing a good pair

There are at most $n=3L^3$ edges. Put $D_0=C_0 r^{7/2}\sqrt u$. On the chart use the minimizing additive gauge of CT111i §3. Each potential has size at most $nD_0$ by tree paths and orthogonal projection. The total scaled chord error in Euclidean norm is at most $C n^{5/2} D_0^2/\lambda=o(1)$ by the quadratic word remainder. This proves the last part of (1).

Use the exact tree variables and independent Haar root of CT111i §4. Restrict each scaled tree increment to length at most $C_3\sqrt u$. Both the Gaussian and the true forest law lose at most $e^{-c C_3^2 u}$ up to a factor $C n$, by the radial quadratic bound. On this event the log density ratio of the tree increments is $O(n(1+u^2)/\beta)$ by the same radial formula, **before** multiplying chord weights. The error in the negative log chord weight is at most
$$
                    C n^4 D_0^3/\lambda=o(\varepsilon).
$$
Each chord word has length $O(n)$ with argument sizes at most $C D_0/\lambda$ after moving the common root through. Thus its scaled linear part has size $O(nD_0)$ and the scaled error is $O(n^2D_0^2/\lambda)$. Sum the squared-chord differences over $\le n$ chords. On the tails use weights bounded by one before the $\tau_G^{3/2}\le e^{Cn}$ normalization. Increasing $C_3$ absorbs that factor and gives the additive tail in (2). On the retained part integrate the multiplicative comparison using CT111i (8) and (1). This proves (2).

In particular for the weighted kernel $\widehat K_G=\sqrt{w(x)}K_G(x,y)\sqrt{w(y)}$ on the enlarged spaces, one can write
$$
 \widehat K_G=T_G+E_G+J_G,\qquad |E_G|\le C\varepsilon T_G,\qquad
                       \|J_G\|_{\rm HS}\le e^{-A b_*}.            \tag{10}
$$
Here the weight notation includes all auxiliary variables. On good pairs clip the difference to the indicated relative interval and assign the remainder to $J_G$. On bad pairs assign the whole difference to $J_G$. The uniform bound $C e^{Cn}$ and the exceptional probabilities with a larger prescribed constant give (10). Multiplying by square roots is the isometric embedding of each row space, so open products with the corresponding weighted end vectors and cyclic traces integrate the actual Wilson law. In particular this estimate changes neither the spatial action nor the boundary distribution.
