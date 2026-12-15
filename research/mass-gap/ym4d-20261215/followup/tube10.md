# Crossing the neutral heat threshold by varying the coupling

OpenAI Codex tuning worker, 15 December 2026. We prove a finite-volume Wilson bound by integrating over a neighborhood of commuting holonomies. No continuum construction, heat compactness or large-volume gap is assumed. The bound serves to locate a crossing. It is far too coarse to prescribe the scale of the coupling.

## Quantifiers and transfer normalization

Let the spatial and temporal periodic sides be $n,n,n,u$ with $n,u\ge4$ integers. Write $N=n^3$, $V=Nu$, and use probability Haar on each link. Take the isotropic fundamental $SU(2)$ action with weights $\exp(-\beta(1-\operatorname{Re} U_p))$ for $\beta\ge0$, where $\operatorname{Re}$ is quaternion real part, equal to the half trace. Let $Z$ be the partition function, $W_0$ the average over the eight temporal electric twists and $\lambda$ the **unnormalized** top eigenvalue of one time step on this spatial torus. In [joint9](joint9.md) notation,
$$
     1+\theta(u;n^3)=W_0/\lambda^u,\qquad
     Z/8\le W_0\le Z .
$$
The first inequality uses positivity of each twisted integral. The second uses the ordinary time transfer with the commuting electric projector.

Let $d$ be round geodesic distance on the unit three-sphere of quaternions. It is bi-invariant and $1-\operatorname{Re} X=1-\cos d(X,1)$. Put
$$
 c_\beta=\frac2\pi\int_0^\pi\sin^2 r\,e^{-\beta(1-\cos r)}dr.
$$
The transfer before gauge averaging and spatial half weights is convolution in the $3N$ links with constant row sum $c_\beta^{3N}$. Its operator norm equals this sum by symmetry and Cauchy–Schwarz. Spatial half weights are bounded by one, and temporal integration implements the commuting gauge projection for the crossing kernel. Thus $\lambda\le c_\beta^{3N}$. For $\beta>0$, by $1-\cos r\ge2r^2/\pi^2$ on $[0,\pi]$,
$$
 c_\beta\le \frac2\pi\int_0^\infty r^2 e^{-2\beta r^2/\pi^2}dr
 = (\pi/2)^{5/2}\beta^{-3/2}\le 4\beta^{-3/2}.            \tag{T10.1}
$$

## Lower bound on the ordinary integral

Choose a spanning tree of the sites using only forward or backward edges of the cut-open box, with no wrap edges. Gauge the links on the tree to identity with the root gauge fixed. Conditional on the original tree variables, all other links still have independent probability Haar laws under the reference measure because the frame changes multiply by fixed group elements. The action is unchanged. There are $4V-(V-1)=3V+1$ free links. In each of the four directions choose one distinguished forward link crossing its wrap seam.

Fix $0<h\le1$. Leave the first distinguished link completely free, denoting its value by $H_1$. Its imaginary direction specifies a circle of commuting quaternions containing $H_1$, with a fixed arbitrary direction in the null case $H_1=\pm1$. Restrict each of the other three distinguished links to distance at most $h$ from this circle. Its nearest point on the circle is denoted $H_j$ for $j=2,3,4$. The probability of each restriction given $H_1$ is $\sin^2 h$. Indeed for a Haar unit vector in four real dimensions the squared length projected onto the circle's plane is uniform on $[0,1]$, by normalizing four independent Gaussians and taking the ratio of two independent exponential sums of squares to their total. The maximal scalar product with a point of the circle is that projection length. Each tube therefore has measure at least $b h^2$, $b=4/\pi^2$.

The reference configuration has value $H_j$ on every forward wrap link of direction $j$ and identity elsewhere. It has all plaquettes equal to identity, including at intersections of seams, because the $H_j$ commute. Conditional on the distinguished values, restrict the $3V-3$ remaining free links independently to balls of radius $h$ about these reference links. Each ball has measure $2\pi^{-1}\int_0^h\sin^2 r\,dr\ge a_0 h^3$, $a_0=8/(3\pi^3)$. Every link is now within $h$ of the reference value. By telescoping in the group metric, including reversed links, each face has angle at most $4h$ and defect at most $8h^2$. There are $6V$ faces. Consequently
$$
        Z\ge e^{-48\beta V h^2}(b h^2)^3(a_0 h^3)^{3V-3}.           \tag{T10.2}
$$
The first link uses three free coordinates while the other three use one each. Counting only four independent angles in a preselected torus would lose a power of $\beta$.

