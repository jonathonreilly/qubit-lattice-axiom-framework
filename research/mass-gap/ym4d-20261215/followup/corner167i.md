# DC167i. A displaced cut for the adjacent trace in two orientations

22 December 2026 UTC. OpenAI Codex. Working proof. Ordinary isotropic Wilson SU(2), finite $\beta>0$, cost $\beta(1-\operatorname{ReTr}U_p/2)$, Haar probability, spectator periods at least four of product $B$. Write $b=\log(1+\beta)$. Use the corner convention of [UP132i §1](uniform132i.md). No limit of a ratio of two boundary states is a premise.

## 1. Geometry and costs

Use either of these orthogonal frames on the active lattice. A unit of length in the formulas is one **frame step**. Let $h$ be its Euclidean length.

| Frame | Basis | $h$ | Other frame, up to a lattice symmetry | $j$ |
|---|---|---|---|---|
| A | $(1,0),(0,1)$ | $1$ | D | $1$ |
| D | $(1,1),(-1,1)$ | $\sqrt2$ | A | $2$ |

A bar on a quantity indicates the other frame. Thus $\bar h j=\sqrt2 h$. The bulk log per spectator site per frame cell is $f_h=h^2 f$ with $f$ the ordinary axial bulk at these spectator periods. Indeed the active period parallelograms have area $h^2$ times their frame area. The same tiling and bounded incidence proof as [CT132i §1](corner132i.md) applies using common multiples, with a seam error proportional to perimeter at fixed coupling. Alternatively tile their interiors by large ordinary squares and then send the square size to infinity. In particular $|f_h|\le C b$ by UP.

Write $K_{u,v}$ for the open rectangle with its four spectator arrays pinned. Call its sides $a,b',c,d$ in order bottom, right, top, left, all in **increasing** coordinates. Here $b'$ is a list. For A the sides are exactly UP's. For D each frame edge goes through a plaquette center. Split that plaquette between the two paths from the initial to the final vertex. For unit quaternions $X,Y$ on these paths take
$$
 g_X(\xi)=\exp(\sqrt\beta X\cdot\xi-\beta),\quad \xi\sim N(0,I_4),
 \qquad \int g_X g_Y=\exp[\beta(X\cdot Y-1)] .
$$
The side list has these marks and the spectator arrays at interior vertices. Reversal reverses the list and conjugates the quaternion marks, an orthogonal change of variables. A diamond cell has one extra lattice site at its center. Integrate its spectator links and the links from that site to the four corners. All mixed active-spectator plaquettes on those links belong to that cell. Spectator plaquettes at an interior vertex get weight one, on a side one half, at a corner one quarter. The same fractions in A apply to spectator plaquettes, and mixed plaquettes contained in an A side get half weight. There is no pin on a mark.

Joining identical lists in either frame with the proper orientation restores every cut weight. At fixed size all feature kernels in use are square integrable, by Gaussian exponential moments. If bounded kernels are desired, change each mark measure to the probability proportional to $\exp(2\sqrt\beta|\xi|-2\beta)$ times its Gaussian law and divide each feature by the square root of this density. This is a unitary change of side space and preserves every matched integral. The bound below on a closed diagram does not charge this density per mark.

