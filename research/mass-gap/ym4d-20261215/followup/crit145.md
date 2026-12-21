# AX145. Axial reflection positivity allows large rectangles at bounded relative heat

21 December 2026 UTC. Same-lineage adversarial comparison. This is a finite-state lattice counterexample to an implication from axial positivity, bounded separated moments and relative heat. It does not have the Wilson action. It gives no counterexample on the November construction.

## 1. A local model with a specified count

On the periodic four-cube of side $s=mL$, take integer $m\ge2$ and integer $L$ divisible by four. Take the mesh limit before increasing $L$. Use counting measure. For each coordinate $d$ put a sign of species $d$ at every site and one color in $\{1,\dots,m\}$ on every unoriented $d$-edge. Impose nearest transverse copy constraints on all signs and colors of species $d$. Thus each is constant in all coordinates except $d$. Color 1 is always allowed. Each of colors $2,\dots,m$ requires equal endpoint signs of that species. Every local constraint has weight zero or one. The rules are invariant under signed coordinate permutations, including permutation of the species.

There is a bijection between satisfying configurations and four independent colored cyclic chains, one per coordinate. In particular the $s^3$ transverse copies of each edge only impose the *same* indicator and allow just **one** choice of its color for the entire section. On summing the colors the weight per bond of a single chain is
$$
 M=\begin{pmatrix}m&1\\1&m\end{pmatrix},\qquad
 d_s=\operatorname{Tr}M^s=(m+1)^s+(m-1)^s .
$$
The whole cube has weight $d_s^4$. In any axial transfer the three transverse colored chains label $d_s^3$ static states. The moving sign contributes $M$ after summing its crossing colors. Thus on allowed rows the transfer is $I_{d_s^3}\otimes M$. In particular the spin algebra has site and bond reflection positivity in each axial direction. For site planes condition on the two fixed slices. For bond planes the crossing kernel is positive semidefinite at both cuts, so the reflected square is a sum of absolute squares after factoring both kernels. Crossing colors at a bond plane are summed and are excluded from the open half. The same reasoning allows internal edge colors in each half.

After division by the top eigenvalue $m+1$, with $r=(m-1)/(m+1)$, one gets
$$
 Z(v)=d_s^3(1+r^v),\qquad Z(B)/Z(s)\le 2\quad(1\le B\le s).       \tag{1}
$$
The static states must be retained in the denominator. The undivided trace at $s$ recovers $d_s^4$.

Write the uncolored signs as $b_d(u_d)$. With physical coordinates understood on the mesh, put
$$
 \phi(u)=\epsilon_L\prod_{d=0}^3 b_d(u_d),\qquad
 \epsilon_L=1/\log L .
$$
The periodic sign pair at distance $l$ steps has expectation
$q_s(l)=(r^l+r^{s-l})/(1+r^s)$, by diagonalizing $M$ in the constant and sign basis. All finite sign moments have fixed-period mesh limits since the transition matrix $M/(m+1)$ over a physical distance $z$ has eigenvalues tending to $1,e^{-2z}$, also at $z=0$. Each moment containing any positive number of $\phi$ insertions vanishes uniformly in the subsequent period limit. One may add $\phi$ to an independent real scalar $V$ with axial positive transfer and bounded separated moments of every fixed sublist in the ordered limits. Then all limiting separated moments of $V+\phi$ are those of $V$, by expansion. The relative heat incurs only the multiplier in (1). The control includes $V=0$.

## 2. A surviving coefficient at every fixed order

Take any fixed $k\ge1$, positive integer stride $h$ and fixed positive integer time $a$. Apply either stencil to $V+\phi$ at $(a,x)$, with $U_z$ denoting translation by physical vector $z$ and $e_0$ the time vector.
$$
 D=\prod_{j=1}^3(1-U_{he_j})^2,\qquad
 D'=\prod_{j=1}^3\prod_{\pm}(1-U_{h(e_0\pm e_j)})^2 .
$$
The latter is even in each spatial coordinate. A translated centered version of either stencil gives the same argument with the origin and time buffer adjusted. For independent tuples $x,y$ form the $k$-fold kernels $K_x,K_y$ and the four-mark reading $J$ of [the rectangle test](sources144.md). Take a common width $w$ with spare positive margins and $4w<s$. Assume with probability bounded below that the $2k$ locations in **each** spatial coordinate are pairwise at torus distance at least $6h$. The separated macroscopic intervals with independent unit-grid points have this property. Then for either stencil, for all sufficiently large $L$ and sufficiently fine meshes,
$$
                          J\ge c_{k,a,h}\epsilon_L^{4k}.           \tag{2}
$$
The constant also uses the placement probability. This defeats every fixed negative power of $L$.

Here is a proof that allows cancellations against the visible field. In each fixed static state $\omega$ let $R_*$ denote the normalized transfer of the remaining factors and $Z_*=\operatorname{Tr}R_*^s$. The rectangular trace for fixed $x,y$ is the **uniform average** over the $d_s^3$ static states of
$$
 Z_*^{-1}\left\|R_*^{g/2}K_x^*K_y R_*^{g/2}\right\|_2^2,\qquad
 g=s/2-2w ,