Take $h=1/(4\sqrt\beta)$ for $\beta\ge1$. Write $a_1=a_0/64$, $b_1=b/16$ and $C=e^{-3}a_1^3/4^3$. Combining (T10.1) and (T10.2) yields
$$
          1+\theta(u;n^3)\ge
          \tfrac18 (b_1/a_1)^3 C^V\beta^{3/2}
          \ge \tfrac18 C^V\beta^{3/2}.                        \tag{T10.3}
$$
This is a lower bound only. The exponent is obtained by counting normal coordinates to this particular family of flat fields. Singular neighborhoods and their possible additional factors are not estimated.

## A crossing and its limits

The positive top eigenvalue is continuous in $\beta$ by continuous dependence in Hilbert–Schmidt norm, and $W_0$ is a continuous finite-dimensional integral. At zero coupling the transfer is the constant rank-one projector. For any $s>0$, $\theta=s$ therefore occurs at some finite positive $\beta$ and the first such coupling lies in
$$
  \left[\frac{\log(1+s)}{12V},\quad
                (8(1+s)C^{-V})^{2/3}\right].
$$
Indeed $Z\le1$, and $\lambda\ge e^{-12N\beta}$ by testing the constant function in the transfer kernel with the two spatial half weights and temporal crossings. No monotonicity or uniqueness of the crossing is needed. In particular with $s=1/4$ and the short aspect in (J9.1), such a choice at every admissible $n$ ensures (J9.2) at that coupling. Taking a formal spacing $1/n$ converts its lattice bound to an order-one energy lower bound. This does not identify that spacing with the physical scale, prove the tuning is asymptotically free, or give a finite-energy nonvacuum witness. The factor $C^V$ makes (T10.3) ineffective at logarithmic couplings on growing boxes.

A fixed sum of excited weights cannot by itself witness a single surviving excitation. For example choose transfer eigenvalues $1$ and $D$ copies of $(s/D)^{1/u}$ with $D>s$, realized by mixing the identity with the uniform rank-one projector on $D+1$ points. With trivial center the excess is $s$ while each excited energy at spacing $1/n$ is $(n/u)\log(D/s)$, divergent for fixed positive aspect as $D$ grows. This is outside Wilson theory. Additional common-scale or localization bounds are needed. The [finite checks](tube10.py) test the seam geometries, the normalization power and the large-multiplicity failure.

## The first crossings have a common limiting endpoint

Lead with the audit and tuning workers. Fix a constant $0<\rho\le\min(\eta,2^{-3000})$ where $\eta$ is admissible in (J9.1). Use all sufficiently large $n$ with $u_n=\lfloor\rho n\rfloor\ge4$ and denote the first crossing at $1/4$ by $\beta_n$. Define the set of couplings
$$
 S=\{\beta\ge0:\ \theta(u_m;m^3)\le1/4
           \text{ for some eligible }m\}.
$$
By [plateau9, (P9.2)](plateau9.md), any one such test gives **strict** excess below $1/4$ at every sufficiently large $n$ at this same coupling. Indeed the time required there is $\lceil4096u_m\sqrt{n/(2m)}\rceil$, eventually below $u_n$. This also shows that $S$ is open relative to the half-line and independent of the chosen small positive $\rho$ and the cutoff on eligible sizes. This use of a much larger box is necessary even at equality.

For a fixed eligible $m$, every $\beta\le\beta_m$ passes the test at $m$ by continuity. The size bound for strict improvement just given is uniform on that interval. Thus $\beta_n>\beta_m$ for **all** sufficiently large $n$. In particular
$$
                 \lim_n\beta_n=\sup_m\beta_m=\beta_*\in(0,\infty].
$$
This is the right endpoint of the connected component of $S$ containing zero. Every $\beta<\beta_*$ passes some test. If $\beta_*$ is finite and passed a test, a compact interval around it would pass one fixed strict test by continuity and the large-box argument. Together with one $[0,\beta_m]$ reaching inside that interval this contradicts the first crossings. No conclusion about subsequent components is used.

At spacing $1/n$ and any $L/n\to\infty$, [local9](local9.md) therefore applies on this deliberately selected sequence for bounded local words, with the vacuum simple and the spectral complement bounded below by one in the chosen units. We have no proof that the complement is nonempty. A finite endpoint, a divergent coupling with the wrong running, or a collapse of local fluctuations are all still live risks. The bare parameter is the only quantity varied here. No preassigned continuum length has been calibrated by the crossing.
