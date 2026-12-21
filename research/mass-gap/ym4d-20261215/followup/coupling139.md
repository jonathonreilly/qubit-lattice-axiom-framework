# LC139. Coupling the continuous and finite Wilson paths link by link

21 December 2026 UTC. Same-family working consequence of [FA139 §§1–4](finite139.md), on its actual finite crossing, period $M$, spatial volume $V$, truncation degree $d$, coupling $\beta$ and error $\eta$. Pure four-dimensional isotropic SU(2) Wilson theory with probability Haar, both spatial halves, all temporal links and the eight spatial flat signs averaged on each step. Independent verification open. No gap hypothesis.

## 1. Statement

Use the positive cubature of FA139 with degree raised from $10d$ to $10d+q$, keeping antipodal and inversion symmetry. The alphabet has $O((1+d+q)^3)$ symbols per link. Take $r\ge2$, $l\ge3$ integers and $q=l(r-1)$. Couple the true projected Wilson path and the finite selected path, including all links and projector labels. Lift the latter by the uniform admissible signs of [LS139 §5](localsigns139.md). Outside an event of probability $O(M\eta)$ the labels agree. For any link $e$, writing $\Delta_e$ for the spherical angle between coupled quaternions,
$$
 \begin{split}
 \Pr(\max_e\Delta_e>4\pi/r\text{ or some labels differ})
      &\le C M\eta+C VM\sqrt l\,4^{-l},\\
 E\Delta_e^2 &\le C M\eta+C/r^2\qquad(l=3).
 \end{split}                                                     \tag{1}
$$
With $l=3$, $r=1+d$, this costs no change in alphabet order. With $l=\lceil5\log(m\beta)\rceil$ and $r\to\infty$ arbitrarily slowly the maximum angle tends to zero in probability. This latter choice still allows $q=O(d)$ when $\beta/\log m\to\infty$. For the original two-seam convention move the labels to the prescribed cuts by the same flat changes in both paths whenever the labels agree. These changes preserve the angles.

## 2. One coordinate at a time

The continuous projected polynomial path law dominates the original path law up to a factor $1-O(M\eta)$ by FA139 (2),(5), including the seam labels. Couple them identically except on $O(M\eta)$ probability by taking the common submeasure. On the discrete end the selected lifted path law is the original polynomial cubature law conditioned on all selections succeeding. This uses the unchanged fibre multiplicities in FA139 §4 and its loss estimate $O(M\eta)$. Couple these laws the same way.

In between, switch one link measure at a time from probability Haar to the cubature. At any step the joint marginal of the other links and the labels is identical before and after, by exact integration in the chosen coordinate. Conditional on them the normalized density $f(x)$ against either reference has degree at most $10d$. Indeed every spatial link enters four spatial faces with two halves each and two time faces. Temporal links enter six faces. All the polynomials are positive.

Let $K(x,y)$ be a nonnegative polynomial of degree $q$ in $x\cdot y$ with Haar integral one in $y$ for every $x$. For nodes $x_j$ of weights $w_j$, the auxiliary variable $y$ has the same probability density against Haar on both sides,
$$
         \int f(x)K(x,y)\,dx=\sum_j w_j f(x_j)K(x_j,y).
$$
Use the same $y$, then draw each version of the link from its respective conditional law given $y$. Equivalently given the old link $x$, draw $y$ with density $K(x,y)$ and then the new link with masses proportional to $w_j f(x_j)K(x_j,y)$. Null fibers are immaterial. Keep all other coordinates fixed. Iterate these kernels. Each coordinate changes just once, so its final displacement on this middle coupling is bounded by the sum of two distances to that step's $y$. Each of those distances has the radial law of $K$ independently of the form of $f$. There is no independence claim between distances. This construction requires no lower bound on a conditional symbol mass.

## 3. Radial estimates

For $x\cdot y=\cos\theta$, use the Haar-normalized kernel proportional to
$$
       \left(\frac{\sin(r\theta/2)}{r\sin(\theta/2)}\right)^{2l}.
$$
The square is the squared modulus of $r^{-1}\sum_{j=0}^{r-1}e^{ij\theta}$, a polynomial in $\cos\theta$ of degree $r-1$. The power has degree $q$. Before normalization it is at most $\min(1,(\pi/(r\theta))^{2l})$. Its integral against the Haar radial law $2\sin^2\theta\,d\theta/\pi$ is at least $c r^{-3}l^{-3/2}$ by restricting to $0\le\theta\le1/(r\sqrt l)$, where the unsquared ratio is at least $1-1/(24l)$. Integrating the upper against $C\theta^2d\theta$ above $2\pi/r$ gives normalized tail at most $C\sqrt l\,4^{-l}$. For $l=3$ integrating against $C\theta^4 d\theta$ on the whole interval similarly gives second moment at most $C/r^2$. The triangle inequality, union over $4VM$ links and the two end couplings prove (1).

