# DS247. Positive disorder for the decoded signs with the two records fixed

28 December 2026 UTC. Use [CP247 §§1, 4 and (8)](attack247.md) on its stationary four-dimensional Wilson SU(2) model, with $8\mid s$, $s\ge64k$ and the threshold $1/2$ of the unpinned version. Probability Haar and action $\beta h_p=\beta(1-\operatorname{Tr}U_p/2)$ once per face, time infinite at fixed spatial cutoff. Use [ST227 (2)](tilt227.md). The short records $A_0,A_m$ contain **all** adjoint links on the two length-$16k$ bands. For any nontrivial spatial flat character $\chi$ put $p_\chi=\Pr(\chi(K)=1\mid A_0,A_m)$ for the intervening adjoint comparison (6) there.

Take $R$ the largest even integer below $a\beta^{1/10}$ for a sufficiently small absolute constant $a>0$, $\beta$ sufficiently large, $s\ge10R$, $m>2d$ and $m-16k\ge R$. Then for absolute $c,C>0$,
$$
 N=s\lfloor(m-16k)/R\rfloor,\qquad
 \delta=(1+e^{C\beta s^2/R})^{-1},\qquad
 \eta_*=Cs^3(m+d)e^{-ck},
$$
$$
 \boxed{\qquad E[p_\chi(1-p_\chi)]\ \ge\
 (1-\eta_*)_+\frac{1-(1-2\delta)^{2N}}4 .\qquad}                 \tag{1}
$$
In particular take $\beta\asymp\log m$, $s/m\to\infty$, polynomially bounded $s$, $k=\lceil C'\log(sm)\rceil$ with $C'$ sufficiently large. This uses thicker short records than the fixed-width option of CP247. The area exponential remains far too costly for a uniform lower. The point is that **no decoding error is subtracted from the small lower**. An unconditional error even of order $e^{-c\beta k}$ could swamp it.

## 1. Many independent choices within one orbit

Choose a direction $x$ with $\chi(e_x)=-1$ and denote the other spatial directions by $y,z$. In the gap between the short bands, take consecutive length-$R$ intervals with disjoint interiors starting at the end of the first band. Use a slot for each such interval $[u,u+R]$ and each seam of positive $x$-links with one fixed tail coordinate $x$. For a slot multiply these links on the left at time $u+j$ by
$$
 \exp(\sigma\pi j A_{y,z,j}/R),\qquad 0\le j\le R,
$$
with one sign $\sigma$ and unit imaginary quaternion axes at the tails. Apply the same central minus sign at all later times on this seam, through the end of the finite segment being integrated, and do nothing earlier. All axes depend only on transverse and time links, which are never changed. Section 2 constructs them. At a spatial or temporal face with an $x$ direction the two $x$ links are on the same seam. Completed intervals give canceling central signs. Thus any face cost depends on at most one active slot and the other faces are unchanged.

At one designated link of the slot at $j=1$ the positive rotation has a free cycle of length $2R$. Start indexing at its lexicographically first quaternion. Use $\sigma=+1$ on even indices and $-1$ on odd. The slot operation is a Haar-preserving involution, since on each part it is a translation of the changed links with inverses on the paired parts, conditional on untouched links. Another slot can affect that index only by adding $R$, which is even. The operations commute. They act freely by considering the earliest selected interval on any changed seam. All choices can be made Borel.

Use the full stationary segment from the first short band's start to the second short band's end. Its two Perron factors, its end half weights and divisor $\lambda^{m+16k}$ are invariant under every operation since the end changes only by a spatial flat sign. Given the orbit the prior Haar weights are equal by invariance. Hence the Wilson conditional weights are products of $N$ binary probabilities by the face observation above. This is conditional independence, without any independent outer samples. Both short adjoint records are fixed on an orbit.

## 2. Control the axes even with sparse defects

On the $y,z$ torus of the tails at $u$, partition both axes into intervals of integer lengths from $R$ to $2R$. Put arbitrary fixed unit axes at the grid vertices. Along each grid edge transport in the frame of that path and interpolate the endpoint axes on a shortest great circle in the unit two-sphere, resolving ties deterministically. Consecutive discrepancies after parallel transport are at most $\pi/R$. In each rectangle use the frame obtained by paths first along one axis and then the other, based at one corner. If each plaquette there has chord from identity at most $R^{-2}$ then every framed edge differs from identity by at most $2/R$ by sorting one edge through a strip. Conjugation changes unit vectors by at most twice the chord. Thus the boundary vectors in this frame have successive differences at most $C/R$ and their shortest-arc interpolation has length at most $C$.