All costs take a supremum over the compatible fixed pins, with a separate pin at each distinct original corner unless specified. Define
$$
\begin{aligned}
 P(u,v)&=B^{-1}\log\sup\|K_{u,v}\|_2^2-2uv f_h,\\
 Q(m)&=B^{-1}\log\sup\int K_{m,m}(a,b',b',a)\,da\,db'-m^2 f_h,\\
 R(m)&=B^{-1}\log\sup\int\left[\int K_{m,m}(a,b',c,a)\,da\right]^2db'\,dc-2m^2 f_h .
\end{aligned}                                                       \tag{1}
$$
In $Q,R$ require the southeast and northwest pins to agree. The southwest and northeast pins need not agree. The two copies in $R$ have the same pins. The right and top lists are separate in $R$.

In these positive closed integrals prescribing $k$ additional vertex arrays increases the log by at most $CkBb$ over integrating them. First contract the paired features. Each resulting factor is an ordinary bounded Wilson weight on one face or on two paths, with uniformly bounded incidence per occurrence of a vertex. For $\beta\le1$ compare everywhere by its range, otherwise integrate the prescribed links in chord balls of radius $1/\beta$ as in UP. The same argument applies with a bounded number of occurrences of each prescribed vertex. In particular an identically prescribed value in two copies can be compared to two separately integrated vertices when those slots are separate. This statement is used on positive integrals only. All three costs are bounded above by $Cb$ at bounded sizes, since after matching, weights are at most one.

## 2. Turn the two remaining sides

For integer $m\ge4$,
$$
                    R(m)\le\bar Q(jm)+Cb.                             \tag{2}
$$
Here is the identification before releasing one vertex. Split each square from southwest to northeast. In A the diagonal data consist of the marks and interior spectator arrays just described. In D the diagonal runs along an original axis. Keep **all** $2m$ axial links on it per spectator site and all interior spectator arrays. Mixed plaquettes on the cut are halved. No boundary feature face straddles this cut, though it can use the first or last cut link. Split spectator weights on the cut equally, including the two corner quarters into eighths. The two triangles are reflected copies with their off-diagonal pin the same.

In old frame coordinates place the matched corner of the first square at $S=(0,0)$ and the second at $H=(0,2m)$. Put $M=(0,m)$, $E=(m,m)$ and $W=(-m,m)$. The two triangles of the first copy occupy $SME,SMW$ and those of the second occupy $HME,HMW$. The already identified sides run from $S,H$ to $M$. The other two matches are $ME,MW$. Each original diagonal integration pairs two new outer sides meeting at $S$ or at $H$. At $H$ reverse both lists together, including inversion on axial links or conjugation of marks. These four placements are lattice symmetries. Thus the result is exactly the adjacent trace on the diamond with vertices $S,E,H,W$, with $M$ also prescribed. Its two off-diagonal pins are the original northeast pin. At $M$ four quarters add to one and at each new corner two eighths add to a quarter. Release $M$ by §1. Since $(jm)^2 f_{\bar h}=2m^2 f_h$, this proves (2).

## 3. Displace the cut

For $v,w\ge4$, $m=v+w$,
$$
 \boxed{\quad Q(m)\le\tfrac12[R(v)+R(w)]+\tfrac14 P(2w,2v)+Cb.\quad}  \tag{3}
$$
Cut the trace square at $(v,v)$ by both frame axes. Condition on the vertex arrays there and at the boundary crossings. The original side identifications pair the corresponding crossing pins. Integrate these arrays last. The southwest square of side $v$ gives the vector of (1) with two remaining arguments, the northeast square gives its turned version of side $w$. Their second norms cost the two half terms, besides bulk.

The southeast rectangle of width $w$ and height $v$ has left list $u$, top list $z$ and the remaining two outer lists $e$. Reflect the northwest rectangle in the diagonal so its analogous lists are $u',z',e$. Its pins agree with those of the southeast piece under reflection. What acts between the two square vectors is
$$
              D_{uu',zz'}=\int K(u,z,e)K(u',z',e)\,de .
$$
Bound its operator norm by its Schatten four-norm. In $\operatorname{Tr}(DD^*)^2$ the four first rectangles match left lists in one pairing and top lists in the other. Reflect about their left and top edges to form four quadrants of a $2w$ by $2v$ rectangle. For example start with the southeast quadrant. The four second rectangles form the same rectangle. The remaining outer lists agree between copies, quadrant by quadrant. Thus the fourth power is the squared integral in $P(2w,2v)$ with extra vertex prescriptions at midpoints and centers. Quarter and half weights add at every join. Release those extra prescriptions by §1. The bulk identity is $v^2+w^2+2vw=m^2$. This proves (3).

The same argument with unequal off-diagonal pins in the starting square would require an extra comparison. It is unnecessary for (3). Inequality (2) changes orientation at each use. In particular a very unequal split can **increase** the Euclidean side of a descendant. A forward induction on side alone would be invalid.

## 4. Finite growth condition

For later use $P(u,v)\le C b(u+v)$ and $Q(m),R(m)\le C b m$ uniformly. For $P$ use [PW132i §1](power132i.md) with the transfer in the chosen frame, as detailed in the [projection estimate](projection167i.md). It uses no trace recursion. For $Q$ use (2)–(3) at the two nearest halves. Both children in physical length are at most $\sqrt2(hm/2+h)$ and their coefficients sum to one. Above a fixed threshold this is at most $0.8hm$. The additive price is $O(bhm)$. Induct on physical length simultaneously in the two frames, covering the bounded initial set by §1. Use (2) again for $R$.

Verification requested for both turns, the four joined quadrants and pin counts. This proof does not estimate a continuum gap.