A direct consequence at the original alphabet order is that even the **scaled** actual plaquette costs agree in first mean uniformly in the chosen face, using the same twist signs on success. On the common success event the two plaquette holonomies have chord difference bounded by the sum $s$ of the four link angles. Thus $|h-h'|\le\sqrt{2h}\,s+s^2/2$ with the true cost $h$. Use $E\beta h\le C$ by LS139 (2), Cauchy and the middle coupling. Outside success use $|h-h'|\le2$. This gives
$$
     E|\beta h-\beta h'|\le C(\sqrt\beta/d+\beta/d^2+\beta M\eta)=o(1)
$$
by FA139 and the logarithmic lower on $\beta$. No maximum bound on scaled costs or TV estimate between the atomic and continuous laws follows. For instance the event that a link lies in the finite alphabet separates the two laws exactly. The coupling does not bound the signed scores for arbitrary discontinuous readings. FA139 uses its own spectral comparison for those scores.

[Exact controls](coupling139.py) check the polynomial, a conditional coupling on a finite moment example and failure at deficient degree. The construction uses the positive cubature and polynomial truncation of FA139 and the elementary finite geometric sum. No numerical assumption or claim about the cost of obtaining independent draws enters.

## 4. A discontinuous test in the true law

Here is a separate estimate for the **original** paths, using no angular approximation to a sign. At the first finite AP138 crossing set $E_*$ and $E_R$ as in [GM119 §1](matching119.md). Use its gate implication (3) on the ordinary calibration law. By the positive lower on gate probability in [MP112 §2](match112.md) this gives $\liminf\beta/\log m\ge4/E_*$ (otherwise take a violating subsequence). This is the only calibration input. Let $N$ count negative effective plaquettes in a bounded physical window and let $D$ denote two **distinct** such plaquettes there with base vertices at maximum distance at most $m^\alpha$, $0\le\alpha<1$. For every fixed nonnegative integer $p$, for some $c=c(p,\alpha)>0$,
$$
                   E[N^p 1_D]=O(m^{-c}).                           \tag{2}
$$
This holds on ordinary tori, the projected circles and the reflected phases of VS139 at those couplings. On tori take all lengths at least a fixed positive multiple of $m$ and use periodic distance. On the phases the same bound holds in operator norm for $T_{N^p 1_D}$ if the window is interior to a slab by at least $R+3$ lattice layers for a sufficiently large fixed $R=R(p,\alpha)$. This includes arbitrary normalized source and sink states. There is no lower bound on their mutual amplitude.

Indeed expand $N^p$ and sum over a distinguished close pair. Group the distinct selected faces into connected components by joining bases at distance at most $2R+6$. A singleton costs at least $E_R$ on its radius $R$ box. A larger component costs at least
$$
        J=2+15(1-\cos(\pi/10))>1+\pi^2/8\ge E_*
$$
on two selected faces and at most fifteen more. Of the four three-cubes containing one of those two faces at least three avoid the other. Their five-face lists are disjoint. Use the cube identity, geodesic triangle and convexity as in GM119 §1 on each list, paying the two central costs separately. In the projected law remove flat twists locally on each elementary cube or free box by flat row changes. Different components have disjoint witnesses.

For $h\le p+2$ components there are $O_{R,p}(m^{4h})$ placements. With only singleton components save a factor $m^{-4(1-\alpha)}$ from the distinguished pair. Each tuple costs at most
$$
    8\beta^{C(R,p)}\exp[-(\beta-1)(hE_R+k(J-E_R))]
$$
in probability by [LS139 (2)](localsigns139.md), where $k$ counts nonsingletons. For the slab use [VS139 (1)–(3)](slabs139.md) with the displayed total threshold instead of witness cardinality. Expand over all tuples in **each** copy before the roots. Thresholds add on disjoint copies, so the same sum bounds the norm without the eight. Since $E_R\uparrow E_*$, first choose $R$ so the exponent saving from either $k\ge1$ or the placement factor strictly exceeds $4(p+2)(1-E_R/E_*)$. The logarithmic lower on the coupling then gives (2), absorbing the polynomial by an arbitrarily small loss in exponential rate. This allows any fixed sublinear power of the cutoff scale. It leaves pairs at macroscopic separation and any slow motion in the smooth variables unconstrained.