Extend that curve to the rectangle with increments $C'/R$. A curve of length $\le C$ on the sphere leaves some point at distance at least an absolute $\rho>0$ from it, by covering the curve with $1+C/\rho$ balls of radius $2\rho$ and using the area bound. Use the first point of a fixed countable dense set at distance at least half this amount. Cone from the antipode of that point at the rectangle center by normalized linear interpolation along rays. All intermediate lengths before normalization are bounded below by a positive constant depending only on $\rho$. After rescaling the rectangle to the unit square the radial parameter is the maximum norm times two, and the projected boundary point varies at most a constant times inverse radius. Its coefficient is proportional to radius, giving a bounded Lipschitz constant also across the center. This gives the required increments on return to the original frame. Fill failing rectangles arbitrarily, preserving the assigned boundary values. Finally transport the initial axes exactly along the time lines through this interval.

For an affected face the new chord is at most the original chord plus $C/R$ unless some transverse or transverse-time face at that same seam coordinate, within distance $CR$ and in that time interval, has chord greater than $R^{-2}$. Indeed moving across one transverse edge after time transport adds at most $R$ plaquette errors by a time strip. On a time face the axes agree after transport and the angle increment costs $\pi/R$. On either face transport the inserted rotations to the same tail. Their discrepancy bounds the change of chord by the triangle inequality and bi-invariance. This works for either sign and every subset of slots.

## 3. A simultaneous cost and a variance lower

Call the long field strongly good when every connected face set $T$ of size $\ge k$ obeys $H_T=\sum_{p\in T}h_p\le\alpha |T|$, with $\alpha=R^{-10}$. Failure costs at most $\eta_*$ by the single-band argument of CP247 (8), since $\beta\alpha\ge a^{-10}$ can absorb both the fixed moment constant and the exponential walk count. Work on an orbit hitting this event and start at a strongly good representative.

For each exceptional face in $T$ add a path of at most $CR$ faces to one witness from §2, using adjacency in a common three-cube. Such paths exist in the band by moving one coordinate at a time, changing orientation within bounded distance. The enlarged connected set has size at most $CR|T|$. A distinct witness costs at least $1/(2R^4)$ there, and can serve at most $CR^3$ affected faces, since their seam coordinate is fixed and the other three coordinates lie within $CR$. Thus the exceptional count is at most $C R^8\alpha |T|$. On other faces $h'_p\le2h_p+C/R^2$ by §2. Using $h'_p\le2$ everywhere gives
$$
                  H'_T\le C |T|/R^2 .
$$
For sufficiently large $\beta$ the **entire orbit** is good for CP247. Also all potentially changed faces of one slot are in a connected set of size $O(Rs^2)$ and at least $k$. One may take the faces in the single $x$-thick layer between that seam's endpoints, over all $y,z$ and that time interval. Thus any toggle has absolute action change at most $C\beta s^2/R$. This proves that every conditional bit probability lies in $[\delta,1-\delta]$.

On this orbit each toggle leaves the first band alone and multiplies the last band by the corresponding flat sign. CP247 (6) therefore reverses $\chi(K)$, which depends only on the long adjoints. Conditional on the orbit its mean has modulus at most $(1-2\delta)^N$ by the independent bit law. Condition first on the finer orbit and then on the two records. The variance of a sign of positive probability $p$ is $4p(1-p)$, meaning $p$ is its probability of taking value $+1$. The union of the good orbits has probability at least $1-\eta_*$. This proves (1).

**Decision.** Unlike the endpoint comparison of [VT44](vortex44.md), this lower concerns the two conditional intervening adjoint draws. VT44 has a better area exponent for its own observable. The single-seam cost in (1) still overwhelms the multiplicity at logarithmic running. On the independent-increment comparison of CP247 the analogous variance tends to zero at $g=1/m$ and is positive in the limit for fixed $g>0$. Both courses remain compatible with this lower. Seek simultaneous changes in both normal directions that preserve the decoding on a common orbit, or a direct neutral estimate. No uniform charged or neutral loss, GA30 upper, simple unselected vacuum or interacting match follows. [Finite controls](seam247.py) check the involutions and variance price. Same-family working proof only.