$$
where the kernels are restricted to that state. Cauchy against $R_*^{s/2}$ bounds each expression below by
$$
 |P(\omega)|^2,\qquad
 P(\omega)=Z_*^{-1}\operatorname{Tr}R_*^{s-2w} K_x^*K_y .          \tag{3}
$$
This squares the ordinary seam mean **inside** each static state, in the lower-bound direction.

On the separated event, keep all spatial signs at each of the $2k$ centers shifted in its own coordinate by $-2h,-h,0,h,2h$. There are $30k$ signs. Their joint law under the uniform colored count dominates a fixed positive multiple of the uniform sign law. Indeed in one axis the probability of prescribed signs at sorted sites is the product of the entries of $(M/(m+1))^{l_i}$ around the consecutive cyclic gaps, divided by $1+r^s$. Every gap $l_i\ge mh$ gives entries at least $(1-r^{mh})/2$, bounded below. Multiply in the three axes. Only these signs enter (3).

In the uniform sign law take the Walsh coefficient of $P$ for the product of all $6k$ spatial signs at shift $+2h$ in their respective coordinates. Each insertion supplies at most three signs. The target therefore requires **all** $2k$ hidden insertions, each at its unique extreme spatial displacement $(2h,2h,2h)$. Its coefficient in either stencil is one. For $D'$ this selects two forward steps in each positive spatial direction and none in each negative one. The resulting time is $b=a+6h$ for $D'$ and $b=a$ for $D$, with the opposite time in the reflected block. Thus the coefficient is exactly
$$
 \epsilon_L^{2k}\begin{cases}
 1 & k\ \text{even},\\
 q_s(2mb) & k\ \text{odd}.
 \end{cases}
$$
The second factor for odd $k$ tends to $e^{-4b}>0$ in the ordered limits. Uniform sign orthogonality, the lower density and (3) prove (2). No estimate of a visible-field remainder was required.

## 3. Domain and reversal

**Diagonal reflection fails even for the observed field alone.** Use $V=0$. Take $(t,x)=(3,0),(5,-2),(7,-4)$ with the other coordinates fixed. Under $(t,x)\mapsto(-x,-t)$ the reflected Gram entries divided by $\epsilon_L^2$ tend to $e^{-12}$ on the diagonal and adjacent pairs, and $e^{-16}$ on the remote pair, by the sign pair formula. Coefficients $(1,-2,1)$ give $2(e^{-16}-e^{-12})<0$. The points are strictly on one side of the plane. In particular this law cannot supply a positive diagonal transfer giving the corresponding ordinary reflected squares. A failed diagonal test here is a distinction from a proof using diagonal reflections, not an assertion about positivity on a Wilson torus with a twisted closing.

**A simple Perron line does not repair the axial inference.** In the hidden model replace every copy indicator $\delta$ by $\delta+\eta$ and the sign kernel for each fixed edge color by its old kernel plus $\eta$ times the all-ones matrix, $\eta>0$. The change is isotropic. Split the within-slice weights equally. Across an axial cut the transverse copies use positive semidefinite equality-plus-constant kernels. For the moving species sum over its crossing colors. Each choice has nonnegative weight from transverse color copies and a tensor product of all-ones or identity sign matrices with the stated positive addition. These factors prove positivity of the transfer, which is entrywise strictly positive on the unrestricted slice space. Hence its top eigenvalue is simple. At each fixed $(m,L)$ the matrices, norm, normalized traces and bounded spin readings are continuous down to $\eta=0$, including the zero rows on disallowed configurations. Choose $\eta(m,L)>0$ so the changes in (1) for all $1\le B\le s$ and the total variation distance of the cube laws are below $e^{-s}$. There are finitely many conditions. This preserves (2) for the hidden field alone at every fixed order by boundedness and preserves the diagonal violation. No uniform lower on the softened couplings is asserted.

**Search and scope.** Read [MP142 §§4–8](match142.md), [MV144 §§4–5](match144.md) and [the proposed rectangle](sources144.md) at 8374c46b4. Default-branch and open-PR searches for “plaquette Ising”, “static multiplicity” and “diagonal reflection” did not locate this bound. Compare Marco Mueller, Desmond A. Johnston and Wolfhard Janke, [§§2.2, 3.2 and 5](https://arxiv.org/pdf/1601.03997), on the extra constraints in periodic product-spin reductions. The copy constraints here give the stated bijection directly. For coefficient recovery compare Ohad Klein, Joseph Slote, Alexander Volberg and Haonan Zhang, [Theorem 5, Corollary 6](https://arxiv.org/pdf/2301.01438v3), on cyclic-grid polynomial norms. Here the number of signs is fixed before limits, so uniform sign orthogonality suffices. No external estimate enters (1)–(3). [Exact controls](crit145.py) concern only the comparison model. A Wilson-specific argument for the rectangle can use additional structure. Neither a Wilson upper nor a conclusion about the positive edge follows here.
